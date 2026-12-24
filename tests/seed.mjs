// נתוני הדוגמה (מומצאים) + משתמשי בדיקה
import fs from 'node:fs';import pg from 'pg';
const c=new pg.Client({database:process.env.DB||'azel'});await c.connect();
const demo=new Function(fs.readFileSync(import.meta.dirname+'/../src/data.js','utf8')+';return demo()')();
await c.query('truncate app.docs,app.history,app.trainer_access,app.trainer_sessions,app.members;delete from auth.users');
for(const k of ['trainers','clients','leads','meta'])for(const[id,d]of Object.entries(demo[k])){if(k==='trainers'&&id!=='guy')d.phone='05200000'+String(Object.keys(demo.trainers).indexOf(id)).padStart(2,'0');await c.query('insert into app.docs(kind,id,data) values($1,$2,$3)',[k,id,JSON.stringify(d)])}
for(const[e,r]of[['guy@t','owner'],['dana@t','manager'],['sale@t','sales'],['stranger@t',null]]){const x=await c.query(`insert into auth.users(email,pw) values($1,'pass-1234567') returning id`,[e]);if(r)await c.query('insert into app.members values($1,$2,$3)',[x.rows[0].id,r,e])}
await c.end();console.log('seeded');
