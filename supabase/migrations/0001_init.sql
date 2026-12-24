-- אצל גיא: מסד הנתונים.
-- עיקרון: אין גישה ישירה לטבלאות. כל קריאה וכתיבה עוברות בפונקציות שבודקות מי המשתמש.
create schema if not exists extensions;
create extension if not exists pgcrypto with schema extensions;
create schema if not exists app;
revoke all on schema app from public, anon, authenticated;

create table app.members (
  user_id uuid primary key references auth.users(id) on delete cascade,
  role text not null check (role in ('owner','manager','sales')),
  name text not null default ''
);
create sequence app.rev;
create table app.docs (
  kind text not null check (kind in ('trainers','clients','leads','meta')),
  id text not null check (length(id) between 1 and 80),
  data jsonb,                       -- null = נמחק
  version int not null default 1,
  rev bigint not null default nextval('app.rev'),
  updated_at timestamptz not null default now(),
  updated_by text not null default '',
  primary key (kind, id),
  check (data is null or pg_column_size(data) < 400000)
);
create index docs_rev on app.docs (rev);
create index docs_trainer on app.docs ((data->>'trainer')) where kind in ('clients','leads');
create table app.history (
  n bigserial primary key, kind text not null, id text not null, version int not null,
  data jsonb, by text not null, at timestamptz not null default now()
);
create index history_doc on app.history (kind, id, version desc);
create index history_at on app.history (at);
create table app.trainer_access (
  trainer_id text primary key, phone text not null unique, code_hash text not null,
  fails int not null default 0, locked_until timestamptz, last_login timestamptz
);
create table app.trainer_sessions (
  token_hash bytea primary key, trainer_id text not null references app.trainer_access on delete cascade,
  expires_at timestamptz not null
);
alter table app.members enable row level security;
alter table app.docs enable row level security;
alter table app.history enable row level security;
alter table app.trainer_access enable row level security;
alter table app.trainer_sessions enable row level security;

create function app.keep_history() returns trigger language plpgsql set search_path = '' as $$
begin
  insert into app.history(kind,id,version,data,by) values (old.kind,old.id,old.version,old.data,new.updated_by);
  new.version := old.version + 1; new.rev := nextval('app.rev'); new.updated_at := now();
  return new;
end $$;
create trigger docs_history before update on app.docs for each row execute function app.keep_history();

create function app.my_role() returns text language sql stable security definer set search_path = '' as
$$ select role from app.members where user_id = auth.uid() $$;
create function app.today() returns date language sql stable set search_path = '' as
$$ select (now() at time zone 'Asia/Jerusalem')::date $$;
create function app.norm_phone(p text) returns text language sql immutable set search_path = '' as
$$ select case when d like '972%' then '0'||substr(d,4) else d end from (select regexp_replace(coalesce(p,''),'\D','','g') d) x $$;
create function app.new_code() returns text language sql volatile set search_path = '' as
$$ select lpad(((('x'||encode(extensions.gen_random_bytes(6),'hex'))::bit(48)::bigint) % 1000000)::text, 6, '0') $$;
create function app.feed(t text) returns void language plpgsql set search_path = '' as $$
declare i jsonb := jsonb_build_object('d',app.today()::text,'h',to_char(now() at time zone 'Asia/Jerusalem','HH24:MI'),'t',t);
begin
  insert into app.docs(kind,id,data,updated_by) values ('meta','feed',jsonb_build_object('items',jsonb_build_array(i)),'trainer')
  on conflict (kind,id) do update set updated_by='trainer', data = jsonb_build_object('items',
    (select jsonb_agg(v order by o) from (select v,o from jsonb_array_elements(jsonb_build_array(i)||coalesce(app.docs.data->'items','[]')) with ordinality e(v,o) order by o limit 40) z));
end $$;

-- ---------- ניהול ----------
create function public.me() returns jsonb language sql stable security definer set search_path = '' as
$$ select jsonb_build_object('role',role,'name',name) from app.members where user_id = auth.uid() $$;

