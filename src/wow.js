
/* ---------- מצב שיחה: מה אומרים, ומה שומעים נשמר בלחיצה ---------- */
const NEED=['לעלות מדרגות','לקום ולשבת בקלות','יציבות והליכה','נוקשות וכאבים','לחזור לפעילות','מסגרת ומישהו קבוע'],WHEN=['בוקר','צהריים','אחר הצהריים'];
const OBJ={lead:[['זה יקר','אני מבין. בשביל זה מתחילים בשיעור אחד, בלי התחייבות. אחרי שיעור אחד תדעו אם זה שווה את זה.'],['ההורה לא רוצה','זה קורה הרבה. לא מדברים על כושר, מדברים על משהו שחשוב לו. אפשר שאתקשר אליו לשיחת היכרות, בלי למכור כלום.'],['יש בעיה בריאותית','טוב שאמרת. לפני שמתחילים ממלאים שאלון, ואם צריך מביאים אישור מהרופא. בלי זה לא מתאמנים.'],['נחשוב על זה','בטח. מה הדבר שהכי חשוב לכם לברר? אחזור אליך בעוד יומיים, מתאים?']],ren:[['זה יקר','הבנתי. אפשר להמשיך בקצב של פעם בשבוע, או בכרטיסייה קטנה יותר. מה מתאים?'],['לא רואים שינוי','תודה שאמרת. בוא נעבור יחד על השיעורים שהיו, ונחליט על מטרה אחת שתרגישו ביומיום.'],['רוצים הפסקה','אפשר להקפיא עד 4 שבועות. נקבע כבר עכשיו מתי חוזרים, כדי לא לאבד את מה שהושג.']]};
let CL=null,ctm=null;
const chips=(f,o,v)=>`<div class="cch" role="group">${o.map((x,i)=>{const[k,t]=Array.isArray(x)?x:[x,x];return`<button type="button" aria-pressed="${v===k}" data-a="cs:${f}:${i}">${e(t)}</button>`}).join('')}</div>`;
const steps=()=>{if(CL.k==='lead'){const l=S.leads[CL.id],w=l.who,m=match(l.area).filter(t=>free(t)>0),f=l.g==='f',me=role==='sales'?'אני מהצוות של גיא גרינר':'זה גיא גרינר';return[
 ['פותחים',`היי ${l.name}, ${me}. ${w?`פנית לגבי ${w}`:'השארת אצלנו פרטים'}. תפסתי אותך בזמן טוב?`,l.note?`<p class="chint">רשום בפנייה: ${e(l.note)}</p>`:''],
 ['מקשיבים',`${f?'ספרי':'ספר'} לי, מה הכי קשה היום ${w?`ל${w}`:'לך'}? ומה הייתם רוצים שיחזור?`,chips('need',NEED,l.need)],
 ...(w?[['בודקים מי רוצה',`ומה ${w} ${G(l.wg,'אומר','אומרת')} על זה? ${G(l.wg,'הוא יודע','היא יודעת')} שדיברנו?`,chips('ready',[[0,'עוד לא יודעים'],[1,G(l.wg,'מתלבט','מתלבטת')],[2,'רוצה']],l.ready)]]:[]),
 ['מתאימים',`איפה ${w?`${w} ${G(l.wg,'גר','גרה')}`:'נוח לך'}, ומתי נוח להתאמן?`,`<label for="car">אזור<select id="car">${opt(AREAS,l.area)}</select></label>${chips('when',WHEN,l.when)}<p class="chint">${m.length?`פנויים: ${m.map(t=>e(t.name)).join(', ')}`:'אין כרגע מאמן פנוי באזור. לא להבטיח תאריך.'}</p>`],
 l.who&&l.ready<2?['מציעים צעד קטן',`אני מציע שלא נתחיל משיעור. אתקשר ל${w} לשיחה של חמש דקות, רק להכיר. אם ${G(l.wg,'ירצה','תרצה')}, נקבע שיעור ניסיון.`,'']:['מציעים ניסיון',`אני מציע להתחיל בשיעור ניסיון אחד${l.need?`, ונתמקד ב${l.need.startsWith('ל')?'מטרה "'+l.need+'"':l.need}`:''}. ${m[0]?`${m[0].name} ${G(m[0].g,'יגיע','תגיע')} אליכם הביתה`:'המאמן יגיע אליכם הביתה'}. העלות ${nis(+set()[['ירושלים','באר שבע'].includes(l.area)?'trialP':'trialC'])}. איזה יום נוח?`,''],
 ['איך זה נגמר?','',`<div class="cend">${bt('נקבע ניסיון','ce:trial','p')}${w?bt('מחכים להורה','ce:par'):''}${bt('צריכים לחשוב','ce:talk')}${bt('לא מתאים','ce:lost')}</div>`]]}
 const c=S.clients[CL.id],p=payer(c),n=he(c),g=feels(c).filter(x=>x===3).length,you=p.self;return[
 ['פותחים בהתקדמות',`היי ${p.name}, זה גיא. ${you?G(c.g,'אתה','את'):n} כבר ${used(c)} שיעורים איתנו, ו-${g} מהם הסתיימו בהרגשה מצוינת.`,''],
 ['שואלים ומקשיבים',`מה השתנה מאז שהתחלנו? ${you?`מה ${G(c.g,'אתה מרגיש','את מרגישה')} ביומיום?`:`מה ${G(p.g,'אתה רואה','את רואה')} אצל ${G(c.g,'אבא','אמא')}?`.replace(/אצל (אבא|אמא)/,'אצל '+n)}`,''],
 ['המטרה הבאה',`${c.goal?`התחלנו עם "${c.goal}". `:''}מה הדבר הבא שהכי יעשה הבדל?`,`<label for="cgo">במילים שלהם<input id="cgo" value="${e(CL.goal??'')}"></label>`],
 ['מציעים המשך',`כדי להגיע לשם אני מציע ${CL.size||12} שיעורים, באותו יום ושעה${tn(c.trainer)!=='ללא מאמן'?` עם ${tn(c.trainer)}`:''}.${price(CL.size||12)?` העלות ${nis(price(CL.size||12))}.`:''} להמשיך לשריין?`,chips('size',[5,12,20,24].filter(x=>price(x)).map(x=>[x,x+' שיעורים']),CL.size||12)],
 ['איך זה נגמר?','',`<div class="cend">${bt('חידשו, שולם','ce:ren1','p')}${bt('חידשו, עוד לא שולם','ce:ren0')}${bt('צריכים זמן','ce:wait')}${bt('לא ממשיכים','ce:leave')}</div>`]]};
