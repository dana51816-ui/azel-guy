/* הכרטיסייה: אותה אחת אצל גיא ואצל המאמן. לוח אבן עם גומות.
   כדור = שיעור שנשאר. ניקוב = כדור יוצא. כשנשאר אחד, הוא אדום. */
const lf=(L,n=1)=>!n?'אין כרטיסייה פתוחה':L<=0?'נגמרה':L===1?'שיעור אחרון':`נשארו ${L}`;
const wells=(u,n,big,nw)=>{const co=n<=6?n:n<=14?Math.ceil(n/2):n<=24?Math.ceil(n/3):10,L=n-u;let h='';
 for(let i=0;i<n;i++)h+=`<i${i>=u?` class="${L===1?'r':'g'}"`:nw&&i===u-1?` class="nw ${L?'g':'r'}"`:''}></i>`;
 return`<span class="ws${big?' bg':''}" style="--co:${co};--pt:${big?56:Math.min(25,Math.floor(168/co))}px" role="img" aria-label="נשארו ${L} מתוך ${n}">${h}</span>`};
const red=(L,n)=>n&&L<=1?' rd':'';
/* ברשימה: לוח קטן. מי שבשיעור האחרון מקבל לוח גדול */
const tile=(p,l,n,o={})=>{const L=n-l.length,hot=!o.flat&&n>1&&L===1;return`<div class="k${hot?' hot':''}"><button type="button" class="cov" data-a="${o.a}" aria-label="הכרטיסייה של ${e(p.name)}, ${lf(L,n)}"></button><div class="kh"><b class="kn">${e(p.name)}</b><span class="kl${red(L,n)}">${lf(L,n)}</span>${o.note||(o.sub?`<span class="ks">${o.sub}</span>`:'')}</div>${n?wells(l.length,n,hot):''}${o.foot?`<div class="kf">${o.foot}</div>`:''}</div>`};
const bigCard=(p,l,n,o={})=>{const L=n-l.length;return`<div class="k big"><div class="kh"><b class="kn">${e(p.name)}</b><span class="kl${red(L,n)}">${lf(L,n)}</span></div>${n?wells(l.length,n,1,o.nw):''}${o.t?`<span class="kt">${o.t}</span>`:''}</div>`};
/* ההרגשה: כדור לכל שיעור, עד 12 האחרונים. למעלה = מצוין, באמצע = בסדר, למטה ואדום = קשה */
const bars=l=>{const x=l.filter(y=>y.f).slice(-12),n=v=>x.filter(y=>y.f===v).length;return x.length?`<div class="md" role="img" aria-label="${x.length} השיעורים האחרונים: ${n(3)} מצוין, ${n(2)} בסדר, ${n(1)} קשה"><span class="ml"><b>מצוין</b><b>בסדר</b><b>קשה</b></span><span class="mb">${x.map(y=>`<i class="m${y.f}"></i>`).join('')}</span></div>`:''};
const ini=t=>`<span class="ini">${e(t.name[0]||'')}</span>`;