create function public.pull(since bigint default 0) returns jsonb language plpgsql stable security definer set search_path = '' as $$
declare r text := app.my_role(); o jsonb;
begin
  if r is null then raise exception 'forbidden' using errcode='42501'; end if;
  select jsonb_build_object('rev',coalesce(max(rev),since),'docs',coalesce(jsonb_agg(jsonb_build_object('k',kind,'id',id,'v',version,
    'data', case when r='sales' and kind='trainers' and data is not null
      then jsonb_build_object('id',id,'name',data->'name','g',data->'g','areas',data->'areas','cap',data->'cap','active',data->'active',
        'pro',data->'pro','com',data->'com','rate',0,'ins',null,'phone','',
        'base',coalesce((data->>'base')::int,0)+(select count(*) from app.docs c where c.kind='clients' and c.data->>'trainer'=d.id and c.data->>'status'='active'))
      else data end)),'[]')) into o
  from app.docs d where rev > since and (r in ('owner','manager') or kind in ('leads','trainers'));
  return o;
end $$;

create function public.save_doc(k text, i text, d jsonb, base int) returns jsonb language plpgsql security definer set search_path = '' as $$
declare r text := app.my_role(); c app.docs; who text := auth.uid()::text;
begin
  if r is null or (r='sales' and k<>'leads') then raise exception 'forbidden' using errcode='42501'; end if;
  if d is not null and jsonb_typeof(d)<>'object' then raise exception 'bad data'; end if;
  select * into c from app.docs where kind=k and id=i for update;
  if not found then
    insert into app.docs(kind,id,data,updated_by) values (k,i,d,who) on conflict do nothing returning * into c;
    if found then return jsonb_build_object('ok',true,'v',c.version); end if;
    select * into c from app.docs where kind=k and id=i for update;
  end if;
  if c.version is distinct from base then return jsonb_build_object('ok',false,'v',c.version,'data',c.data); end if;
  update app.docs set data=d, updated_by=who where kind=k and id=i returning * into c;
  if k='trainers' and (d is null or coalesce((d->>'active')::boolean,true)=false) then delete from app.trainer_access where trainer_id=i; end if;
  delete from app.history where at < now() - interval '180 days';
  return jsonb_build_object('ok',true,'v',c.version);
end $$;

create function public.doc_history(k text, i text) returns jsonb language plpgsql stable security definer set search_path = '' as $$
begin
  if coalesce(app.my_role(),'') not in ('owner','manager') then raise exception 'forbidden' using errcode='42501'; end if;
  return (select coalesce(jsonb_agg(jsonb_build_object('v',version,'at',at,'data',data) order by version desc),'[]')
    from (select * from app.history where kind=k and id=i order by version desc limit 30) h);
end $$;

-- מחיקה סופית של מתאמן, כולל ההיסטוריה
create function public.erase_client(i text) returns void language plpgsql security definer set search_path = '' as $$
begin
  if coalesce(app.my_role(),'') <> 'owner' then raise exception 'forbidden' using errcode='42501'; end if;
  update app.docs set data=null, updated_by=auth.uid()::text where kind='clients' and id=i;
  delete from app.history where kind='clients' and id=i;
end $$;

create function public.issue_code(tid text) returns jsonb language plpgsql security definer set search_path = '' as $$
declare p text; c text := app.new_code();
begin
  if coalesce(app.my_role(),'') not in ('owner','manager') then raise exception 'forbidden' using errcode='42501'; end if;
  select app.norm_phone(data->>'phone') into p from app.docs where kind='trainers' and id=tid and data is not null;
  if coalesce(length(p),0) < 9 then return jsonb_build_object('ok',false,'why','phone'); end if;
  if exists (select 1 from app.trainer_access where phone=p and trainer_id<>tid) then return jsonb_build_object('ok',false,'why','taken'); end if;
  insert into app.trainer_access(trainer_id,phone,code_hash) values (tid,p,extensions.crypt(c,extensions.gen_salt('bf',10)))
  on conflict (trainer_id) do update set phone=excluded.phone, code_hash=excluded.code_hash, fails=0, locked_until=null;
  delete from app.trainer_sessions where trainer_id=tid;
  return jsonb_build_object('ok',true,'code',c);
