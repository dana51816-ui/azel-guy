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
        go=lambda v:(g.evaluate(f"location.hash='{'more' if v!='more' else 'leads'}'"),g.wait_for_timeout(50),g.evaluate(f"location.hash='{v}'"),g.wait_for_timeout(120))
        card=lambda n:(go('clients'),g.click(f'#mg .cards .cov[aria-label*="{n}"]'),g.wait_for_timeout(60))
        # כמה נשאר: המשפט, הכדורים והתיאור לקורא מסך חייבים להסכים
        def left(r='#mg .cp .big'):
            x=g.inner_text(r+' .kl');n=0 if x=='נגמרה' else 1 if x=='שיעור אחרון' else int(x.split()[-1]);assert len(g.query_selector_all(r+' i.g:not(.nw),'+r+' i.r:not(.nw)'))==n and f'נשארו {n} מתוך' in g.get_attribute(r+' .ws','aria-label'),x;return n
        S('home')
        # היום: המספרים למעלה זהים למה שנפתח בלחיצה, עד 7 משימות, ומה קורה בפועל
        assert g.inner_text('#mg .ph h1')=='היום' and len(g.query_selector_all('#need .ld'))==7
        for i,k in enumerate(('נגמרת',None,'לא דווח','לא שולם')):
            go('today');n=int(g.inner_text(f'.ti >> nth={i} >> b'));g.click(f'.ti >> nth={i}')
            if k:assert k in g.inner_text('.chs [aria-pressed=true]') and len(g.query_selector_all('.cards .k'))==n>0,(k,n)
            else:assert g.inner_text('#mg .ph h1')=='פניות' and n==int(g.inner_text('.tabs [aria-pressed=true] em'))>0
        go('today');assert 'אמא של טלי' in g.inner_text('#need') and len(g.query_selector_all('#need .bt.p'))==1 and len(g.query_selector_all('.wk button'))==7
        d=g.inner_text('#day');assert g.inner_text('#day .dl:has-text("ברוך") .ds')=='היה מצוין' and g.inner_text('#day .dl:has-text("אסתר") .ds')=='עוד לא דווח',d
        assert g.query_selector('.wk button:nth-child(3) u.no') and 'לא דווח' in g.get_attribute('.wk button >> nth=2','aria-label');g.click('.wk button >> nth=2');assert g.inner_text('#day .dl:has-text("אברהם") .ds')=='לא דווח';S('week')
        g.click('#day .dl:has-text("אברהם")');assert left()==8 and len(g.query_selector_all('.md i'))==4 and 'היום' in g.inner_text('.bk');g.click('.bk');assert g.inner_text('#mg .ph h1')=='היום'
        # הוספה: ממקום אחד, וגם ניקוב. מי שנקבע להיום ראשון
        g.click('.ph >> text=הוספה');assert len(g.query_selector_all('#dr .br'))==4;g.click('#dr >> text=שיעור שהיה');assert 'נקבע להיום' in g.inner_text('.pk button >> nth=0') and 'מרים' not in g.inner_text('.pk');g.click('.pk >> text=ברוך');assert 'ברוך' in g.inner_text('.cp h1');g.click('.bk')
        # שאלה אישית אחרי 3 שיעורים: פעם אחת, רק למי שחדש ושלא קשה לו
        g.click('#need .tx');x=[i for i in g.eval_on_selector_all('#need .tk','a=>a.map(x=>x.innerText)') if 'אחרי 3 שיעורים' in i];assert any('אברהם' in i for i in x) and not any(k in i for i in x for k in('יעקב','רחל','משה','אסתר')),x
        g.click('#need .ld:has-text("אברהם כבר אחרי") .bt');assert 'איך אתה מרגיש' in g.input_value('#mt');g.click('#dr >> text=דיברנו');g.wait_for_timeout(80);assert 'אברהם כבר אחרי' not in g.inner_text('#need') and 'טופל' in g.inner_text('#need')
        # כל תחום נמצא בתפריט, ומסומן כשנמצאים בו
        nav='#side .nv:not(.sch)' if w>820 else '#bar button';assert [x.inner_text().split('\n')[0].strip() for x in g.query_selector_all(nav)]==(['היום','מתאמנים','פניות','מאמנים','כסף','קמפיין','טיפים','הגדרות'] if w>820 else ['היום','מתאמנים','פניות','מאמנים','עוד'])
        for v,ti in (('today','היום'),('clients','מתאמנים'),('leads','פניות'),('team','מאמנים'),('money','כסף'),('growth','קמפיין'),('content','טיפים'),('settings','הגדרות')):
            go(v);assert g.inner_text('#mg .ph h1')==ti and g.inner_text(nav+'[aria-current=page]').split('\n')[0].strip()==(ti if w>820 or v in('today','clients','leads','team') else 'עוד')
        # מתאמנים: כל אחד פעם אחת, שיעור אחרון ראשון, נגמרה, ואז מהמעט להרבה
        go('clients');names=[x.inner_text() for x in g.query_selector_all('.cards .kn')];assert len(names)==12==len(set(names)) and names[0].startswith('יצחק') and names[1].startswith('מרים'),names
        assert g.inner_text('.cards .k >> nth=0 >> .kl')=='שיעור אחרון' and len(g.query_selector_all('.cards .k.hot'))==1
        L=[int(x.inner_text().split()[-1]) for x in g.query_selector_all('.cards .kl')[2:]];assert L==sorted(L) and L,L
        g.fill('#cq','רחל');assert len(g.query_selector_all('.cards .k'))==1;g.fill('#cq','');g.select_option('#ftr','t1');assert len(g.query_selector_all('.cards .k'))==3
        # איך מרגישים: כל אחד פעם אחת, מי שקשה לו ראשון
        go('clients');g.click('.tabs >> text=איך מרגישים');assert len(g.query_selector_all('.fe'))==12 and 'יעקב' in g.inner_text('.fe >> nth=0') and g.inner_text('main .box h2 >> nth=0')=='לשים לב אליהם';S('feel');g.click('.fe .bt >> nth=0');assert 'יעקב' in g.input_value('#mt');g.keyboard.press('Escape')
        go('team');g.click('.tr:has-text("יוסי") >> text=המתאמנים שלו');assert len(g.query_selector_all('.cards .k'))==2 and g.input_value('#ftr')=='t2'
        go('team');g.click('.tabs >> text=שכר');assert 'לתשלום' in g.inner_text('main');g.click('.tabs >> text=הסטודיו');assert 'רמת השרון' in g.inner_text('main')
        # צבע: נבחר, ונשמר
        go('more');g.click('.hus >> text=אלמוג');assert g.evaluate("document.documentElement.dataset.hue+localStorage['azel.hue']")=='coral"coral"';S('coral');g.click('.hus >> text=ים')
        go('today');g.keyboard.press('Control+k');g.fill('#pq','רחל');g.wait_for_timeout(60);assert 'רחל' in g.inner_text('#pr');g.keyboard.press('Escape')
        # מי שמחכה: הודעה מוכנה, ו"דיברנו" מוריד את ההערה
        go('clients');g.click('.cards .k:has-text("יעקב") .nt');assert 'יעקב' in g.input_value('#mt');S('now');g.click('#dr >> text=דיברנו');g.wait_for_timeout(80);assert 'היה לו קשה' not in g.inner_text('.cards') and not g.is_visible('#dr')
        # נגיעה אחת מנקבת. ביטול אחד מחזיר גם את המועד הבא
        card('רחל');assert left()==3
        if h<700:
            y=g.evaluate("document.querySelector('.fc').getBoundingClientRect().bottom");print('buttons bottom',y,'bar',g.evaluate("document.querySelector('#bar').getBoundingClientRect().top"));assert y<=g.evaluate("document.querySelector('#bar').getBoundingClientRect().top")
        g.click('.cp .fc .f3');g.wait_for_timeout(80);assert left()==2 and 'נוקב. נשארו 2' in g.inner_text('.pp') and g.query_selector('.ws i.nw')
        g.click('.pp .seg button >> nth=2');assert g.query_selector('.pp .seg [aria-pressed=true]');S('done');g.click('text=טעות? לבטל');g.wait_for_timeout(80);assert left()==3 and g.query_selector('.cp .fc')
        # קשה: עוד שורה אחת, לא חובה, והלקוח עובר ל"מחכים לך"
        g.click('.cp .fc .f1');assert left()==3;g.fill('#pn','התעייפה');g.click('.pp >> text="לנקב"');g.wait_for_timeout(80);assert left()==2 and '"התעייפה"' in g.inner_text('.cp');g.click('text=סיימתי');assert 'היה לה קשה' in g.inner_text('.cards .k:has-text("רחל")')
        # באותו יום לא מנקבים פעמיים בטעות
        card('רחל');assert not g.query_selector('.fc') and 'כבר נוקב' in g.inner_text('.pp');g.click('text=היה עוד שיעור');assert g.query_selector('.fc')
        g.click('.pp .tx');g.fill('#pd',g.evaluate("(()=>{const d=new Date();d.setDate(d.getDate()+3);return d.toISOString().slice(0,10)})()"));assert g.evaluate("document.querySelector('#pd').validity.rangeOverflow")
        # שאלון חסר חוסם, ואחרי אישור נפתח
        card('משה');assert not g.query_selector('.fc');g.click('.pp .bt');g.wait_for_timeout(60);assert g.query_selector('.fc')
        # חידוש: הספירה נמשכת, 12 לפני ו-5 בכרטיסייה
        card('מרים');assert not g.query_selector('.fc');g.click('.pp .bt');g.wait_for_timeout(80);g.click('#dr [type=submit]');g.wait_for_timeout(100);assert left()==5 and 'כרטיסיות קודמות' in g.inner_text('.cp') and '5 בסך הכול' in g.inner_text('.cp')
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
        g.click('.cend >> text=נקבע ניסיון');g.click('#dr [type=submit]');g.wait_for_timeout(80);g.click('.tabs >> text=ניסיון');assert 'נועה' in g.inner_text('#trial')
        # שיחת חידוש
        go('clients');g.click('.cards .k:has-text("יצחק") .kf .bt');g.click('#dr >> text=ללוות אותי');g.wait_for_timeout(100)
        while g.query_selector('.cbot >> text=הבא'):
            c=g.query_selector_all('.cch button')
            if c:c[1].click()
            if g.query_selector('#cgo'):g.fill('#cgo','ללכת לבד לגינה')
            g.click('.cbot >> text=הבא');g.wait_for_timeout(60)
        g.click('.cend >> text=חידשו, שולם');g.wait_for_timeout(100);assert left()==13 and 'ללכת לבד לגינה' in g.inner_text('.cp')
        assert 'כיסא' not in g.inner_text('.cp')
        # מאמן: אותה כרטיסייה, נגיעה אחת, וביטול לפני שזה נשלח
        g.click('#sw >> text=מאמן');g.fill('#tw #ph','0520000001');g.fill('#co','482615');g.click('#tw [type=submit]');g.wait_for_timeout(200);T=g.inner_text('#tw')
        assert '₪ 3,000' not in T and 'הבת' not in T
        q=lambda:g.evaluate("JSON.parse(localStorage['azel.t.q']||'[]').length");tc=lambda:g.click('#tw .cov[aria-label*="יצחק"]');tn=lambda:left('#tw .big')
        # גיא חידש ליצחק, והמאמן כבר רואה את הכרטיסייה החדשה: 12, ועוד השיעור שנשאר
        tc();assert tn()==13;g.click('#tw .fc .f2');g.wait_for_timeout(80);assert tn()==12 and q()==1;S('tdone');g.click('#tw >> text=טעות? לבטל');g.wait_for_timeout(60);assert tn()==13 and q()==0
        g.click('#tw .bk');tc();g.wait_for_timeout(60);n0=13-tn();g.click('#tw .fc .f3');g.wait_for_timeout(60);g.click('#tw .seg button >> nth=1');g.select_option('#tw #pw',index=1);assert g.query_selector('#tw a.bt');g.click('#tw >> text=סיימתי');g.wait_for_timeout(200);assert q()==0
        r=g.evaluate("(async()=>{const h=await AZEL_API.rpc('trainer_home',{token:JSON.parse(localStorage['azel.t.tok'])});return h.clients.find(c=>c.name.startsWith('יצחק'))})()");assert len(r['log'])==n0+1 and r['log'][-1]['hw'] and r['next'],r
        tc();assert 'כבר נוקב' in g.inner_text('#tw .pp');S('tcard');g.click('#sw >> text=גיא')
        for v in ['today','clients','leads','more','team','growth','content','money','settings']:
            go(v);s=g.evaluate('document.documentElement.scrollWidth');assert s<=w,('WIDE',v,s)
            sm=g.evaluate("[...document.querySelectorAll('#mg button,#mg a,#mg input:not([type=checkbox]),#mg select')].map(x=>[x.getBoundingClientRect(),x]).filter(([r])=>r.width&&r.height&&r.height<43.5).map(([r,x])=>x.innerText||x.id)");assert not sm,(v,sm)
        print(w,'OK',er);assert not er
