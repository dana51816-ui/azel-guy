"""שלב א: ההדגמה של try.html, גיא ומאמן, בטלפון ובמחשב"""
import pathlib,sys
from playwright.sync_api import sync_playwright
U='file://'+str(pathlib.Path(__file__).resolve().parent.parent/'try.html')
SIZES=((390,844),(360,640),(1360,900))
if len(sys.argv)>1:SIZES=[s for s in SIZES if str(s[0]) in sys.argv[1:]]  # אפשר להריץ כל רוחב לבד, במקביל
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in SIZES:
        g=b.new_page(viewport={'width':w,'height':h});g.set_default_timeout(5000);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(400)
        S=lambda n:g.screenshot(path=f'/tmp/w_{n}_{w}.png')
        go=lambda v:(g.evaluate(f"location.hash='{'biz' if v!='biz' else 'leads'}'"),g.wait_for_timeout(50),g.evaluate(f"location.hash='{v}'"),g.wait_for_timeout(120))
        card=lambda n:(go('clients'),g.click(f'#mg .cov[aria-label*="{n}"]'),g.wait_for_timeout(60))
        num=lambda:g.inner_text('.cp .big .kc b')
        S('home')
        # הפתיחה: מצוין+בסדר+קשה = מספר השיעורים. כל לקוח מופיע פעם אחת
        n=[int(x.inner_text().split()[0]) for x in g.query_selector_all('.hero p span')];assert sum(n)==int(g.inner_text('.hero h1 b')),n
        assert len(g.query_selector_all('.kw'))==12 and len(g.query_selector_all('#need .kw'))==3
        g.click('#need .tx');assert len(g.query_selector_all('.kw'))==12 and 3<len(g.query_selector_all('#need .kw'))<=7
        go('clients');g.fill('#cq','רחל');assert len(g.query_selector_all('.kw'))==1
        # הדבר האחד: הודעה מוכנה, ו"דיברנו" מוריד מהרשימה
        go('clients');g.click('#need .kw:has-text("יעקב") .bt');assert 'יעקב' in g.input_value('#mt');S('now');g.click('#dr >> text=דיברנו');g.wait_for_timeout(80);assert 'קשה' not in g.inner_text('#need .kw >> nth=0') and not g.is_visible('#dr')
        # נגיעה אחת מנקבת. ביטול אחד מחזיר גם את המועד הבא
        card('רחל');assert num()=='9'
        if h<700:
            y=g.evaluate("document.querySelector('.fc').getBoundingClientRect().bottom");print('buttons bottom',y,'bar',g.evaluate("document.querySelector('#bar').getBoundingClientRect().top"));assert y<=g.evaluate("document.querySelector('#bar').getBoundingClientRect().top")
        g.click('.cp .fc .f3');g.wait_for_timeout(80);assert num()=='10' and 'שיעור 10 נוקב' in g.inner_text('.pp') and g.query_selector('.hm i.nw')
        g.click('.pp .seg button >> nth=2');assert g.query_selector('.pp .seg [aria-pressed=true]');S('done');g.click('text=טעות? לבטל');g.wait_for_timeout(80);assert num()=='9' and g.query_selector('.cp .fc')
        # קשה: עוד שורה אחת, לא חובה, והלקוח עולה לראש הרשימה
        g.click('.cp .fc .f1');assert num()=='9';g.fill('#pn','התעייפה');g.click('.pp >> text="לנקב"');g.wait_for_timeout(80);assert num()=='10' and '"התעייפה"' in g.inner_text('.cp');g.click('text=סיימתי');assert 'רחל' in g.inner_text('#need .kw >> nth=0')
        # באותו יום לא מנקבים פעמיים בטעות
        card('רחל');assert not g.query_selector('.fc') and 'כבר נוקב' in g.inner_text('.pp');g.click('text=היה עוד שיעור');assert g.query_selector('.fc')
        g.click('.pp .tx');g.fill('#pd',g.evaluate("(()=>{const d=new Date();d.setDate(d.getDate()+3);return d.toISOString().slice(0,10)})()"));assert g.evaluate("document.querySelector('#pd').validity.rangeOverflow")
        # שאלון חסר חוסם, ואחרי אישור נפתח
        card('משה');assert not g.query_selector('.fc');g.click('.pp .bt');g.wait_for_timeout(60);assert g.query_selector('.fc')
        # חידוש: הספירה נמשכת, 12 לפני ו-5 בכרטיסייה
        card('מרים');assert not g.query_selector('.fc');g.click('.pp .bt');g.wait_for_timeout(80);g.click('#dr [type=submit]');g.wait_for_timeout(100);assert num()=='0' and 'כרטיסיות קודמות' in g.inner_text('.cp') and g.inner_text('.cnts div >> nth=1').split()[0]=='5'
        # תמונה למשפחה
        card('יצחק');g.click('.cp >> text=תמונה למשפחה');g.wait_for_selector('#pic img');
        if w==390:
            import base64;open('/tmp/w_card.png','wb').write(base64.b64decode(g.get_attribute('#pic img','src').split(',')[1]))
        g.click('#pic >> text=סגירה')
        # שיחת מכירה
        go('leads');S('leads');g.click('.ld:has-text("נועה") .cov');g.click('#dr >> text=ללוות אותי');g.wait_for_timeout(100);n=0
        while g.query_selector('.cbot >> text=הבא'):
            c=g.query_selector_all('.cch button')
            if c:c[-1 if n==2 else 1].click()
            if n==1:S('call')
            assert not g.evaluate("[...document.querySelectorAll('.cin *')].some(x=>{const r=x.getBoundingClientRect();return r.width&&(r.right>innerWidth+1||r.left<-1)})"),('CALL WIDE',n)
            g.click('.cbot >> text=הבא');n+=1;g.wait_for_timeout(60)
        g.click('.cend >> text=נקבע ניסיון');g.click('#dr [type=submit]');g.wait_for_timeout(80);assert 'נועה' in g.inner_text('section:has(h2:text("ניסיון נקבע"))')
        # שיחת חידוש
        go('clients');(g.query_selector('#need .tx') and g.click('#need .tx'));g.click('#need .kw:has-text("יצחק") .nd .bt');g.click('#dr >> text=ללוות אותי');g.wait_for_timeout(100)
        while g.query_selector('.cbot >> text=הבא'):
            c=g.query_selector_all('.cch button')
            if c:c[1].click()
            if g.query_selector('#cgo'):g.fill('#cgo','ללכת לבד לגינה')
            g.click('.cbot >> text=הבא');g.wait_for_timeout(60)
        g.click('.cend >> text=חידשו, שולם');g.wait_for_timeout(100);assert num()=='0' and 'ללכת לבד לגינה' in g.inner_text('.cp')
        assert 'כיסא' not in g.inner_text('.cp')
        # מאמן: אותה כרטיסייה, נגיעה אחת, וביטול לפני שזה נשלח
        g.click('#sw >> text=מאמן');g.fill('#tw #ph','0520000001');g.fill('#co','482615');g.click('#tw [type=submit]');g.wait_for_timeout(200);T=g.inner_text('#tw')
        assert '₪ 3,000' not in T and 'הבת' not in T
        q=lambda:g.evaluate("JSON.parse(localStorage['azel.t.q']||'[]').length");tc=lambda:g.click('#tw .cov:has-text("יצחק")');tn=lambda:g.inner_text('#tw .big .kc b')
        # גיא חידש ליצחק, והמאמן כבר רואה את הכרטיסייה החדשה: ריקה
        tc();assert tn()=='0';g.click('#tw .fc .f2');g.wait_for_timeout(80);assert tn()=='1' and q()==1;S('tdone');g.click('#tw >> text=טעות? לבטל');g.wait_for_timeout(60);assert tn()=='0' and q()==0
        g.click('#tw .bk');tc();g.wait_for_timeout(60);n0=int(tn());g.click('#tw .fc .f3');g.wait_for_timeout(60);g.click('#tw .seg button >> nth=1');g.select_option('#tw #pw',index=1);assert g.query_selector('#tw a.bt');g.click('#tw >> text=סיימתי');g.wait_for_timeout(200);assert q()==0
        r=g.evaluate("(async()=>{const h=await AZEL_API.rpc('trainer_home',{token:JSON.parse(localStorage['azel.t.tok'])});return h.clients.find(c=>c.name.startsWith('יצחק'))})()");assert len(r['log'])==n0+1 and r['log'][-1]['hw'] and r['next'],r
        tc();assert 'כבר נוקב' in g.inner_text('#tw .pp');S('tcard');g.click('#sw >> text=גיא')
        for v in ['clients','leads','biz','team','growth','content','money','settings']:
            go(v);s=g.evaluate('document.documentElement.scrollWidth');assert s<=w,('WIDE',v,s)
            sm=g.evaluate("[...document.querySelectorAll('#mg button,#mg a,#mg input:not([type=checkbox]),#mg select')].map(x=>[x.getBoundingClientRect(),x]).filter(([r])=>r.width&&r.height&&r.height<43.5).map(([r,x])=>x.innerText||x.id)");assert not sm,(v,sm)
        print(w,'OK',er);assert not er