end $$;
create function public.block_trainer(tid text) returns void language plpgsql security definer set search_path = '' as $$
begin
  if coalesce(app.my_role(),'') not in ('owner','manager') then raise exception 'forbidden' using errcode='42501'; end if;
  delete from app.trainer_access where trainer_id=tid;
end $$;
create function public.access_list() returns jsonb language plpgsql stable security definer set search_path = '' as $$
begin
  if coalesce(app.my_role(),'') not in ('owner','manager') then raise exception 'forbidden' using errcode='42501'; end if;
  return (select coalesce(jsonb_object_agg(trainer_id,jsonb_build_object('last',last_login,'phone',phone)),'{}') from app.trainer_access);
end $$;

-- ---------- מאמן ----------
create function app.trainer_of(token text) returns text language sql stable security definer set search_path = '' as $$
  select s.trainer_id from app.trainer_sessions s join app.docs d on d.kind='trainers' and d.id=s.trainer_id
  where s.token_hash = extensions.digest(coalesce(token,''),'sha256') and s.expires_at > now()
    and d.data is not null and coalesce((d.data->>'active')::boolean,true) $$;

-- כישלון מוחזר ולא נזרק, אחרת מונה הניסיונות היה מתבטל עם הטרנזקציה
create function public.trainer_login(phone text, code text) returns jsonb language plpgsql security definer set search_path = '' as $$
declare a app.trainer_access; t text;
begin
  select * into a from app.trainer_access x where x.phone = app.norm_phone(trainer_login.phone) for update;
  if not found then perform extensions.crypt(coalesce(code,''),extensions.gen_salt('bf',10)); return '{"ok":false,"why":"wrong"}'; end if;
  if a.locked_until > now() then return '{"ok":false,"why":"locked"}'; end if;
  if extensions.crypt(coalesce(code,''),a.code_hash) <> a.code_hash then
    update app.trainer_access set fails = case when fails>=4 then 0 else fails+1 end,
      locked_until = case when fails>=4 then now()+interval '15 minutes' end where trainer_id=a.trainer_id;
    return jsonb_build_object('ok',false,'why',case when a.fails>=4 then 'locked' else 'wrong' end);
  end if;
  t := encode(extensions.gen_random_bytes(32),'hex');
  delete from app.trainer_sessions where expires_at < now();
  insert into app.trainer_sessions values (extensions.digest(t,'sha256'),a.trainer_id,now()+interval '60 days');
  update app.trainer_access set fails=0, locked_until=null, last_login=now() where trainer_id=a.trainer_id;
  return jsonb_build_object('ok',true,'token',t);
end $$;
create function public.trainer_logout(token text) returns void language sql security definer set search_path = '' as
$$ delete from app.trainer_sessions where token_hash = extensions.digest(coalesce(token,''),'sha256') $$;

create function public.trainer_new_code(token text, old_code text, new_code text) returns jsonb language plpgsql security definer set search_path = '' as $$
declare t text := app.trainer_of(token); a app.trainer_access;
begin
  if t is null then return '{"ok":false,"why":"login"}'; end if;
  if new_code !~ '^\d{6,12}$' or new_code ~ '^(\d)\1+$' or '01234567890123' like '%'||new_code||'%' then return '{"ok":false,"why":"weak"}'; end if;
  select * into a from app.trainer_access where trainer_id=t for update;
  if a.locked_until > now() then return '{"ok":false,"why":"locked"}'; end if;
  if extensions.crypt(coalesce(old_code,''),a.code_hash) <> a.code_hash then
    update app.trainer_access set fails = case when fails>=4 then 0 else fails+1 end,
      locked_until = case when fails>=4 then now()+interval '15 minutes' end where trainer_id=t;
    return '{"ok":false,"why":"wrong"}';
  end if;
  update app.trainer_access set code_hash=extensions.crypt(new_code,extensions.gen_salt('bf',10)), fails=0 where trainer_id=t;
  delete from app.trainer_sessions where trainer_id=t and token_hash<>extensions.digest(token,'sha256');
  return '{"ok":true}';
end $$;

