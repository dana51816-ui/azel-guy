{
const pad=n=>String(n).padStart(2,'0'),iso=d=>`${d.getFullYear()}-${pad(d.getMonth()+1)}-${pad(d.getDate())}`;
const D=(n=0)=>{const d=new Date();d.setHours(12,0,0,0);d.setDate(d.getDate()+n);return iso(d)};
const dt=s=>new Date(s.slice(0,10)+'T12:00:00'),gap=s=>Math.round((dt(D())-dt(s))/864e5);
const AREAS=['הרצליה','רמת השרון','רעננה','כפר סבא','תל אביב','גבעתיים','פתח תקווה','ירושלים','באר שבע','אחר'];
const SRC=['אינסטגרם','קבוצת טיפים','אימון מתנה','המלצה','הרצאה','טלוויזיה','אחר'];
const STG=[['new','חדשה'],['talk','דיברנו'],['parent','מחכים להורה'],['trial','אימון ניסיון']];
const WHY=['לא הרגיש התקדמות','מחיר','בריאות','זמנים','המאמן לא התאים','עבר לפעילות אחרת','לא ענה'];
const HW=['עמידה על קצות האצבעות','שיווי משקל ליד השיש','חיזוק ברכיים בישיבה','פתיחת חזה','הליכה במקום'];
const SETDEF={p5:1350,p12:3000,p20:0,p24:0,trialC:270,trialP:230,vatIn:true,studio:0,personal:0,other:0,studioPay:0,fixed:0,tax:30,classes:null,cb:1500,cpl:45,l2t:25,t2c:80,sm:20,gh:30,sp:250};
const TIPS=[['תרגיל','קימה מכיסא','בוקר טוב! תרגיל השבוע: קימה מכיסא.\nיושבים על כיסא יציב שצמוד לקיר, קמים לאט ויושבים לאט. 8 פעמים. אפשר להיעזר בידיים.',1],['הרגל','כוס מים ליד הקומקום','טיפ קטן ליום חמישי: שימו כוס מים ליד הקומקום. בכל פעם שמכינים קפה או תה, שותים קודם כמה לגימות.\nמי מצטרף? כתבו "אני"'],['תרגיל','עלייה על קצות האצבעות','בוקר טוב! עומדים מול השיש, שתי ידיים עליו. עולים לאט על קצות האצבעות ויורדים לאט. 10 פעמים.',1],['הזמנה','איפה אתם עומדים','שאלה ליום חמישי: מה הדבר שהכי הייתם רוצים לעשות בקלות רבה יותר? מדרגות, קניות, לשחק עם הנכדים?\nכתבו לי בפרטי, ואספר לכם איך נראה אימון ניסיון בבית, בקצב שלכם.'],['תרגיל','הליכה במקום','בוקר טוב! עומדים ליד כיסא יציב ומחזיקים במשענת. מרימים ברך אחר ברך, כמו בהליכה, במשך 30 שניות. נחים, ועוד פעם.',1],['הרגל','בית בלי מכשולים','ליום חמישי: סיבוב קצר בבית. יש שטיח שזז? כבל באמצע הדרך? פינה חשוכה בדרך לשירותים?\nתקנו דבר אחד היום וספרו לנו מה.'],['תרגיל','פתיחת חזה בישיבה','בוקר טוב! יושבים זקוף, ידיים לצדדים, פותחים את החזה ומקרבים שכמות. מחזיקים 3 שניות ומשחררים. 8 פעמים.',1],['הזמנה','מתאמנים יחד','יש לכם בן או בת זוג, שכנה או חבר טוב? קל יותר להתמיד בשניים.\nכתבו לי "זוגי" בפרטי, ואסביר איך עובד אימון לשניים.']];
const TIP0='2027-01-04',tipDate=i=>{const d=dt(TIP0);d.setDate(d.getDate()+Math.floor(i/2)*7+(i%2?3:0));return iso(d)};
const tipText=t=>t[2]+(t[3]?'\n\nעושים לפי היכולת. כאב או סחרחורת? עוצרים.':'');
/* ---------- sample business. Everyone here is invented ---------- */
/* האפליקציה של המאמן: כניסה בטלפון וסיסמה, רשימה, דיווח. עובדת גם בלי קליטה. */
const API=window.AZEL_API,$=s=>document.querySelector(s),e=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const ls={g(k){try{return JSON.parse(localStorage.getItem(k))}catch(x){return null}},s(k,v){try{v===null?localStorage.removeItem(k):localStorage.setItem(k,JSON.stringify(v));return true}catch(x){return false}}};
const G=(g,m,f)=>g==='f'?f:m,DAY=['ראשון','שני','שלישי','רביעי','חמישי','שישי','שבת'],sd=s=>dt(s).getDate()+'.'+(dt(s).getMonth()+1),nis=n=>'\u200e'+Math.round(n).toLocaleString('he-IL')+' ₪';
const nd=s=>{if(!s)return'לא נקבע';const g=-gap(s);return g===0?'היום':g===1?'מחר':g<0?'עבר, '+sd(s):g<7?'יום '+DAY[dt(s).getDay()]:sd(s)};
const FT=[null,'קשה','בסדר','מצוין'];
const back='<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>';
const wa=(p,t)=>{let n=String(p||'').replace(/\D/g,'');if(n[0]==='0')n='972'+n.slice(1);return`https://wa.me/${n}?text=${encodeURIComponent(t)}`};
const bt=(l,a,c='')=>`<button type="button" class="bt ${c}" data-a="${a}">${l}</button>`;
let tok=ls.g('azel.t.tok'),H=ls.g('azel.t.home'),Q=ls.g('azel.t.q')||[],v='list',P=null,msg='',sending=0,bad=ls.g('azel.t.bad')||[];
const ERR={full:'הכרטיסייה מלאה',doctor:'מחכים לאישור רופא',med:'חסר שאלון רפואי חתום',frozen:'המתאמן בהקפאה',client:'המתאמן כבר לא משובץ אצלך',date:'אפשר לדווח עד 14 ימים אחורה',bad:'חסר פרט בדיווח'};
/* מה שמחכה לשליחה כבר מוצג על הכרטיסייה */
/* הכרטיסייה: אותה אחת אצל גיא ואצל המאמן. עיגול מלא = שיעור שנשאר, עם המספר שלו. עיגול ריק עם וי = נוקב.
   כשנשאר אחד, הוא אדום. */
const lf=(L,n=1)=>!n?'אין כרטיסייה':L<=0?'נגמרה':L===1?'שיעור אחרון':`נשארו ${L}`;
const wells=(u,n,big,nw)=>{const co=big?n<=6?n:n<=14?Math.ceil(n/2):n%10===0?10:n<=24?Math.ceil(n/3):10:n<=12?Math.max(n,10):n<=24?Math.ceil(n/2):12,L=n-u;let h='';
 for(let i=0;i<n;i++)h+=`<i${i>=u?` class="${L===1?'r':'g'}"`:nw&&i===u-1?' class="nw"':''}>${big&&i>=u?i+1:''}</i>`;
 return`<span class="ws${big?' bg':''}" style="--co:${co}" role="img" aria-label="נשארו ${L} מתוך ${n}">${h}</span>`};
const red=(L,n)=>n&&L<=1?' rd':'';
/* ברשימה: שם, כמה נשאר, ושורת מצב */
const tile=(p,l,n,o={})=>{const L=n-l.length;return`<div class="k${n>1&&L===1&&!o.flat?' hot':''}"><button type="button" class="cov" data-a="${o.a}" aria-label="הכרטיסייה של ${e(p.name)}, ${lf(L,n)}"></button><div class="kh"><b class="kn">${e(p.name)}</b><span class="kl${red(L,n)}">${lf(L,n)}</span></div>${o.t?`<span class="kt">${o.t}</span>`:''}${n?wells(l.length,n):''}${o.note||o.sub||o.foot?`<div class="kf"><span class="gr">${o.note||`<span class="ks">${o.sub||''}</span>`}</span>${o.foot||''}</div>`:''}</div>`};
const bigCard=(p,l,n,o={})=>{const L=n-l.length;return`<div class="big"><div class="kh"><h1 class="kn">${e(p.name)}</h1><span class="kl${red(L,n)}">${lf(L,n)}</span></div>${o.t?`<span class="kt">${o.t}</span>`:''}${n?wells(l.length,n,1,o.nw):''}</div>`};
/* ההרגשה: נקודה לכל שיעור, עד 12 האחרונים. למעלה = מצוין, באמצע = בסדר, למטה ואדום = קשה */
const bars=l=>{const x=l.filter(y=>y.f).slice(-12),n=v=>x.filter(y=>y.f===v).length;return x.length?`<div class="md" role="img" aria-label="${x.length} השיעורים האחרונים: ${n(3)} מצוין, ${n(2)} בסדר, ${n(1)} קשה"><span class="ml"><b>מצוין</b><b>בסדר</b><b>קשה</b></span><span class="mb">${x.map(y=>`<i class="m${y.f}"></i>`).join('')}</span></div>`:''};
const ini=t=>`<span class="ini">${e(t.name[0]||'')}</span>`;
/* צבע המערכת: בחירה אחת, נשמרת במכשיר */
const HUES=[['sea','ים','#0b6b66'],['blue','כחול','#2450c8'],['coral','אלמוג','#c2411c'],['ink','שחור','#1b1f26']];
const hue=k=>{const r=document.documentElement;if(k)ls.s('azel.hue',k);r.dataset.hue=HUES.some(h=>h[0]===(k||ls.g('azel.hue')))?k||ls.g('azel.hue'):'sea'};hue();
const hues=()=>`<div class="hus">${HUES.map(([k,t,c])=>`<button type="button" data-a="hue:${k}" aria-pressed="${document.documentElement.dataset.hue===k}"><i style="background:${c}"></i>${t}</button>`).join('')}</div>`;

const log=c=>[...c.log,...Q.filter(x=>x.f==='trainer_report'&&x.b.client===c.id&&!c.log.some(l=>l._r===x.b.r.rid)).map(x=>({d:x.b.r.d,f:x.b.r.f,w:1}))];
const hw=(c,h)=>{const u=H.vid.find(x=>x.name===h)?.url;return`היי ${c.name.split(' ')[0]}, כל הכבוד על היום! התרגול לבית השבוע: ${h}.${/^https:\/\//.test(u)?' '+u:''}\nפעמיים או שלוש בשבוע, בקצב שלך. כאב או סחרחורת? עוצרים.`};
const V={
 login:()=>`<form class="lg0" data-f="login"><h1>אצל גיא</h1><p class="m">כניסת מאמנים</p>${API.ready?`<label for="ph">מספר הטלפון שלך<input id="ph" name="phone" type="tel" inputmode="tel" autocomplete="username" dir="ltr" required></label><label for="co">סיסמה אישית<input id="co" name="code" type="password" inputmode="numeric" autocomplete="current-password" dir="ltr" required></label><p role="alert" class="er">${e(msg)}</p><button class="bt p" type="submit">כניסה</button><p class="s">שכחת? גיא יוצר לך סיסמה חדשה ברגע.</p>`:'<p>המערכת עוד לא חוברה.</p>'}</form>`,
 list:()=>{const w=Q.length,C=[...H.clients].filter(c=>c.status==='active').sort((a,b)=>(a.next||'9').localeCompare(b.next||'9'));return`<div class="phb"><header class="ph"><div class="gr"><h1>היי ${e(H.name)}</h1><p class="m">בסוף שיעור: לוחצים על השם, ומנקבים</p></div><button type="button" class="bt" data-a="me">החודש שלי</button></header>
 ${w?`<div class="trl" role="status"><b>${w===1?'ניקוב אחד מחכה':w+' ניקובים מחכים'} לקליטה</b><span class="m">שמור בטלפון, ויישלח לבד.</span></div>`:''}
 ${bad.map((b,i)=>`<div class="trl bad" role="alert"><b>הניקוב של ${e(b.n)} (${sd(b.d)}) לא נקלט</b><span>${e(ERR[b.w]||'לפנות לגיא')}</span>${bt('הבנתי','ok:'+i)}</div>`).join('')}
 ${H.trials.filter(t=>!Q.some(x=>x.b.lead===t.id)).map(t=>`<div class="trl"><h3>ניסיון ${nd(t.on)}: ${e(t.who?`${t.who} של ${t.name}`:t.name)}${t.age?', '+t.age:''}</h3><span class="m">${e(t.area)}</span>${t.phone?`<a href="${e(wa(t.phone,''))}" target="_blank" rel="noopener">וואטסאפ לתיאום</a>`:''}${gap(t.on)>=0?`<div class="seg">${['רוצה להמשיך','מתלבט','לא מתאים'].map((r,i)=>`<button type="button" data-a="td:${t.id}:${i}">${r}</button>`).join('')}</div>`:''}</div>`).join('')}
 <h2>המתאמנים שלך</h2><div class="cards">${C.map(c=>{const l=log(c),d=l.some(x=>!x.pre&&x.d===D());return tile(c,l,c.size,{a:'c:'+c.id,flat:1,t:e(c.area),sub:c.next>=D()?'הבא '+nd(c.next):'',note:d||c.med!=='ok'?`<span class="nt0">${d?'נוקב היום':c.med==='doctor'?'מחכים לאישור רופא':'חסר שאלון רפואי'}</span>`:''})}).join('')||'<p class="m">עוד לא שובצו אליך לקוחות.</p>'}</div></div>`},
 card:()=>{const c=H.clients.find(x=>x.id===P.id);if(!c)return V.list();const l=log(c),L=c.size-l.length,first=e(c.name.split(' ')[0]),held=Q.some(x=>x.h),m=c.med==='ok'||P.med;let p;
 if(P.done)p=`<div class="pp dn" role="status"><h2>נוקב. ${L<=0?'הכרטיסייה נגמרה':L===1?'נשאר שיעור אחרון':'נשארו '+L}</h2>${!held&&Q.length?'<p>אין קליטה. זה שמור ויישלח לבד.</p>':L<=0?'<p>גיא כבר יודע.</p>':''}${held?`${L>0?`<span class="b">השיעור הבא</span><div class="seg">${[2,3,7].map(k=>`<button type="button" aria-pressed="${P.x===D(k)}" data-a="x:${D(k)}">${DAY[dt(D(k)).getDay()]} ${sd(D(k))}</button>`).join('')}</div>`:''}`:''}<div class="row">${bt('סיימתי','list','p')}${held?bt('טעות? לבטל','unp','tx'):''}</div>${held?`${H.vid.length?`<label for="pw">תרגול לבית, לא חובה<select id="pw"><option value="">בלי תרגול</option>${H.vid.map(x=>`<option ${P.h===x.name?'selected':''}>${e(x.name)}</option>`).join('')}</select></label>`:''}`:''}${P.h?`<a class="bt" href="${e(wa(c.phone,hw(c,P.h)))}" target="_blank" rel="noopener">לשלוח ל${first} את התרגול</a>`:''}</div>`;
 else if(L<=0)p='<div class="pp"><h2>הכרטיסייה נגמרה</h2><p>גיא כבר יודע, והוא פותח חדשה.</p></div>';
 else if(c.med==='doctor')p='<div class="pp"><h2>מחכים לאישור רופא</h2><p>לא מתאמנים עד שהוא מגיע.</p></div>';
 else if(!m)p=`<div class="pp"><h2>קודם השאלון הרפואי</h2><p>בלי זה לא מתאמנים, ולכן אי אפשר לנקב.</p>${bt('נחתם, וכל התשובות "לא"','med','p')}</div>`;
 else if(l.some(x=>!x.pre&&x.d===P.d)&&!P.again)p=`<div class="pp"><h2>${P.d===D()?'השיעור של היום כבר נוקב':'השיעור הזה כבר נוקב'}</h2>${bt('היה עוד שיעור','again')}</div>`;
 else p=`<div class="pp"><h2>איך היה השיעור?</h2><div class="fc" role="group" aria-label="איך היה השיעור">${[3,2,1].map(x=>`<button type="button" class="f${x}" ${P.f===x?'aria-pressed="true"':''} data-a="f:${x}">${FT[x]}</button>`).join('')}</div>${P.f===1?`<label for="pn">מה היה קשה? לא חובה, ובלי פרטים רפואיים<input id="pn" maxlength="300" value="${e(P.n)}"></label>${bt('לנקב','punch','p')}`:''}${P.mo?`<label for="pd">מתי היה השיעור<input id="pd" type="date" value="${P.d}" min="${D(-14)}" max="${D()}"></label>`:`<button type="button" class="tx" data-a="mo">${P.d===D()?'היום':sd(P.d)}. לשנות תאריך</button>`}</div>`;
 return`<div class="phb"><button type="button" class="bk" data-a="list">${back}חזרה לרשימה</button><div class="box cpa">${bigCard(c,l,c.size,{nw:P.done,t:c.next>=D()&&!P.done?'הבא: '+nd(c.next):e(c.area)})}${p}</div>${c.goal&&!P.done?`<section class="box goal"><h2>המטרה</h2><p>${e(c.goal)}</p></section>`:''}</div>`},
 me:()=>`<div class="phb"><button type="button" class="bk" data-a="list">${back}חזרה לרשימה</button><h1>החודש שלי</h1><div class="cnts box"><div><b class="num">${H.month}</b><span>שיעורים החודש<br>${nis(H.month*H.rate)}</span></div><div><b class="num">${H.prev}</b><span>חודש קודם<br>${nis(H.prev*H.rate)}</span></div></div><p class="m">לפי מה שנוקב, לפני מע"מ. הסכום הסופי באישור גיא.</p>${bt('העתקת הסיכום','cp')}<form data-f="code" class="box"><h2>החלפת סיסמה</h2><label for="o">הסיסמה הנוכחית<input id="o" name="o" type="password" inputmode="numeric" autocomplete="current-password" dir="ltr" required></label><label for="n">סיסמה חדשה, 6 ספרות או יותר<input id="n" name="n" type="password" inputmode="numeric" pattern="[0-9]{6,12}" autocomplete="new-password" dir="ltr" required></label><p role="alert" class="er">${e(msg)}</p><button class="bt p" type="submit">שמירה</button></form>${bt('יציאה','out')}</div>`};
const R=()=>{$('#t').innerHTML=(!tok||!H?V.login:V[v])()};
const go=x=>{v=x;msg='';R();scrollTo(0,0)};
/* הניקוב נשמר מיד בטלפון, ומחכה עד "סיימתי" או 20 שניות. עד אז אפשר לבטל או להוסיף מועד ותרגול */
let ht;const HOLD=20000,keepQ=()=>ls.s('azel.t.q',Q),wait=()=>{clearTimeout(ht);ht=setTimeout(rel,HOLD)};
const rel=()=>{clearTimeout(ht);let n=0;Q.forEach(x=>{if(x.h){delete x.h;n=1}});if(!n)return;keepQ();if(v==='card'&&P?.done)R();return flush()};
Q.forEach(x=>delete x.h);
const amend=()=>{const x=Q.find(x=>x.h);if(!x)return;x.b.r.next=P.x||P.nx0;x.b.r.hw=P.h;keepQ();wait()};
const hold=()=>{if(!P)return;const g=i=>$('#'+i);if(g('pn'))P.n=g('pn').value;if(g('pw'))P.h=g('pw').value;if(g('pd')?.value)P.d=g('pd').value};
const lose=()=>{tok=null;ls.s('azel.t.tok',null);msg='צריך להיכנס שוב.';R()};
const load=async()=>{if(!tok)return;try{const r=await API.anon('trainer_home',{token:tok});if(!r.ok)return lose();H=r;ls.s('azel.t.home',r);if(v==='list'||v==='card'&&P?.done||v==='me'&&!document.activeElement?.matches('input'))R()}catch(x){if(!H){msg='אין חיבור לאינטרנט.';R()}}};
const flush=async()=>{if(sending||!tok)return;sending=1;try{while(Q.length&&!Q[0].h){const x=Q[0];if(x.u&&x.u!==H?.id){Q.shift();ls.s('azel.t.q',Q);continue}let r;try{r=await API.anon(x.f,{token:tok,...x.b})}catch(q){if(q.status&&q.status<500&&q.status!==429&&q.status!==401){r={ok:false,why:'bad'}}else return}
 if(!r.ok&&r.why==='login')return lose();Q.shift();ls.s('azel.t.q',Q);if(!r.ok){bad.push({n:x.n,d:x.b.r?.d||D(),w:r.why});ls.s('azel.t.bad',bad);if(v==='card'){v='list';P=null}}}await load()}finally{sending=0}};
const send=async x=>{x.u=H.id;Q.push(x);if(!keepQ()&&!navigator.onLine)msg='הטלפון לא מצליח לשמור. להישאר בעמוד עד שיש קליטה.';if(!x.h)await flush()};
const A={list(){P=null;v='list';const r=rel();go('list');if(!r)load()},me(){rel();go('me')},c(id){rel();P={id,d:D(),n:'',h:'',rid:crypto.randomUUID()};go('card')},mo(){hold();P.mo=1;R()},med(){P.med=1;R()},again(){P.again=1;R()},f(n){hold();P.f=+n;if(+n===1)R();else A.punch()},x(d){P.x=P.x===d?'':d;amend();R()},unp(){Q=Q.filter(x=>!x.h);keepQ();clearTimeout(ht);const c=H.clients.find(x=>x.id===P.id);if(P.med)c.med='missing';P={id:P.id,d:P.d,n:P.n,h:'',med:P.med,rid:crypto.randomUUID()};go('card')},ok(i){bad.splice(+i,1);ls.s('azel.t.bad',bad);R()},
 async punch(){hold();const c=H.clients.find(x=>x.id===P.id);if(P.done||!P.f)return;P.done=1;P.nx0=c.next>P.d&&c.next>D()?c.next:null;try{navigator.vibrate?.(30)}catch(x){}
  await send({h:1,f:'trainer_report',n:c.name,b:{client:c.id,r:{rid:P.rid,d:P.d,f:P.f,next:P.nx0,hw:'',n:P.f===1?P.n:'',med:!!P.med}}});wait();go('card')},
 async td(id,i){const t=H.trials.find(x=>x.id===id);await send({f:'trainer_trial',n:t.who||t.name,b:{lead:id,res:['רוצה להמשיך','מתלבט','לא מתאים'][i]}});R()},
 cp(){navigator.clipboard?.writeText(`${H.name}, ${H.month} שיעורים החודש, ${nis(H.month*H.rate)}`).then(()=>{$('[data-a=cp]').textContent='הועתק'})},
 out(){if(Q.length&&!P?.sure){P={sure:1};msg='יש דיווחים שעוד לא נשלחו. לחיצה נוספת על יציאה תמחק אותם.';R();return}API.anon('trainer_logout',{token:tok}).catch(()=>{});['tok','home','q','bad'].forEach(k=>ls.s('azel.t.'+k,null));tok=H=null;Q=[];bad=[];P=null;v='list';msg='';R()}};
document.addEventListener('click',ev=>{const b=ev.target.closest('[data-a]');if(!b||b.disabled)return;const[a,...r]=b.dataset.a.split(':');A[a]?.(...r)});
document.addEventListener('change',ev=>{const i=ev.target.id;if(i==='pw'){hold();amend();R()}else if(i==='pd'){hold();R()}});
document.addEventListener('submit',async ev=>{ev.preventDefault();const f=ev.target,d=Object.fromEntries(new FormData(f)),b=f.querySelector('[type=submit]');b.disabled=true;
 try{if(f.dataset.f==='login'){const r=await API.anon('trainer_login',{phone:d.phone,code:d.code.trim()});if(r.ok){tok=r.token;ls.s('azel.t.tok',tok);H=null;v='list';msg='';await load();if(H)flush();return}msg=r.why==='locked'?'יותר מדי ניסיונות. לנסות שוב בעוד רבע שעה.':'הטלפון או הסיסמה לא נכונים.'}
 else{const r=await API.anon('trainer_new_code',{token:tok,old_code:d.o,new_code:d.n});if(!r.ok&&r.why==='login')return lose();msg=r.ok?'הסיסמה הוחלפה.':r.why==='weak'?'קלה מדי לניחוש. לבחור ספרות אחרות.':r.why==='locked'?'יותר מדי ניסיונות. לנסות שוב בעוד רבע שעה.':'הסיסמה הנוכחית לא נכונה.'}}catch(x){msg='אין חיבור לאינטרנט. לנסות שוב.'}
 const p=d.phone;R();if(p&&$('#ph'))$('#ph').value=p});
addEventListener('online',flush);document.addEventListener('visibilitychange',()=>{if(document.hidden)rel();else{flush();if(!Q.length&&v==='list')load()}});setInterval(()=>{if(Q.length)flush()},20000);
R();if(tok)Q.length?flush().then(load):load();
if('serviceWorker'in navigator&&location.protocol==='https:')navigator.serviceWorker.register('../sw.js').catch(()=>{});
}
