"""גרסת התנסות בעמוד אחד: ניהול + מאמן, בלי מסד נתונים"""
import base64,pathlib,re
r=lambda n:pathlib.Path('src/'+n).read_text()
def scope(h,root):
    h=re.sub(r"document\.addEventListener\('(click|input|change|submit)'",root+r".addEventListener('\1'",h)
    return h
a=scope(r('app.js').replace('/*WOW*/',r('wow.js')).replace('/*CARD*/',r('card.js')),'MG').replace("$=s=>document.querySelector(s)","MG=document.getElementById('mg'),$=s=>MG.querySelector(s)",1)
def R(h,x,y):
    assert h.count(x)==1,(h.count(x),x[:60]);return h.replace(x,y)
a=R(a,"{const h=location.hash.slice(1),rec=API.ready&&API.fromLink();if(V[h])ui.v=h;S=demo();","{const h=location.hash.slice(1),rec=false;if(V[h])ui.v=h;S=demo();window.TRY_PULL=()=>pull();window.TRY_SW=()=>{ui.dr=null;ui.ph=null;ui.v='clients';try{history.replaceState(null,'','#clients')}catch(x){}S=blank();return setMode('real')};window.TRY_SAY=t=>toast(t);")
a=R(a,"const appUrl=()=>new URL('m/',location.href.split('#')[0]).href;","const appUrl=()=>'(כאן יהיה הקישור לאפליקציה)';")
a=R(a,"<b>${mode==='demo'?'הדגמה':'העסק של גיא'}</b>${mode==='demo'?'כל השמות והמספרים מומצאים':'נשמר ומשותף'}","<b>${window.REAL?'העסק של גיא':'הדגמה'}</b>${window.REAL?'נשמר בענן, פרטי':'כל השמות והמספרים מומצאים'}")
a=R(a,"const s=set(),me=`<section style=\"display:grid;gap:12px\"><h2>החשבון</h2><p>${{owner:'כניסת בעלים, רואה הכול.',manager:'כניסת ניהול, רואה הכול.',sales:'כניסת מכירות, רואה פניות בלבד.'}[role]}</p>","const s=set(),me=!window.REAL?`<section style=\"display:grid;gap:12px\"><h2>הדגמה</h2><p>הכול מומצא, ונשמר רק בדפדפן הזה עד סוף היום. את המתאמנים האמיתיים מכניסים ב\"העסק האמיתי\", למעלה.</p><div class=\"row\">${bt('להתחיל מחדש','again')}</div></section>`:`<section style=\"display:grid;gap:12px\"><h2>גיבוי</h2><p>פעם בשבוע מורידים קובץ גיבוי ושומרים אותו במקום פרטי. ממנו מעבירים אחר כך לגרסה המלאה.</p>")
a=R(a,"${bt('החלפת סיסמה','pass')}${bt('יציאה','out')}","")
a=R(a,"mode==='real'&&id!=='guy'?access(t,id)","mode==='real'&&id!=='guy'&&!window.REAL?access(t,id)")
a=R(a,"a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=`azel-guy-${D()}.json`;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000)}","nm=`azel-guy-${D()}.json`;(async()=>{try{const d=await window.claude?.use?.('downloads');if(!d)throw 0;await d.save({filename:nm,data:b})}catch(x){toast('הקובץ לא נשמר. לנסות שוב מהמחשב')}})()}")
a=R(a,"${mode==='demo'?'עכשיו: הדגמה':'עכשיו: העסק של גיא'}","איפה יישמרו הנתונים")
a=R(a,"'הנתונים נשמרים במסד הנתונים של העסק. כל שינוי שומר גם את הגרסה שלפניו, ל-180 יום.'","(window.REAL?'כאן, בעמוד הזה, בענן. הוא פרטי עד שמשתפים אותו, ומי שמקבל הרשאת עריכה רואה הכול.':'בהדגמה: בדפדפן הזה בלבד.')")
a=R(a,"const A={\n","const A={again(){API.reseed();stop();setMode('real')},\n")
a=R(a,"try{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='azel-guy.png';a.click()}catch(x){}toast('אם התמונה לא ירדה, לחיצה ארוכה עליה שומרת אותה')","try{const d=await window.claude?.use?.('downloads');if(d){await d.save({filename:'azel-guy.png',data:b});return}}catch(x){}toast('לחיצה ארוכה על התמונה שומרת אותה')")
t=scope(r('trainer.js').replace('/*CARD*/',r('card.js')),'TW').replace("$=s=>document.querySelector(s)","TW=document.getElementById('tw'),$=s=>TW.querySelector(s)",1)
t=R(t,"R();if(tok)Q.length","window.TRY_LOAD=()=>{if(!P)load()};R();if(tok)Q.length")
t=t.split("if('serviceWorker'")[0];a=a.split(" if('serviceWorker'")[0]+"}\n"
t=R(t,'<button class="bt p" type="submit">כניסה</button>','<button class="bt p" type="submit">כניסה</button><p>לניסיון: טלפון <b dir="ltr">0520000001</b>, סיסמה <b dir="ltr">482615</b></p>')
base=r('data.js')
css=r('style.css')
for n in('slab','well','gold','red','marble','film','still'):css=css.replace(f'%{n}%','data:image/webp;base64,'+base64.b64encode(pathlib.Path(f'src/img/{n}.webp').read_bytes()).decode())
css+='''
#sw{position:sticky;top:0;z-index:60;background:#78142a;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:center;gap:4px;padding:6px 10px}#sw button{min-height:44px;padding:0 14px;border-radius:99px;font-weight:500;color:var(--mut);white-space:nowrap}#sw [aria-pressed=true]{background:#fff;color:#1d1a19}#mg[hidden],#tw[hidden]{display:none}#sw span{color:var(--mut);white-space:nowrap}#sw i{width:1px;height:22px;background:var(--line);margin:0 6px}#sw.wait [data-w=real]{opacity:.5}
#tw #t{min-height:0}#tw .lg0{min-height:calc(100dvh - 57px)}@media(min-width:821px){aside{top:57px!important;height:calc(100dvh - 57px)!important}}'''
h='''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>אצל גיא</title>
<meta name="claude:search" content="מערכת לניהול עסק אימונים לגיל השלישי, גרסת התנסות עם נתונים מומצאים: מסך ניהול לבעל העסק ואפליקציית מאמן עם כניסה בטלפון וסיסמה אישית, ניקוב בנגיעה אחת לפי ההרגשה בשיעור, כרטיסיות שמראות כמה שיעורים נשארו לכל לקוח, פניות, שכר וקמפיין. בעברית.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Assistant:wght@200..800&display=swap" rel="stylesheet">
<style>'''+css+'''</style></head><body>
<div id="sw" role="group" aria-label="מה מוצג"><span>הדגמה:</span><button type="button" data-w="mg" aria-pressed="true">גיא</button><button type="button" data-w="tw" aria-pressed="false">מאמן</button><i></i><button type="button" data-w="real" aria-pressed="false">העסק האמיתי</button></div>
<div id="mg"><div id="net" hidden></div><div id="app"><aside id="side" aria-label="ניווט"></aside><main></main></div><nav id="bar" aria-label="ניווט"></nav>
<div id="dr"><button type="button" class="sc" data-a="close" aria-label="סגירה" tabindex="-1"></button><section role="dialog" aria-modal="true" tabindex="-1"></section></div>
<div id="pal" role="dialog" aria-label="חיפוש"><div><input id="pq" placeholder="שם, מסך או פעולה" aria-label="חיפוש" autocomplete="off"><ul id="pr"></ul></div></div><div id="ts" aria-live="polite"></div><div id="call" role="dialog" aria-modal="true" aria-label="מצב שיחה" hidden></div><div id="pic" role="dialog" aria-modal="true" aria-label="תמונת התקדמות" hidden></div><div id="gate" hidden></div></div>
<div id="tw" hidden><div id="t"></div></div>
<script>{'''+base+r('try-backend.js')+'''}</script>
<script>{'''+base+a+'''}</script>
<script>{'''+base.split('const demo')[0]+t+'''}</script>
<script>{const s=document.getElementById('sw'),g=i=>document.getElementById(i),mark=w=>s.querySelectorAll('[data-w]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.w===w)),show=t=>{g('mg').hidden=t;g('tw').hidden=!t;scrollTo(0,0)},mem=v=>{try{localStorage.setItem('azel.last',v)}catch(x){}};let busy=0;
const go=async w=>{if(busy)return;busy=1;try{if(w==='real'){if(!window.REAL){mark('real');s.classList.add('wait');const ok=await AZEL_API.real();s.classList.remove('wait');if(!ok){mark('mg');mem('mg');show(false);window.TRY_SAY('השמירה לא זמינה כרגע. לוודא שמחוברים לחשבון ולנסות שוב');return}window.REAL=true;await window.TRY_SW()}mark('real');mem('real');show(false)}
else{if(window.REAL){AZEL_API.demo();window.REAL=false;await window.TRY_SW()}mark(w);mem(w==='mg'?'mg':'mg');show(w==='tw');if(w==='mg')window.TRY_PULL();else window.TRY_LOAD()}}finally{busy=0}};
s.addEventListener('click',e=>{const b=e.target.closest('[data-w]');if(b)go(b.dataset.w)});let l=null;try{l=localStorage.getItem('azel.last')}catch(x){}if(l==='real')go('real')}</script></body></html>'''
# בלי מספרי טלפון בקישורים, כדי שלא תישלח הודעה לאדם אמיתי
assert h.count('`https://wa.me/${n}?text=')==2;h=h.replace('`https://wa.me/${n}?text=','`https://wa.me/${window.REAL?n:""}?text=')
pathlib.Path('try.html').write_text(h)