create function app.sessions_in(t text, m text) returns int language sql stable security definer set search_path = '' as $$
  select (select count(*) from app.docs d, lateral (
      select l from jsonb_array_elements(coalesce(d.data->'log','[]')) l
      union all select l from jsonb_array_elements(coalesce(d.data->'past','[]')) p, jsonb_array_elements(coalesce(p->'log','[]')) l) x
    where d.kind='clients' and d.data is not null and x.l->>'t'=t and left(x.l->>'d',7)=m)::int
  + (select count(*) from app.docs where kind='leads' and data->'td'->>'t'=t and left(data->'td'->>'d',7)=m)::int $$;

-- המאמן מקבל רק מה שהוא צריך: בלי מחירים, בלי תשלומים, בלי פרטי משפחה
create function public.trainer_home(token text) returns jsonb language plpgsql stable security definer set search_path = '' as $$
declare t text := app.trainer_of(token); r jsonb; m text := to_char(app.today(),'YYYY-MM'); pm text := to_char(app.today()-interval '1 month','YYYY-MM');
begin
  if t is null then return '{"ok":false,"why":"login"}'; end if;
  select data into r from app.docs where kind='trainers' and id=t;
  return jsonb_build_object('ok',true,'id',t,'name',r->'name','g',r->'g','rate',r->'rate','month',app.sessions_in(t,m),'prev',app.sessions_in(t,pm),
    'clients',(select coalesce(jsonb_agg(jsonb_build_object('id',id,'name',data->'name','g',data->'g','age',data->'age','area',data->'area','goal',data->'goal',
        'phone',data->'phone','av',data->'av','med',data->'med','status',data->'status','next',data->'next','size',data->'card'->'size','tests',data->'tests',
        'log',(select coalesce(jsonb_agg(l - 'rid' order by o),'[]') from jsonb_array_elements(data->'log') with ordinality e(l,o)))),'[]')
      from app.docs where kind='clients' and data->>'trainer'=t and data->>'status' in ('active','frozen') and jsonb_typeof(data->'card')='object'),
    'trials',(select coalesce(jsonb_agg(jsonb_build_object('id',id,'name',data->'name','who',data->'who','age',data->'age','area',data->'area','phone',data->'phone','on',data->'trialOn')),'[]')
      from app.docs where kind='leads' and data->>'trainer'=t and data->>'stage'='trial' and data->'td' is null),
    'vid',(select coalesce(jsonb_agg(jsonb_build_object('name',v->'name','url',v->'url')),'[]') from app.docs, jsonb_each(data) x(key,v) where kind='meta' and id='vid'));
end $$;

