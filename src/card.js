/* הכרטיסייה: אותה אחת אצל גיא ואצל המאמן.
   ניקוב = שיעור. הגובה של החור = ההרגשה: למעלה מצוין, באמצע בסדר, למטה קשה.
   התבליט נוצר מהשיעורים עצמם: כרטיסייה חדשה שטוחה, וכל שיעור מרים עוד רכס. */
const hsh=s=>{let h=2166136261;for(const c of String(s)){h^=c.charCodeAt();h=Math.imul(h,16777619)}return h>>>0};
const STK=n=>!n?0:n<=5?5:n<=12?12:n<=20?20:24;
/* קווים מאחור לפנים. v = ההרגשה (0 עוד לא היה), m = הקו הראשי של השיעור */
const ridge=(id,n,f,W,top,base,amp)=>{const r=k=>hsh(id+k)%1000/1000,per=Math.max(1,Math.round(44/n)),M=n*per,st=(base-top)/M,al=v=>v===undefined?0:[.42,.1,.55,1][v],o=[];
 const pk=[0,1,2,3,4].map(i=>[.08+.21*i+(r('p'+i)-.5)*.13,.045+r('w'+i)*.06,.3+r('h'+i)*.7,r('d'+i)*6]);
 for(let i=M-1;i>=0;i--){const k=Math.floor(i/per),q=(i%per+1)/per,A=(al(k?f[k-1]:f[0]===undefined?undefined:0)*(1-q)+al(f[k])*q)*amp,t=i/M*5,y0=base-i*st;let d='';
  for(let x=0;x<=W;x+=5){const u=x/W;let s=0;for(const[c,w,h,p]of pk){const z=(u-c-Math.sin(t+p)*.05)/w;s+=h*(.75+.25*Math.sin(t*1.7+p))*Math.exp(-z*z/2)}s+=.025*Math.sin(u*34+t*4)+.015*Math.sin(u*61-t*6);const e=Math.min(1,Math.min(u,1-u)*6);d+=(x?'L':'M')+x+' '+(y0-Math.max(0,s)*A*e*e).toFixed(1)}
  o.push({d,k,v:f[k],m:q===1})}return o};
let rid=0;
const relief=(id,n,f,o)=>{const{W=346,H,top,base,amp,nw}=o,g='rg'+rid++;return`<svg class="rl" viewBox="0 0 ${W} ${H}" preserveAspectRatio="none" aria-hidden="true"><defs><radialGradient id="${g}" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="${Math.round(Math.hypot(W,H)*.95)}"><stop offset="0" style="stop-color:var(--a)"/><stop offset=".62" style="stop-color:var(--b)"/><stop offset="1" style="stop-color:var(--b2)"/></radialGradient></defs><rect width="${W}" height="${H}" fill="url(#${g})"/>${ridge(id,n,f,W,top,base,amp).map(p=>`<path class="${p.v===undefined?'e':p.v===1?'x':''}${p.m?' m':''}${nw&&p.k===f.length-1?' nw':''}" fill="url(#${g})" d="${p.d}"/>`).join('')}</svg>`};
const holes=(l,n,big,nw)=>{const co=big&&n>15?12:n,z=Math.max(4,Math.min(big?18:11,Math.floor((big?252:276)/co)-1));let o='';
 for(let b=0;b<n;b+=co){let h='';for(let i=b;i<Math.min(n,b+co);i++){const x=l[i],v=x?x.f||2:0;for(let r=3;r;r--)h+=`<i${v===r?` class="p${x.f===1?' x':''}${x.f?'':' o'}${nw&&i===l.length-1?' nw':''}"`:''} style="grid-area:${4-r}/${i-b+1}"></i>`}
  if(big&&l.length<n&&l.length>=b&&l.length<b+co)h+=`<u style="grid-area:1/${l.length-b+1}/4"></u>`;
  o+=`<span class="hb">${big?'<span class="lb"><span>מצוין</span><span>בסדר</span><span>קשה</span></span>':''}<span class="hm" style="--co:${co};--z:${z}px">${h}</span></span>`}
 return`<span class="hs${big&&n>15?' two2':''}" role="img" aria-label="${l.length} מתוך ${n}">${o}</span>`};
const fs=l=>l.map(x=>x.f||0);
/* כרטיסייה ברשימה, וכרטיסייה פתוחה */
const strip=(p,l,n,o={})=>`<span class="k s${STK(n)}${o.rel?' rel':''}">${o.rel&&n?relief(p.id,n,fs(l),{H:250,top:88,base:160,amp:38}):''}<span class="kh"><b class="kn">${e(p.name)}</b>${n?`<span class="kc"><b>${l.length}</b> מתוך ${n}</span>`:''}</span>${n?holes(l,n):'<span class="kz">אין כרטיסייה פתוחה</span>'}</span>`;
const bigCard=(p,l,n,o={})=>{const H=n>15?452:392;return`<div class="k big s${STK(n)}" style="--H:${n?H:200}px">${n?relief(p.id,n,fs(l),{H,top:100,base:214,amp:64,nw:o.nw}):''}<div class="kh"><b class="kn">${e(p.name)}</b><span class="kt">${o.t||''}</span></div>${n?`<div class="kb"><div class="kc"><b>${l.length}</b><span>מתוך ${n}</span></div>${holes(l,n,1,o.nw)}</div>`:'<div class="kb">אין כרטיסייה פתוחה</div>'}</div>`};
const lvl=f=>`<span class="lv f${f}" aria-hidden="true"><i></i><i></i><i></i></span>`;
const ini=t=>`<span class="ini">${e(t.name[0]||'')}</span>`;
