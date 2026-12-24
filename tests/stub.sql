-- מדמה את מה ש-Supabase מספק, לבדיקות מקומיות בלבד
do $$ begin create role anon nologin; exception when duplicate_object then null; end $$; do $$ begin create role authenticated nologin; exception when duplicate_object then null; end $$;
create schema auth; create table auth.users(id uuid primary key default gen_random_uuid(), email text unique, pw text);
create function auth.uid() returns uuid language sql stable as $$ select (nullif(current_setting('request.jwt.claims',true),'')::jsonb->>'sub')::uuid $$;
grant usage on schema auth to anon, authenticated;
alter default privileges in schema public grant execute on functions to anon, authenticated;