create function public.trainer_report(token text, client text, r jsonb) returns jsonb language plpgsql security definer set search_path = '' as $$
declare t text := app.trainer_of(token); c app.docs; d jsonb; day date; nx date; f int; n int; sz int; ts int; e jsonb; td date := app.today(); tr jsonb; rid text := r->>'rid';
begin
  if t is null then return '{"ok":false,"why":"login"}'; end if;
  select * into c from app.docs where kind='clients' and id=client and data->>'trainer'=t for update;
  if not found then return '{"ok":false,"why":"client"}'; end if;
  d := c.data;
  if rid is null or length(rid) not between 8 and 64 then return '{"ok":false,"why":"bad"}'; end if;
  -- דיווח שנשלח פעמיים (קליטה חלשה) נספר פעם אחת
  if d->'log' @> jsonb_build_array(jsonb_build_object('rid',rid)) or exists (select 1 from jsonb_array_elements(coalesce(d->'past','[]')) p where p->'log' @> jsonb_build_array(jsonb_build_object('rid',rid)))
    then return jsonb_build_object('ok',true,'again',true,'used',jsonb_array_length(d->'log'),'size',d->'card'->'size'); end if;
  begin day := (r->>'d')::date; nx := nullif(r->>'next','')::date; f := (r->>'f')::int; ts := nullif(r->>'test','')::int;
  exception when others then return '{"ok":false,"why":"bad"}'; end;
  if day is null or f is null or f not between 1 and 3 or (ts is not null and ts not between 0 and 60) or (nx is not null and nx < day) then return '{"ok":false,"why":"bad"}'; end if;
  if day > td or day < td-14 then return '{"ok":false,"why":"date"}'; end if;
  if d->>'status' <> 'active' then return '{"ok":false,"why":"frozen"}'; end if;
  if jsonb_typeof(d->'card') is distinct from 'object' then return '{"ok":false,"why":"full"}'; end if;
  sz := (d->'card'->>'size')::int; n := jsonb_array_length(d->'log');
  if n >= sz then return '{"ok":false,"why":"full"}'; end if;
  if d->>'med'='doctor' then return '{"ok":false,"why":"doctor"}'; end if;
  if d->>'med' is distinct from 'ok' and coalesce((r->>'med')::boolean,false)=false then return '{"ok":false,"why":"med"}'; end if;
  e := jsonb_strip_nulls(jsonb_build_object('d',day::text,'t',t,'f',f,'hw',left(coalesce(r->>'hw',''),80),'n',nullif(left(coalesce(r->>'n',''),300),''),'rid',rid));
  d := d || jsonb_build_object('log',(select jsonb_agg(v order by v->>'d', o) from jsonb_array_elements((d->'log')||jsonb_build_array(e)) with ordinality x(v,o)),
    'next',to_jsonb(nx::text),'med','ok');
  if ts is not null then d := jsonb_set(d,'{tests}',coalesce(d->'tests','[]')||jsonb_build_array(jsonb_build_array(day::text,ts))); end if;
  update app.docs set data=d, updated_by='trainer:'||t where kind='clients' and id=client;
  select data into tr from app.docs where kind='trainers' and id=t;
  perform app.feed(format('%s %s ל%s שיעור %s מתוך %s, %s',tr->>'name',case when tr->>'g'='f' then 'ניקבה' else 'ניקב' end,split_part(d->>'name',' ',1),n+1,sz,(array['קשה','בסדר','מצוין'])[f]));
  return jsonb_build_object('ok',true,'used',n+1,'size',sz);
end $$;

create function public.trainer_trial(token text, lead text, res text) returns jsonb language plpgsql security definer set search_path = '' as $$
declare t text := app.trainer_of(token); l jsonb;
begin
  if t is null then return '{"ok":false,"why":"login"}'; end if;
  if res not in ('רוצה להמשיך','מתלבט','לא מתאים') then return '{"ok":false,"why":"bad"}'; end if;
  select data into l from app.docs where kind='leads' and id=lead and data->>'trainer'=t and data->>'stage'='trial' for update;
  if not found then return '{"ok":false,"why":"client"}'; end if;
  if l->'td' is not null then return '{"ok":true}'; end if;
  l := l || jsonb_build_object('td',jsonb_build_object('d',app.today()::text,'t',t,'r',res),'trialOn',least(l->>'trialOn',app.today()::text));
  update app.docs set data=l, updated_by='trainer:'||t where kind='leads' and id=lead;
  perform app.feed(format('ניסיון של %s: %s',coalesce(nullif(l->>'who',''),l->>'name'),res));
  return '{"ok":true}';
end $$;

-- ---------- הרשאות הרצה ----------
revoke all on all tables in schema app from public, anon, authenticated;
revoke all on all functions in schema app from public, anon, authenticated;
revoke all on function public.me(), public.pull(bigint), public.save_doc(text,text,jsonb,int), public.doc_history(text,text), public.erase_client(text),
  public.issue_code(text), public.block_trainer(text), public.access_list(), public.trainer_login(text,text), public.trainer_logout(text),
  public.trainer_new_code(text,text,text), public.trainer_home(text), public.trainer_report(text,text,jsonb), public.trainer_trial(text,text,text) from public, anon, authenticated;
grant execute on function public.me(), public.pull(bigint), public.save_doc(text,text,jsonb,int), public.doc_history(text,text), public.erase_client(text),
  public.issue_code(text), public.block_trainer(text), public.access_list() to authenticated;
grant execute on function public.trainer_login(text,text), public.trainer_logout(text), public.trainer_new_code(text,text,text),
  public.trainer_home(text), public.trainer_report(text,text,jsonb), public.trainer_trial(text,text,text) to anon, authenticated;