const callR=()=>{const o=$('#call');if(!CL){o.hidden=true;o.innerHTML='';clearInterval(ctm);return}const s=steps();CL.i=Math.max(0,Math.min(CL.i,s.length-1));const x=s[CL.i],ph=CL.k==='lead'?S.leads[CL.id].phone:payer(S.clients[CL.id]).phone,ob=OBJ[CL.k==='lead'?'lead':'ren'];o.hidden=false;
 o.innerHTML=`${CL.k==='lead'?`<div class="por">${bigCard({name:S.leads[CL.id].who||S.leads[CL.id].name},[],12,{t:'הכרטיסייה הראשונה מחכה'}).replace(/<span class="kl.*?<\/span>/,'')}</div>`:`<div class="por">${bigCard(S.clients[CL.id],S.clients[CL.id].log,S.clients[CL.id].card?.size||0,{t:'עם '+e(tn(S.clients[CL.id].trainer))})}</div>`}<div class="cin"><div class="ctop"><div class="cbar" aria-label="שלב ${CL.i+1} מתוך ${s.length}">${s.map((_,i)=>`<i class="${i<CL.i?'dn':i===CL.i?'on':''}"></i>`).join('')}</div><div class="row sp"><span class="num" id="ctime">0:00</span>${ph?`<a class="bt p sm" href="tel:${e(String(ph).replace(/[^\d+]/g,''))}">${ic('phone')}חיוג</a>`:''}<button type="button" class="x" data-a="cx" aria-label="סגירת השיחה">${ic('x')}</button></div></div>
 <div class="cmid ${CL.mv?'mv':''}"><span class="ckick">${x[0]}</span>${x[1]?`<p class="csay">${e(x[1])}</p>`:`<p class="csay">${CL.k==='lead'?e(S.leads[CL.id].who||S.leads[CL.id].name):e(S.clients[CL.id].name)}</p>`}${x[2]}${CL.i>0&&CL.i<s.length-1?`<details class="cob" ${CL.ob?'open':''}><summary>שמעת התנגדות?</summary>${ob.map(q=>`<div><b>"${q[0]}"</b><p>${q[1]}</p></div>`).join('')}</details>`:''}</div>
 <div class="cbot">${CL.i?bt('הקודם','cp'):''}${CL.i<s.length-1?bt('הבא','cn','p'):'<span></span>'}</div></div>`;CL.mv=0;tick()};
const tick=()=>{const s=Math.floor((Date.now()-CL.t)/1000),o=$('#ctime');if(o)o.textContent=Math.floor(s/60)+':'+String(s%60).padStart(2,'0')};
const keepGo=()=>{if($('#cgo'))CL.goal=$('#cgo').value.trim()};
const callA={call(k,id){$('#ts').innerHTML='';CL={k,id,i:0,t:Date.now(),mv:1};ui.dr=null;drawer();callR();clearInterval(ctm);ctm=setInterval(tick,1000)},cx(){keepGo();CL=null;callR();render()},cn(){keepGo();CL.i++;CL.mv=1;callR()},cp(){keepGo();CL.i--;CL.mv=1;callR()},
 cs(f,i){keepGo();const v={need:NEED,when:WHEN,ready:[0,1,2],size:[5,12,20,24].filter(x=>price(x))}[f][+i];if(CL.k==='lead')tx('',ed=>ed('leads',CL.id,l=>{l[f]=v}));else CL[f]=v;callR()},
 ce(r){keepGo();const c=CL,id=c.id;CL=null;callR();
  if(r==='trial')return A.form('trial',id);if(r==='par'||r==='talk'||r==='lost')return A[r](id);
  if(r==='wait')return tx('נרשם. יחזור לרשימה בעוד 3 ימים',ed=>{queue().filter(x=>x.c?.id===id&&x.act==='renew').forEach(x=>dn(ed,x.k,D(3)))});
  if(r==='leave')return A.leave(id);
  tx('כרטיסייה חדשה נפתחה',ed=>{closeQ(ed,['renew'],id);renewCard(ed,id,c.size||12,r==='ren1',c.goal)});A.open(id)}};
const renewCard=(ed,id,size,paid,goal)=>{ed('clients',id,c=>{const L=c.card?left(c):0;if(c.card)c.past.push({...c.card,end:D(),out:'renewed',log:c.log});c.log=[];if(goal)c.goal=goal;c.status='active';openCard(c,size,paid);if(L>0)c.card.size+=L});feed(ed,`${S.clients[id].name} ${G(S.clients[id].g,'חידש','חידשה')} כרטיסייה`)};

/* ---------- תמונת התקדמות למשפחה ---------- */
const im=n=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.src=getComputedStyle(document.documentElement).getPropertyValue('--i-'+n).trim().replace(/^url\(["']?|["']?\)$/g,'')});
const drawCard=async c=>{try{await Promise.all(['200','300','400','600'].map(w=>document.fonts.load(w+" 40px Assistant",'אב12')))}catch(x){}
 const[sl,we,go,rd,ma]=await Promise.all(['slab','well','gold','red','marble'].map(im)),W=1080,H=1350,k=document.createElement('canvas');k.width=W;k.height=H;const g=k.getContext('2d'),F=(w,s)=>{g.font=`${w} ${s}px Assistant,Arial,sans-serif`},T=(t,x,y,a='right',col='#1d1a19')=>{g.textAlign=a;g.fillStyle=col;g.fillText(t,x,y)};g.direction='rtl';
 {const q=g.createLinearGradient(0,0,W,H);q.addColorStop(0,'#a8283d');q.addColorStop(1,'#7a1326');g.fillStyle=q}g.fillRect(0,0,W,H);
 /* הלוח: תשעה חלקים, כמו ב-CSS */
 const X=-20,Y=-10,w=W+40,h=H-30,b=205,s=164,m=sl.width-2*s;[[0,s,X,b],[s,m,X+b,w-2*b],[s+m,s,X+w-b,b]].forEach(([sx,sw,dx,dw])=>[[0,s,Y,b],[s,m,Y+b,h-2*b],[s+m,s,Y+h-b,b]].forEach(([sy,sh,dy,dh])=>g.drawImage(sl,sx,sy,sw,sh,dx,dy,dw,dh)));
 g.save();g.beginPath();g.roundRect(X+100,Y+100,w-200,h-200,55);g.clip();g.globalCompositeOperation='multiply';g.drawImage(ma,60,70,1400,1000*1.15);g.restore();
 const R=940,n=c.card.size,u=used(c),co=n<=6?n:n<=14?Math.ceil(n/2):n<=24?Math.ceil(n/3):10,p=Math.min(134,800/co),z=p*.82*1.82;let q=120;F(300,q);while(g.measureText(he(c)).width>560&&q>60){q-=6;F(300,q)}T(he(c),R,250);F(600,38);T('אצל גיא',140,236,'left');
 const at=i=>[R-p*(i%co+.5)-z/2,340+p*(Math.floor(i/co)+.5)-z/2];for(let i=0;i<n;i++)g.drawImage(we,...at(i),z,z);for(let i=u;i<n;i++)g.drawImage(n-u===1?rd:go,...at(i),z,z);
 const N=String(tot(c));F(200,250);T(N,R+6,990);const nw=g.measureText(N).width;F(400,54);T('שיעורים',R-nw-34,930);F(400,40);T('מאז שהתחלנו',R-nw-34,986,'right','#5f5854');
 if(c.goal){let s=44;F(400,s);while(g.measureText('בדרך: '+c.goal).width>800&&s>26){s-=2;F(400,s)}T('בדרך: '+c.goal,R,1110)}
 return k};
const cardA={async pic(id){$('#ts').innerHTML='';const c=S.clients[id],k=await drawCard(c),url=k.toDataURL('image/png'),o=$('#pic');o.hidden=false;o.innerHTML=`<div><img src="${url}" alt="כרטיס ההתקדמות של ${e(c.name)}"><div class="row">${bt('שיתוף','share','p')}${bt('סגירה','px0')}</div><p class="s">אפשר גם לחיצה ארוכה על התמונה כדי לשמור או לשלוח.</p></div>`;cardA.k=k;cardA.n=he(c)},
 px0(){$('#pic').hidden=true;$('#pic').innerHTML=''},
 share(){cardA.k.toBlob(async b=>{const f=new File([b],'azel-guy.png',{type:'image/png'});try{if(navigator.canShare?.({files:[f]})){await navigator.share({files:[f]});return}}catch(x){if(x.name==='AbortError')return}try{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='azel-guy.png';a.click()}catch(x){}toast('אם התמונה לא ירדה, לחיצה ארוכה עליה שומרת אותה')})}};
Object.assign(A,callA,{pic:cardA.pic,px0:cardA.px0,share:cardA.share});
