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
