import pathlib
from playwright.sync_api import sync_playwright
U='file://'+str(pathlib.Path(__file__).resolve().parent.parent/'try.html')
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in ((390,844),(1360,900)):
        g=b.new_page(viewport={'width':w,'height':h});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(600)
        S=lambda n:g.screenshot(path=f'/tmp/w_{n}_{w}.png')
        S('today');go=lambda v:(g.evaluate(f"location.hash='{v}'"),g.wait_for_timeout(200))
        go('clients');g.click('[data-a="cv:wall"]');g.wait_for_timeout(700);S('wall')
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
        g.click('.ln:has-text("רחל")') if g.query_selector('.ln:has-text("רחל")') else None
        g.wait_for_timeout(200);print(g.inner_text('.job h2'));S('ren');g.click('.job >> text=להתחיל שיחה');g.wait_for_timeout(500);S('rcall0');n=0
        while g.query_selector('.cbot >> text=הבא'):
            print(' ',g.inner_text('.ckick'),'|',g.inner_text('.csay'))
            c=g.query_selector_all('.cch button')
            if c:c[1].click()
            if g.query_selector('#cgo'):g.fill('#cgo','ללכת לבד לגינה')
            g.click('.cbot >> text=הבא');g.wait_for_timeout(400)
        g.click('.cend >> text=חידשו, שולם');g.wait_for_timeout(300);print('renewed',g.inner_text('.dh .ft').replace('\n',' '),'ללכת לבד' in g.inner_text('.db'));g.keyboard.press('Escape')
        # הספירה נמשכת אחרי חידוש: 9 בכרטיסייה הקודמת ועוד 24 לפניה
        go('clients');g.click('.wl:has-text("רחל")');g.wait_for_timeout(100);t=[x for x in g.inner_text('.cnts').split() if x.isdigit()];print('total after renewal',t);assert t[0]=='0' and t[-1]=='33';g.keyboard.press('Escape')
        # image
        go('clients');g.click('.wl:has-text("יצחק")');g.wait_for_timeout(200);g.click('#dr >> text=תמונת התקדמות');g.wait_for_timeout(900);S('pic')
        if w==390:
            import base64;d=g.get_attribute('#pic img','src');open('/tmp/w_card.png','wb').write(base64.b64decode(d.split(',')[1]))
        g.click('#pic >> text=סגירה');g.keyboard.press('Escape')
        # punch frames
        g.click('#sw >> text=מאמן');g.fill('#tw #ph','0520000001');g.fill('#co','482615');g.click('#tw .bigb');g.wait_for_timeout(300);g.click('#tw .pcl:has-text("יצחק")');g.click('#tw .f3');g.click('#tw >> text=עוד פרטים');g.click('#tw .seg button >> nth=1')
        if g.query_selector('#tw #pt'):g.fill('#tw #pt','12')
        g.click('#tw .bigb');g.wait_for_timeout(500);S('p1');g.wait_for_timeout(1200);S('p2')
        g.click('#sw >> text=גיא')
        for v in ['today','clients','leads','team','growth','content','money','trainer','more','settings']:
            go(v);g.wait_for_timeout(150);s=g.evaluate('document.documentElement.scrollWidth')
            if s>w:print('WIDE',v,s)
        print('ERR',er);assert not er
