from playwright.sync_api import sync_playwright
import re
U='http://localhost:8099/'
def login(g,m,p='pass-1234567'):
    g.goto(U,wait_until='domcontentloaded');g.fill('#g_email',m);g.fill('#g_password',p);g.click('#gate [type=submit]');g.wait_for_timeout(900)
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    def page(w,h,**k):
        c=b.new_context(viewport={'width':w,'height':h},**k);g=c.new_page();g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' and 'fonts' not in m.text and 'ERR_INTERNET' not in m.text and 'ERR_FAILED' not in m.text else None);return c,g
    c1,g=page(1360,900);g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(300);g.screenshot(path='/tmp/e_gate.png')
    login(g,'guy@t','wrong');print('wrong ->',g.inner_text('#gm'));login(g,'guy@t');print('guy',g.inner_text('#need h2').replace('\n',' '))
    g.click('aside >> text=עוד');g.click('.mo >> text=מאמנים');g.click('.tr:has-text("מירב")');g.wait_for_timeout(200);g.click('#dr >> text=יצירת סיסמה אישית');g.wait_for_timeout(700);code=g.inner_text('.trl b');print('code',code)
    g.eval_on_selector('.trl','e=>e.scrollIntoView({block:"center"})');g.screenshot(path='/tmp/e_code.png')
    from urllib.parse import unquote;print(unquote(g.get_attribute('.trl a','href')))
    phone=g.input_value('#f-phone');g.keyboard.press('Escape')
    c2,t=page(390,844);t.goto(U+'m/',wait_until='domcontentloaded');t.wait_for_timeout(200);t.screenshot(path='/tmp/e_tl.png')
    t.fill('#ph',phone);t.fill('#co',code);t.click('.bigb');t.wait_for_timeout(700);print('trainer',t.inner_text('.phd').replace('\n',' '));t.screenshot(path='/tmp/e_tlist.png')
    t.click('.pcl:has-text("רחל")');t.click('.fc .f1');t.fill('#pn','התעייפה מהר');t.click('text=עוד פרטים');t.click('.seg button >> nth=1')
    if t.query_selector('#pt'):t.fill('#pt','13')
    t.screenshot(path='/tmp/e_trep.png',full_page=True);t.click('.bigb');t.wait_for_timeout(900);print(t.inner_text('.don h1'));t.screenshot(path='/tmp/e_tdone.png');t.click('text=לשיעור הבא')
    c2.set_offline(True);t.wait_for_timeout(100);t.click('.pcl:has-text("יצחק")');t.click('.fc .f3');assert not t.query_selector('.phb .seg')
    if t.query_selector('#pt'):t.fill('#pt','12')
    t.click('.bigb');t.wait_for_timeout(500);print('offline:',t.inner_text('.don h1'));t.click('text=לשיעור הבא');t.wait_for_timeout(200);t.screenshot(path='/tmp/e_toff.png');print(t.inner_text('.trl >> nth=0').replace('\n',' '))
    c2.set_offline(False);t.evaluate("dispatchEvent(new Event('online'))");t.wait_for_timeout(900);print('online, waiting:',t.evaluate("localStorage['azel.t.q']"),t.inner_text('.pcl:has-text("יצחק")').replace('\n',' '))
    g.click('aside >> text=היום');g.wait_for_timeout(16000);print('guy sees:',g.inner_text('.nd h3 >> nth=0'),'|',g.inner_text('#hap')[:200].replace('\n',' '));g.screenshot(path='/tmp/e_today.png')
    # guy edits, dana sees; conflict
    c3,d=page(390,844);login(d,'dana@t');print('dana',d.inner_text('#need h2').replace('\n',' '));d.screenshot(path='/tmp/e_dana.png')
    g.click('.nd >> nth=0');g.click('text=דיברתי');g.wait_for_timeout(600)
    d.click('.nd >> nth=0');d.click('text=דיברתי');d.wait_for_timeout(1200);print('both done, dana toast:',d.inner_text('#ts').replace('\n',' '))
    g.reload(wait_until='domcontentloaded');g.wait_for_timeout(1200);print('after reload',g.inner_text('#need h2').replace('\n',' '))
    # undo of create persists
    g.keyboard.press('Control+k');g.fill('#pq','פנייה חדשה');g.keyboard.press('Enter');g.fill('#f-name','בדיקה');g.click('#dr [type=submit]');g.wait_for_timeout(400);g.click('#ts button');g.wait_for_timeout(500);g.reload(wait_until='domcontentloaded');g.wait_for_timeout(900);g.evaluate("location.hash='leads'");g.wait_for_timeout(300);print('undo persisted','בדיקה' not in g.inner_text('main'))
    # sales
    c4,s=page(1360,900);login(s,'sale@t');print('sales nav',s.inner_text('aside').replace('\n',' '));s.screenshot(path='/tmp/e_sales.png');s.evaluate("location.hash='money'");s.wait_for_timeout(200);print('money hidden',not s.query_selector('.big1'))
    h0=s.inner_text('.nd h3 >> nth=0');s.click('.nd:has-text("נועה")');s.click('.job >> text=לא ענה');s.wait_for_timeout(700);print('sales works',not s.query_selector('.job') and s.inner_text('.nd h3 >> nth=0')!=h0,s.inner_text('#ts').replace('\n',' '))
    s.click('aside >> text=פניות');s.click('.ld:has-text("טלי")');s.click('#dr >> text=ממשיך לכרטיסייה');s.wait_for_timeout(16000);
    g.reload(wait_until='domcontentloaded');g.wait_for_timeout(900);g.evaluate("location.hash='today'");g.wait_for_timeout(300);g.query_selector('text=/לראות עוד/') and g.click('text=/לראות עוד/');print('handoff','לפתוח כרטיסייה ל' in g.inner_text('main'))
    # stranger, settings, logout
    c5,x=page(390,844);login(x,'stranger@t');print('stranger:',x.inner_text('#gm'))
    g.evaluate("location.hash='settings'");g.wait_for_timeout(200)
    with g.expect_download() as dl:g.click('text=הורדת גיבוי')
    print('backup',dl.value.suggested_filename);g.click('text=יציאה');g.wait_for_timeout(200);print('logged out',g.is_visible('#gate'),g.evaluate("localStorage['azel.auth']"))
    g.click('text=להדגמה');print('demo ok',g.is_visible('.banner'))
    for w in (360,1360):
        c,q=page(w,844);login(q,'guy@t')
        for v in ['today','clients','leads','team','growth','content','money','trainer','more','stats','settings']:
            q.evaluate(f"location.hash='{v}'");q.wait_for_timeout(350);sw=q.evaluate("document.documentElement.scrollWidth")
            if sw>w:print('WIDE',w,v,sw)
    print('ERR',er)
