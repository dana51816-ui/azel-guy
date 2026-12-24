/* שכבת הרשת: כניסת ניהול + קריאות לפונקציות במסד */
{const C=window.AZEL||{},K='azel.auth';let s=null;try{s=JSON.parse(localStorage.getItem(K))}catch(x){}
const keep=v=>{s=v;try{v?localStorage.setItem(K,JSON.stringify(v)):localStorage.removeItem(K)}catch(x){}};
const raw=async(p,body,tok,method='POST')=>{const c=new AbortController(),t=setTimeout(()=>c.abort(),20000);let r;try{r=await fetch(C.url+p,{method,signal:c.signal,headers:{'content-type':'application/json',apikey:C.key,...(tok?{authorization:'Bearer '+tok}:{})},body:JSON.stringify(body||{})})}catch(x){throw Object.assign(new Error('net'),{net:1})}finally{clearTimeout(t)}
 const x=await r.text();let j=null;try{j=x?JSON.parse(x):null}catch(q){}if(!r.ok)throw Object.assign(new Error(j?.message||j?.msg||'שגיאה'),{status:r.status,code:j?.code||j?.error_code});return j};
const save=j=>keep({a:j.access_token,r:j.refresh_token,x:Date.now()+(j.expires_in-60)*1000});
let rf=null;const fresh=()=>rf||(rf=(async()=>{try{save(await raw('/auth/v1/token?grant_type=refresh_token',{refresh_token:s.r}))}catch(x){if(!x.net)keep(null);throw x}finally{rf=null}})());
window.AZEL_API={ready:!!(C.url&&C.key),get on(){return!!s},
 async login(email,password){save(await raw('/auth/v1/token?grant_type=password',{email,password}))},
 async recover(email){await raw('/auth/v1/recover?redirect_to='+encodeURIComponent(location.origin+location.pathname),{email})},
 /* חזרה מקישור איפוס או הזמנה במייל */
 fromLink(){const h=new URLSearchParams(location.hash.slice(1));if(!h.get('access_token'))return false;save({access_token:h.get('access_token'),refresh_token:h.get('refresh_token'),expires_in:+h.get('expires_in')||3600});history.replaceState(null,'',location.pathname);return['recovery','invite'].includes(h.get('type'))},
 async setPassword(password){await raw('/auth/v1/user',{password},s.a,'PUT')},
 logout(){const a=s?.a;keep(null);if(a)raw('/auth/v1/logout',{},a).catch(()=>{})},
 async rpc(f,b){if(!s)throw Object.assign(new Error('login'),{status:401});if(Date.now()>s.x)await fresh();try{return await raw('/rest/v1/rpc/'+f,b,s.a)}catch(x){if(x.status!==401)throw x;await fresh();return raw('/rest/v1/rpc/'+f,b,s.a)}},
 anon:(f,b)=>raw('/rest/v1/rpc/'+f,b)}}
