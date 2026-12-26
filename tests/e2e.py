from playwright.sync_api import sync_playwright
import re
U='http://localhost:8099/'
def login(g,m,p='pass-1234567'):
    g.goto(U,wait_until='domcontentloaded');g.fill('#g_email',m);g.fill('#g_password',p);g.click('#gate [type=submit]');g.wait_for_timeout(900);g.wait_for_timeout(200)
go=lambda g,v:(g.evaluate(f"location.hash='{'leads' if v!='leads' else 'settings'}'"),g.wait_for_timeout(60),g.evaluate(f"location.hash='{v}'"),g.wait_for_timeout(200))
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    def page(w,h,**k):
        c=b.new_context(viewport={'width':w,'height':h},**k);g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' and 'fonts' not in m.text and 'ERR_INTERNET' not in m.text and 'ERR_FAILED' not in m.text else None);return c,g
    c1,g=page(1360,900);g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(300);g.screenshot(path='/tmp/e_gate.png')
    login(g,'guy@t','wrong');print('wrong ->',g.inner_text('#gm'));login(g,'guy@t');print('guy',g.inner_text('.tis').replace('\n',' '))
    g.click('aside >> text=מאמנים');g.click('.tr:has-text("מירב") >> text=פרטים');g.wait_for_timeout(200);g.click('#dr >> text=יצירת סיסמה אישית');g.wait_for_timeout(700);code=g.inner_text('#dr .trl b');print('code',code)
    g.eval_on_selector('#dr .trl','e=>e.scrollIntoView({block:"center"})');g.screenshot(path='/tmp/e_code.png')
    from urllib.parse import unquote;print(unquote(g.get_attribute('#dr .trl a','href')))
    phone=g.input_value('#f-phone');g.keyboard.press('Escape')
    c2,t=page(390,844);t.goto(U+'m/',wait_until='domcontentloaded');t.wait_for_timeout(200);t.screenshot(path='/tmp/e_tl.png')
    t.fill('#ph',phone);t.fill('#co',code);t.click('[type=submit]');t.wait_for_timeout(700);print('trainer',t.inner_text('.ph').replace('\n',' '));t.screenshot(path='/tmp/e_tlist.png')
    q=lambda:t.evaluate("JSON.parse(localStorage['azel.t.q']||'[]').length");cv=lambda n:t.click(f'.cov[aria-label*="{n}"]')
    # קשה, עם הערה ומועד הבא: הכול נשלח בדיווח אחד, אחרי "סיימתי"
    cv('רחל');t.click('.fc .f1');t.fill('#pn','התעייפה מהר');t.click('.pp >> text="לנקב"');t.wait_for_timeout(200);assert q()==1;t.click('.seg button >> nth=1');t.screenshot(path='/tmp/e_tdone.png');t.click('text=סיימתי');t.wait_for_timeout(900);assert q()==0
    # ביטול לפני שנשלח: השרת לא יודע על זה
    cv('יצחק');n0=t.inner_text('.big .kl');t.click('.fc .f3');t.wait_for_timeout(100);t.click('text=טעות? לבטל');t.wait_for_timeout(300);assert t.inner_text('.big .kl')==n0=='שיעור אחרון' and q()==0
    # בלי קליטה: נשמר ונשלח לבד
    c2.set_offline(True);t.click('.fc .f3');t.wait_for_timeout(200);t.click('text=סיימתי');t.wait_for_timeout(500);print('offline:',t.inner_text('.trl >> nth=0').replace('\n',' '));assert q()==1
    c2.set_offline(False);t.evaluate("dispatchEvent(new Event('online'))");t.wait_for_timeout(1000);w=t.inner_text('.k:has-text("יצחק")').replace('\n',' ');print('online:',w);assert q()==0 and 'נוקב היום' in w and 'נגמרה' in w
    go(g,'clients');g.wait_for_timeout(16000);print('guy sees:',g.inner_text('.cards').replace('\n',' ')[:160]);assert 'היה לה קשה' in g.inner_text('.cards .k:has-text("רחל")') and 'נגמרה' in g.inner_text('.cards .k:has-text("יצחק")');g.screenshot(path='/tmp/e_today.png')
    g.click('.k:has-text("רחל") .cov');assert '"התעייפה מהר"' in g.inner_text('.cp');g.click('.bk')
    # guy edits, dana sees; conflict
    c3,d=page(390,844);login(d,'dana@t');print('dana',d.inner_text('.tis').replace('\n',' '));d.screenshot(path='/tmp/e_dana.png')
    who='יעקב';go(g,'clients');go(d,'clients');sel=f'.cards .k:has-text("{who}") .nt'
    g.click(sel);g.click('#dr >> text=דיברנו');g.wait_for_timeout(600);d.click(sel);d.click('#dr >> text=דיברנו');d.wait_for_timeout(1200);print('both done, dana toast:',d.inner_text('#ts').replace('\n',' '))
    g.reload(wait_until='domcontentloaded');g.wait_for_timeout(1200);assert 'היה לו קשה' not in g.inner_text(f'.k:has-text("{who}")');print('after reload ok')
    # undo of create persists
    g.keyboard.press('Control+k');g.fill('#pq','פנייה חדשה');g.keyboard.press('Enter');g.fill('#f-name','בדיקה');g.click('#dr [type=submit]');g.wait_for_timeout(400);g.click('#ts button');g.wait_for_timeout(500);g.reload(wait_until='domcontentloaded');g.wait_for_timeout(900);g.evaluate("location.hash='leads'");g.wait_for_timeout(300);print('undo persisted','בדיקה' not in g.inner_text('main'))
    # sales
    c4,s=page(1360,900);login(s,'sale@t');print('sales nav',s.inner_text('aside').replace('\n',' '));s.screenshot(path='/tmp/e_sales.png');assert 'מתאמנים' not in s.inner_text('aside');s.evaluate("location.hash='money'");s.wait_for_timeout(200);print('money hidden',not s.query_selector('.big1'))
    h0=s.query_selector_all('#need .ld');s.click('.ld:has-text("נועה") .bt');s.click('#dr >> text=לא ענה');s.wait_for_timeout(700);print('sales works','נועה' not in s.inner_text('#need'),s.inner_text('#ts').replace('\n',' '));assert 'נועה' not in s.inner_text('#need')
    s.click('aside >> text=פניות');s.click('.ld:has-text("טלי") .cov');s.click('#dr >> text=ממשיך לכרטיסייה');s.wait_for_timeout(16000);
    g.reload(wait_until='domcontentloaded');g.wait_for_timeout(900);go(g,'leads');(g.query_selector('#need .tx') and g.click('#need .tx'));w=g.inner_text('.ld:has-text("טלי")').replace('\n',' ');print('handoff',w);assert 'לפתוח' in w
    # stranger, settings, logout
    c5,x=page(390,844);login(x,'stranger@t');print('stranger:',x.inner_text('#gm'))
    g.evaluate("location.hash='settings'");g.wait_for_timeout(200)
    with g.expect_download() as dl:g.click('text=הורדת גיבוי')
    print('backup',dl.value.suggested_filename);g.click('text=יציאה');g.wait_for_timeout(200);print('logged out',g.is_visible('#gate'),g.evaluate("localStorage['azel.auth']"))
    g.click('text=להדגמה');print('demo ok',g.is_visible('.banner'))
    for w in (360,1360):
        c,q=page(w,844);login(q,'guy@t')
        for v in ['today','clients','leads','more','team','growth','content','money','settings']:
            q.evaluate(f"location.hash='{v}'");q.wait_for_timeout(350);sw=q.evaluate("document.documentElement.scrollWidth")
            if sw>w:print('WIDE',w,v,sw)
    print('ERR',er)
