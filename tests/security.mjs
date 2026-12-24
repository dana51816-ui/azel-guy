import pg from 'pg';import assert from 'node:assert/strict';
const U='http://localhost:'+(process.env.PORT||8099);let n=0;const ok=(m,c)=>{assert.ok(c,m);n++;console.log('  ok',m)};
const rpc=async(f,b={},t)=>{const r=await fetch(U+'/rest/v1/rpc/'+f,{method:'POST',headers:t?{authorization:'Bearer '+t}:{},body:JSON.stringify(b)});return{s:r.status,b:await r.json()}};
const login=async e=>(await(await fetch(U+'/auth/v1/token?grant_type=password',{method:'POST',body:JSON.stringify({email:e,password:'pass-1234567'})})).json()).access_token;
const [g,d,s,x]=await Promise.all(['guy@t','dana@t','sale@t','stranger@t'].map(login));
const D=k=>{const t=new Date();t.setDate(t.getDate()+k);return new Intl.DateTimeFormat('en-CA',{timeZone:'Asia/Jerusalem'}).format(t)};
// מי לא נכנס
for(const f of ['pull','me','access_list'])ok(f+' חסום בלי כניסה',(await rpc(f)).s===401);
ok('save חסום בלי כניסה',(await rpc('save_doc',{k:'clients',i:'c1',d:{},base:1})).s===401);
ok('issue_code חסום בלי כניסה',(await rpc('issue_code',{tid:'t1'})).s===401);
ok('משתמש רשום בלי הרשאה לא קורא',(await rpc('pull',{since:0},x)).s===403);
ok('משתמש רשום בלי הרשאה לא כותב',(await rpc('save_doc',{k:'clients',i:'c1',d:{},base:1},x)).s===403);
// תפקידים
const all=(await rpc('pull',{since:0},g)).b;ok('גיא רואה הכול',all.docs.some(q=>q.k==='clients')&&all.docs.some(q=>q.k==='meta'));
ok('דנה רואה הכול',(await rpc('pull',{since:0},d)).b.docs.length===all.docs.length);
const sl=(await rpc('pull',{since:0},s)).b.docs;ok('מכירות: בלי מתאמנים וכסף',!sl.some(q=>q.k==='clients'||q.k==='meta'));
ok('מכירות: בלי שכר וטלפון של מאמנים',sl.filter(q=>q.k==='trainers').every(q=>q.data.rate===0&&!q.data.phone));
ok('מכירות לא כותב מתאמן',(await rpc('save_doc',{k:'clients',i:'c1',d:{},base:1},s)).s===403);
ok('מכירות לא יוצר סיסמה',(await rpc('issue_code',{tid:'t1'},s)).s===403);
ok('ניהול לא מוחק סופית',(await rpc('erase_client',{i:'c1'},d)).s===403);
// סיסמאות
const c1=(await rpc('issue_code',{tid:'t1'},g)).b,c2=(await rpc('issue_code',{tid:'t2'},g)).b;ok('סיסמה בת 6 ספרות',/^\d{6}$/.test(c1.code));
const ph=id=>all.docs.find(q=>q.k==='trainers'&&q.id===id).data.phone;
ok('סיסמה של אחר לא עובדת',(await rpc('trainer_login',{phone:ph('t1'),code:c2.code})).b.ok===false);
const t1=(await rpc('trainer_login',{phone:'+972 '+ph('t1').slice(1),code:c1.code})).b.token,t2=(await rpc('trainer_login',{phone:ph('t2'),code:c2.code})).b.token;ok('כניסה גם עם +972',t1&&t2);
// מה מאמן רואה
const h=(await rpc('trainer_home',{token:t1})).b,raw=JSON.stringify(h);
ok('מאמן רואה רק את שלו',h.clients.length&&h.clients.every(c=>all.docs.find(q=>q.id===c.id).data.trainer==='t1'));
ok('מאמן לא רואה מחיר, משפחה או תשלום',!/price|paid|"fam"|payer|"rates"|"past"/.test(raw));
ok('מאמן לא קורא את המסד',(await rpc('pull',{since:0},t1)).s!==200);
const mine=h.clients.find(c=>c.med==='ok'&&c.log.length<c.size),other=(await rpc('trainer_home',{token:t2})).b.clients[0];
const rep=(c,r,t=t1)=>rpc('trainer_report',{token:t,client:c,r:{rid:crypto.randomUUID(),d:D(0),f:3,next:D(3),...r}}).then(q=>q.b);
ok('לא מדווח על מתאמן של אחר',(await rep(other.id,{})).why==='client');
ok('לא מדווח על העתיד',(await rep(mine.id,{d:D(1)})).why==='date');ok('לא מדווח לפני חודש',(await rep(mine.id,{d:D(-30)})).why==='date');
ok('הרגשה לא תקינה נדחית',(await rep(mine.id,{f:9})).why==='bad');ok('בלי הרגשה נדחה',(await rep(mine.id,{f:null})).why==='bad');
const nomed=h.clients.find(c=>c.med==='missing');ok('בלי שאלון אי אפשר לנקב',(await rep(nomed.id,{})).why==='med');
ok('טוקן מומצא נדחה',(await rep(mine.id,{},'a'.repeat(64))).why==='login');
// כפילות ומקביליות
const rid=crypto.randomUUID(),a=await Promise.all([1,2,3].map(()=>rep(mine.id,{rid})));
ok('אותו דיווח 3 פעמים במקביל נספר פעם אחת',a.every(q=>q.ok)&&(await rpc('trainer_home',{token:t1})).b.clients.find(c=>c.id===mine.id).log.length===mine.log.length+1);
const left=mine.size-mine.log.length-1,b=await Promise.all(Array.from({length:left+3},()=>rep(mine.id,{})));ok('אי אפשר לנקב מעבר לגודל הכרטיסייה',b.filter(q=>q.ok).length===left&&b.filter(q=>q.why==='full').length===3);
// שני אנשים עורכים יחד
const z=(await rpc('pull',{since:0},g)).b.docs.find(q=>q.id===mine.id);const w1=await rpc('save_doc',{k:'clients',i:z.id,d:{...z.data,goal:'א'},base:z.v},g),w2=await rpc('save_doc',{k:'clients',i:z.id,d:{...z.data,goal:'ב'},base:z.v},d);
ok('עריכה כפולה לא דורסת',w1.b.ok&&!w2.b.ok&&w2.b.data.goal==='א');
ok('נשמרת היסטוריה',(await rpc('doc_history',{k:'clients',i:z.id},g)).b.length>0);
// נעילה, החלפה וחסימה
ok('סיסמה קלה נדחית',(await rpc('trainer_new_code',{token:t2,old_code:c2.code,new_code:'111111'})).b.why==='weak'&&(await rpc('trainer_new_code',{token:t2,old_code:c2.code,new_code:'123456'})).b.why==='weak');
ok('החלפת סיסמה',(await rpc('trainer_new_code',{token:t2,old_code:c2.code,new_code:'804217'})).b.ok&&(await rpc('trainer_login',{phone:ph('t2'),code:'804217'})).b.ok);
for(let i=0;i<5;i++)await rpc('trainer_login',{phone:ph('t2'),code:'000000'});ok('5 טעויות נועלות גם את הסיסמה הנכונה',(await rpc('trainer_login',{phone:ph('t2'),code:'804217'})).b.why==='locked');
await rpc('block_trainer',{tid:'t1'},g);ok('חסימה מנתקת מיד',(await rpc('trainer_home',{token:t1})).b.why==='login');
await rpc('issue_code',{tid:'t2'},g);ok('סיסמה חדשה מנתקת מכשיר ישן',(await rpc('trainer_home',{token:t2})).b.why==='login');
// גישה ישירה לטבלאות
const p=new pg.Client({database:process.env.DB||'azel'});await p.connect();
for(const r of['anon','authenticated'])for(const q of['select * from app.docs','select * from app.trainer_access','select app.new_code()','select app.feed(\'x\')']){await p.query('begin');await p.query('set local role '+r);let e;try{await p.query(q)}catch(y){e=y}await p.query('rollback');ok(`${r}: ${q} חסום`,e?.code==='42501')}
await rpc('erase_client',{i:z.id},g);ok('מחיקה סופית מוחקת גם היסטוריה',(await p.query(`select count(*)::int c from app.history where id=$1`,[z.id])).rows[0].c===0);
await p.end();console.log(n+' בדיקות עברו');
