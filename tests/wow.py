import pathlib
from playwright.sync_api import sync_playwright
U='file://'+str(pathlib.Path(__file__).resolve().parent.parent/'try.html')
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in ((390,844),(1360,900)):
        g=b.new_page(viewport={'width':w,'height':h});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(600)
        S=lambda n:g.screenshot(path=f'/tmp/w_{n}_{w}.png')
        S('cards');go=lambda v:(g.evaluate("location.hash='more'"),g.wait_for_timeout(60),g.evaluate(f"location.hash='{v}'"),g.wait_for_timeout(200));go('today');S('today')
        # מה קרה: סכום הצבעים הוא מספר השיעורים, ולחיצה על צבע מסננת
        n=[int(x.inner_text()) for x in g.query_selector_all('.hap b')];assert str(sum(n)) in g.inner_text('.tod h1'),n
        g.click('.hap .f1');assert len(g.query_selector_all('#hap .hr'))==min(5,n[2]) and all('קשה' in x.inner_text() for x in g.query_selector_all('#hap .hr'));g.click('.hap .f1')
        go('clients');g.wait_for_timeout(300);S('wall');a=len(g.query_selector_all('.wl'));g.click('text=קשה להם');assert 0<len(g.query_selector_all('.wl'))<a;g.click('[data-a="cf:all"]')
        # lead call
        go('leads');g.click('.ld:has-text("נועה")');g.click('#dr >> text=להתחיל שיחה');g.wait_for_timeout(500);n=0
        while True:
            say=g.inner_text('.csay');print(' ',g.inner_text('.ckick'),'|',say)
            c=g.query_selector_all('.cch button')
            if c:c[-1 if n==2 else 1].click();g.wait_for_timeout(60)
            if n in(1,4):g.wait_for_timeout(450);S(f'call{n}')
            sw=g.evaluate("[...document.querySelectorAll('#call *')].some(x=>x.getBoundingClientRect().right>innerWidth+1||x.getBoundingClientRect().left<-1)")
            if sw:print('CALL WIDE',n)
            if not g.query_selector('.cbot >> text=הבא'):break
            g.click('.cbot >> text=הבא');g.wait_for_timeout(450);n+=1
        S('callend');g.click('.cend >> text=נקבע ניסיון');g.wait_for_timeout(200);g.click('#dr [type=submit]');g.wait_for_timeout(200);print('trial booked','נועה' in g.inner_text('.pc >> nth=3'))
        # renewal call
        go('today')
        g.click('text=/לראות עוד/');g.click('.nd:has-text("רחל")')
        g.wait_for_timeout(200);print(g.inner_text('.job h2'));S('ren');g.click('.job >> text=להתחיל שיחה');g.wait_for_timeout(500);S('rcall0');n=0
        while g.query_selector('.cbot >> text=הבא'):
            print(' ',g.inner_text('.ckick'),'|',g.inner_text('.csay'))
            c=g.query_selector_all('.cch button')
            if c:c[1].click()
            if g.query_selector('#cgo'):g.fill('#cgo','ללכת לבד לגינה')
            g.click('.cbot >> text=הבא');g.wait_for_timeout(400)
        g.click('.cend >> text=חידשו, שולם');g.wait_for_timeout(300);print('renewed',g.inner_text('.cp .hs i.nx'),g.inner_text('.cp .ft').replace('\n',' '));assert g.inner_text('.cp .hs i.nx')=='1' and 'כרטיסיות קודמות' in g.inner_text('.cp')
        # הספירה נמשכת אחרי חידוש: 9 בכרטיסייה הקודמת ועוד 24 לפניה
        go('clients');g.click('.wl:has-text("רחל")');g.wait_for_timeout(100);t=[x for x in g.inner_text('.cnts').split() if x.isdigit()];print('total after renewal',t);assert t[-1]=='33' and g.inner_text('.cp .cn strong')=='0'
        # image
        go('clients');g.click('.wl:has-text("יצחק")');g.wait_for_timeout(200);S('card');g.click('.cp summary');g.click('.cp >> text=תמונת התקדמות');g.wait_for_timeout(900);S('pic')
        if w==390:
            import base64;d=g.get_attribute('#pic img','src');open('/tmp/w_card.png','wb').write(base64.b64decode(d.split(',')[1]))
        g.click('#pic >> text=סגירה')
        # ניקוב מתוך הכרטיסייה, ביטול, וניקוב שוב
        g.click('.cp .fc .f3');assert g.query_selector('.cp .hs i.x.f3.new') and len(g.query_selector_all('.cp .cpa .hs i.x'))==12
        g.click('.cp .bigb');g.wait_for_timeout(200);assert 'שיעור 12 נרשם' in g.inner_text('.cp') and g.inner_text('.cp .cn strong')=='12'
        g.click('.dnm >> text=לבטל');g.wait_for_timeout(100);assert g.inner_text('.cp .cn strong')=='11' and g.query_selector('.cp .fc')
        assert 'כיסא' not in g.inner_text('.cp') and not g.query_selector('#pt')
        # punch frames
        g.click('#sw >> text=מאמן');g.fill('#tw #ph','0520000001');g.fill('#co','482615');g.click('#tw .bigb');g.wait_for_timeout(300);g.click('#tw .pcl:has-text("יצחק")');g.click('#tw .fc .f3');g.click('#tw .tgl');g.click('#tw .seg button >> nth=1')
        assert not g.query_selector('#tw #pt')
        g.click('#tw .bigb');g.wait_for_timeout(500);S('p1');g.wait_for_timeout(1200);S('p2')
        g.click('#sw >> text=גיא')
        for v in ['today','clients','leads','team','growth','content','money','more','stats','settings']:
            go(v);g.wait_for_timeout(150);s=g.evaluate('document.documentElement.scrollWidth')
            if s>w:print('WIDE',v,s)
        print('ERR',er);assert not er
