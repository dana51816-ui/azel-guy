// שרת מקומי שמדמה את Supabase מול Postgres אמיתי, עם אותן הרשאות. לבדיקות בלבד.
import http from 'node:http';import fs from 'node:fs';import path from 'node:path';import pg from 'pg';
const pool=new pg.Pool({database:process.env.DB||'azel'}),W=path.resolve(import.meta.dirname,'../web'),PORT=+process.env.PORT||8099;
const csp=fs.readFileSync(W+'/_headers','utf8').match(/Content-Security-Policy: (.*)/)[1],T={html:'text/html; charset=utf-8',js:'text/javascript',css:'text/css',json:'application/json',svg:'image/svg+xml',png:'image/png'};
const tok=u=>({access_token:'t.'+u,refresh_token:'r.'+u,expires_in:3600});
http.createServer(async(q,s)=>{const u=new URL(q.url,'http://x'),J=(c,o)=>{s.writeHead(c,{'content-type':'application/json'});s.end(JSON.stringify(o))};
 if(q.method==='GET'){let f=path.join(W,u.pathname);if(f.endsWith('/'))f+='index.html';if(u.pathname==='/config.js'){s.writeHead(200,{'content-type':T.js});return s.end(`window.AZEL={url:'http://localhost:${PORT}',key:'anon'};`)}
  if(!f.startsWith(W)||!fs.existsSync(f)){s.writeHead(404);return s.end()}s.writeHead(200,{'content-type':T[f.split('.').pop()]||'text/plain','content-security-policy':csp});return s.end(fs.readFileSync(f))}
 let b='';for await(const c of q)b+=c;b=b?JSON.parse(b):{};
 if(u.pathname==='/auth/v1/token'){const r=u.searchParams.get('grant_type')==='password'?await pool.query('select id from auth.users where email=$1 and pw=$2',[b.email,b.password]):{rows:[{id:b.refresh_token.slice(2)}]};return r.rows[0]?J(200,tok(r.rows[0].id)):J(400,{msg:'bad'})}
 if(u.pathname.startsWith('/auth/'))return J(200,{});
 const f=u.pathname.match(/^\/rest\/v1\/rpc\/([a-z_]+)$/)?.[1];if(!f)return J(404,{});
 const a=(q.headers.authorization||'').match(/^Bearer t\.(.+)$/)?.[1],c=await pool.connect();
 try{await c.query('begin');await c.query(`set local role ${a?'authenticated':'anon'}`);await c.query(`select set_config('request.jwt.claims',$1,true)`,[JSON.stringify(a?{sub:a}:{})]);
  const k=Object.keys(b),r=await c.query(`select public.${f}(${k.map((x,i)=>`"${x}"=>$${i+1}`).join(',')}) v`,k.map(x=>b[x]!==null&&typeof b[x]==='object'?JSON.stringify(b[x]):b[x]));await c.query('commit');J(200,r.rows[0].v)}
 catch(x){await c.query('rollback');J(x.code==='42501'?(a?403:401):400,{code:x.code,message:x.message})}finally{c.release()}
}).listen(PORT,()=>console.log('up',PORT));
