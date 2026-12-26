#!/usr/bin/env python3
"""src -> web. מריצים אחרי כל שינוי: python3 build.py"""
import base64,hashlib,pathlib
s=pathlib.Path('src');w=pathlib.Path('web');(w/'m').mkdir(parents=True,exist_ok=True)
r=lambda n:(s/n).read_text()
css=r('style.css')
for n in('slab','well','gold','red','marble','film','still'):css=css.replace(f'%{n}%','data:image/webp;base64,'+base64.b64encode((s/f'img/{n}.webp').read_bytes()).decode())
(w/'app.css').write_text(css)
(w/'app.js').write_text('{\n'+r('data.js')+r('app.js').replace('/*WOW*/',r('wow.js')).replace('/*CARD*/',r('card.js'))+'}\n')
base=r('data.js').split('const demo')[0].split('function demo')[0]
(w/'m/trainer.js').write_text('{\n'+base+r('trainer.js').replace('/*CARD*/',r('card.js'))+'}\n')
(w/'api.js').write_text(r('api.js'))
if not (w/'config.js').exists():(w/'config.js').write_text(r('config.js'))
head=lambda t,p:f'''<!DOCTYPE html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title><meta name="robots" content="noindex"><meta name="theme-color" content="#8b1a2e"><link rel="manifest" href="manifest.json"><link rel="icon" href="{p}icon-192.png"><link rel="apple-touch-icon" href="{p}icon-192.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Assistant:wght@200..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}app.css"></head>'''
(w/'index.html').write_text(head('אצל גיא','')+'''<body>
<div id="net" role="status" hidden>אין חיבור. השינויים יישמרו כשהוא יחזור, לא לסגור את הדף</div>
<div id="app"><aside id="side" aria-label="ניווט"></aside><main></main></div><nav id="bar" aria-label="ניווט"></nav>
<div id="dr"><button type="button" class="sc" data-a="close" aria-label="סגירה" tabindex="-1"></button><section role="dialog" aria-modal="true" tabindex="-1"></section></div>
<div id="pal" role="dialog" aria-label="חיפוש"><div><input id="pq" placeholder="שם, מסך או פעולה" aria-label="חיפוש" autocomplete="off"><ul id="pr"></ul></div></div><div id="ts" aria-live="polite"></div><div id="call" role="dialog" aria-modal="true" aria-label="מצב שיחה" hidden></div><div id="pic" role="dialog" aria-modal="true" aria-label="תמונת התקדמות" hidden></div><div id="gate" hidden></div>
<script src="config.js"></script><script src="api.js"></script><script src="app.js"></script></body></html>''')
(w/'m/index.html').write_text(head('דיווח שיעורים, אצל גיא','../')+'''<body class="t"><main id="t"></main>
<script src="../config.js"></script><script src="../api.js"></script><script src="trainer.js"></script></body></html>''')
mf=lambda n,p:'{"name":"%s","short_name":"אצל גיא","lang":"he","dir":"rtl","start_url":"./","display":"standalone","background_color":"#8b1a2e","theme_color":"#8b1a2e","icons":[{"src":"%sicon-192.png","sizes":"192x192","type":"image/png"},{"src":"%sicon-512.png","sizes":"512x512","type":"image/png"}]}'%(n,p,p)
(w/'manifest.json').write_text(mf('אצל גיא, ניהול',''));(w/'m/manifest.json').write_text(mf('אצל גיא, דיווח שיעורים','../'))
files=['','index.html','app.css','config.js','api.js','app.js','m/','m/trainer.js']
v=hashlib.sha256(b''.join((w/f).read_bytes() for f in files if f and not f.endswith('/'))).hexdigest()[:10]
(w/'sw.js').write_text("""const C='azel-%s',F=%s;
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F.map(f=>'./'+f))));self.skipWaiting()});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
/* רק קבצי האפליקציה נשמרים, אף פעם לא נתונים */
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;e.respondWith(fetch(e.request).then(r=>{if(r.ok){const x=r.clone();caches.open(C).then(c=>c.put(e.request,x))}return r}).catch(()=>caches.match(e.request,{ignoreSearch:true}).then(r=>r||Response.error())))});
"""%(v,str(files).replace("'",'"')))
(w/'_headers').write_text("""/*
  Content-Security-Policy: default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self' https://*.supabase.co; manifest-src 'self'; worker-src 'self'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'
  X-Content-Type-Options: nosniff
  Referrer-Policy: no-referrer
  Strict-Transport-Security: max-age=31536000
  Cache-Control: no-cache
""")
print('built',v)
