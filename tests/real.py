"""שלב א: מצב "העסק האמיתי" של try.html, מול מסד מדומה ששורד טעינה מחדש"""
import pathlib,json
from playwright.sync_api import sync_playwright
U='file://'+str(pathlib.Path(__file__).resolve().parent.parent/'try.html')
MOCK='''{const g=()=>JSON.parse(sessionStorage.getItem('DB')||'{}'),L={};const fire=c=>(L[c]||[]).forEach(f=>f({docs:Object.entries(g()).filter(([k])=>k.startsWith(c+'/')).map(([k,v])=>({id:k.split('/')[1],data:()=>Object.freeze(v)})),metadata:{fromCache:false}}));
window.claude={use:async n=>window.NODB?null:n==='downloads'?{save:async x=>{window.SV=await x.data.text()}}:{doc:p=>({set:async v=>{if(window.FAIL)throw Object.assign(new Error('x'),{code:'invalid_argument'});const d=g();d[p]=v;sessionStorage.setItem('DB',JSON.stringify(d));setTimeout(()=>fire(p.split('/')[0]),5)}}),collection:c=>({onSnapshot:f=>{(L[c]=L[c]||[]).push(f);setTimeout(()=>fire(c),20);return()=>{L[c]=L[c].filter(x=>x!==f)}}})}}}'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':844});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.add_init_script(MOCK)
    g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(500);print(er);assert g.inner_text('#mg .ph h1')=='היום'
    g.click('text=העסק האמיתי');g.wait_for_timeout(500);print('empty:',g.inner_text('.fin .kn'),'|',g.inner_text('.fin p'));g.screenshot(path='/tmp/r1.png')
    g.click('text=להדביק רשימה');g.wait_for_timeout(200);g.fill('#imp','רחל כהן, 76, מירב, 12, 9, 0501234567\nדוד לוי, 80, מירב, 5, 1');g.click('text=להמשיך לבדיקה');g.wait_for_timeout(300)
    # בדיקת הרשימה: שום דבר לא נשמר לפני שהכול מולא
    assert '0 מתוך 2' in g.inner_text('#imok');g.click('text=לשמור 2 מתאמנים');g.wait_for_timeout(100);assert 'חסרים פרטים' in g.inner_text('#ts');assert 'c' not in [k[0] for k in g.evaluate("Object.keys(JSON.parse(sessionStorage.getItem('DB')||'{}'))")]
    ago=lambda n:g.evaluate("n=>{const d=new Date();d.setDate(d.getDate()-n);return [d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-')}",n)
    g.select_option('#im-t0-g','f');g.select_option('#im-r0-g','f');g.select_option('#im-r1-g','m');g.select_option('#im-r1-paid','0');g.select_option('#im-r1-med','missing');g.fill('#im-r0-last',ago(30));g.fill('#im-r0-before','24')
    g.click('text=כולם שילמו');g.click('text=כולם חתמו על שאלון');assert g.input_value('#im-r1-paid')=='0' and g.input_value('#im-r1-med')=='missing' and g.input_value('#im-r0-before')=='24'
    g.fill('#im-r0-used','13');assert 'כמה בוצעו' in g.inner_text('#ims-0');g.fill('#im-r0-used','9');assert '2 מתוך 2' in g.inner_text('#imok')
    g.screenshot(path='/tmp/r1b.png');g.click('text=לשמור 2 מתאמנים');g.wait_for_timeout(400)
    DB=lambda:{k:json.loads(v['j']) for k,v in g.evaluate("JSON.parse(sessionStorage.getItem('DB'))").items()}
    cl={c['name']:c for k,c in DB().items() if k.startswith('clients/')};r,d=cl['רחל כהן'],cl['דוד לוי']
    assert r['g']=='f' and d['g']=='m' and r['card']['paid'] and not d['card']['paid'] and r['med']=='ok' and d['med']=='missing' and r['before']==24 and len(r['log'])==9 and all(l['pre']==1 and l['d']==ago(30) for l in r['log']) and d['log'][0]['pre']==2
    w=g.inner_text('.k:has-text("רחל כהן")').replace('\n',' ');print('wall:',w);assert 'נשארו 3' in w
    g.click('.k:has-text("רחל כהן") .cov');g.wait_for_timeout(100);t=g.inner_text('.cp');assert '0 החודש, 33 בסך הכול' in t,t;assert '9 שיעורים לפני המערכת' in g.inner_text('.cp')
    # מי שצריך אותך: שאלון חסר לדוד, 30 יום בלי שיעור לרחל. השם של כל אחד פעם אחת
    g.click('.bk');g.wait_for_timeout(100);t=g.inner_text('.cards').replace('\n',' ');print('needs:',t);assert 'חסר שאלון רפואי' in t and '30 ימים' in t and len(g.query_selector_all('#mg .k'))==2
    g.screenshot(path='/tmp/r2.png',full_page=True)
    # דוד חסום עד שהשאלון נחתם
    g.click('.k:has-text("דוד") .cov');assert not g.query_selector('.fc') and 'קודם השאלון' in g.inner_text('.pp');g.click('.bk')
    # נגיעה אחת מנקבת
    g.click('.k:has-text("רחל") .cov');g.click('#mg .fc .f3');g.wait_for_timeout(300);assert 'נוקב. נשארו 2' in g.inner_text('.pp')
    tt=[c for k,c in DB().items() if k.startswith('clients/')];assert sum(1 for c in tt for l in c['log'] if not l.get('pre'))==1 and [l for c in tt for l in c['log'] if not l.get('pre')][0]['t'].startswith('t') and all(c['next'] is None for c in tt)
    g.reload(wait_until='domcontentloaded');g.wait_for_timeout(900);print('after reload:',g.get_attribute('[data-w=real]','aria-pressed'),g.inner_text('.dash').replace('\n',' ')[:90]);g.evaluate("location.hash='clients'");g.wait_for_timeout(100);assert 'נשארו 2' in g.inner_text('.k:has-text("רחל")');g.click('.k:has-text("רחל") .cov');g.click('.nowb .bt');h=g.get_attribute('#mg #wl','href');print('phone in link:',h[:32]);assert '972501234567' in h;g.keyboard.press('Escape')
    g.evaluate("location.hash='team'");g.wait_for_timeout(200);g.click('.tr:has-text("מירב") >> text=פרטים');g.wait_for_timeout(100);print('no login section:','יצירת סיסמה' not in g.inner_text('#dr'));g.keyboard.press('Escape')
    g.click('#sw >> text=גיא');g.wait_for_timeout(400);g.evaluate("location.hash='clients'");g.wait_for_timeout(200);t=g.inner_text('main');print('demo separate:','רחל כהן' not in t and 'יעקב' in t)
    g.click('text=העסק האמיתי');g.wait_for_timeout(500);g.evaluate("location.hash='clients'");g.wait_for_timeout(200);t=g.inner_text('main');print('real separate:','רחל כהן' in t and 'יעקב' not in t)
    g.evaluate("location.hash='settings'");g.wait_for_timeout(200);g.click('text=הורדת גיבוי');g.wait_for_timeout(300);bk=g.evaluate('SV');print('backup clients:',len(json.loads(bk)['clients']))
    # שם עם תגית מוצג כטקסט, גם במשפט הגדול
    q=b.new_page();q.add_init_script(MOCK);q.goto(U,wait_until='domcontentloaded');q.click('text=העסק האמיתי');q.wait_for_timeout(300);q.click('text=להדביק רשימה');q.fill('#imp','<img/src=x/onerror=window.XSS=1>, 76, מירב, 5, 4');q.click('text=להמשיך לבדיקה');q.wait_for_timeout(200)
    q.select_option('#im-t0-g','f');q.select_option('#im-r0-g','f');q.click('text=כולם שילמו');q.click('text=כולם חתמו על שאלון');q.fill('#im-r0-last',ago(2));q.click('#imok ~ * >> text=לשמור') if q.query_selector('#imok ~ *') else q.click('text=/^לשמור/');q.wait_for_timeout(400);assert '<img' in q.inner_text('.cards');q.evaluate("location.hash='today'");q.wait_for_timeout(200);assert '<img' in q.inner_text('main') and not q.evaluate('window.XSS');q.close()
    g.evaluate("sessionStorage.removeItem('DB')");g.reload(wait_until='domcontentloaded');g.wait_for_timeout(900);g.evaluate("location.hash='settings'");g.wait_for_timeout(200)
    g.set_input_files('#rst',{'name':'b.json','mimeType':'application/json','buffer':bk.encode()});g.wait_for_timeout(600);print('restore:',g.inner_text('#ts').replace('\n',' '));g.reload(wait_until='domcontentloaded');g.wait_for_timeout(900);g.evaluate("location.hash='clients'");g.wait_for_timeout(200);assert 'רחל כהן' in g.inner_text('main');print('restored: True')
    g.evaluate('window.FAIL=1');g.click('.cards .cov >> nth=0');g.click('.cp >> text=הקפאה');g.wait_for_timeout(400);print('write refused:',g.inner_text('#ts').replace('\n',' '))
    q=b.new_page();q.add_init_script('window.NODB=1;'+MOCK);q.goto(U,wait_until='domcontentloaded');q.wait_for_timeout(300);q.click('text=העסק האמיתי');q.wait_for_timeout(300);print('no storage:',q.inner_text('#ts'))
    for w in(360,390):
        g.set_viewport_size({'width':w,'height':800});print(w,g.evaluate('document.documentElement.scrollWidth'),g.evaluate("document.getElementById('sw').scrollWidth"))
    print('ERR',er);assert not er
