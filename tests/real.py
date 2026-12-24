"""שלב א: מצב "העסק האמיתי" של try.html, מול מסד מדומה ששורד טעינה מחדש"""
import pathlib,json
from playwright.sync_api import sync_playwright
U='file://'+str(pathlib.Path(__file__).resolve().parent.parent/'try.html')
MOCK='''{const g=()=>JSON.parse(sessionStorage.getItem('DB')||'{}'),L={};const fire=c=>(L[c]||[]).forEach(f=>f({docs:Object.entries(g()).filter(([k])=>k.startsWith(c+'/')).map(([k,v])=>({id:k.split('/')[1],data:()=>Object.freeze(v)})),metadata:{fromCache:false}}));
window.claude={use:async n=>window.NODB?null:n==='downloads'?{save:async x=>{window.SV=await x.data.text()}}:{doc:p=>({set:async v=>{if(window.FAIL)throw Object.assign(new Error('x'),{code:'invalid_argument'});const d=g();d[p]=v;sessionStorage.setItem('DB',JSON.stringify(d));setTimeout(()=>fire(p.split('/')[0]),5)}}),collection:c=>({onSnapshot:f=>{(L[c]=L[c]||[]).push(f);setTimeout(()=>fire(c),20);return()=>{L[c]=L[c].filter(x=>x!==f)}}})}}}'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':390,'height':844});er=[];g.on('pageerror',lambda e:er.append(str(e)));g.add_init_script(MOCK)
    g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(500);print(er);assert g.query_selector('.job')
    g.click('text=העסק האמיתי');g.wait_for_timeout(500);print('empty:',g.inner_text('.fin h2'),'|',g.inner_text('.fin .why'));g.screenshot(path='/tmp/r1.png')
    g.click('text=להוספת מתאמנים');g.wait_for_timeout(200);g.fill('#imp','רחל כהן, 76, מירב, 12, 9, 0501234567\nדוד לוי, 80, מירב, 5, 1');g.click('text=להוסיף');g.wait_for_timeout(300);g.screenshot(path='/tmp/r2.png',full_page=True)
    g.evaluate("location.hash='trainer'");g.wait_for_timeout(200);g.select_option('#ts2',label='מירב');g.wait_for_timeout(100);g.click('#mg .pcl >> nth=0');g.click('#mg .f1');g.click('#mg .phb .seg button >> nth=1')
    if g.query_selector('#mg #pm'):g.check('#mg #pm')
    g.wait_for_timeout(80);g.click('#mg .bigb');g.wait_for_timeout(400)
    g.reload(wait_until='domcontentloaded');g.wait_for_timeout(900);print('after reload:',g.get_attribute('[data-w=real]','aria-pressed'),g.inner_text('.tod h1'),'|',g.inner_text('.job h2'));print('phone in link:',g.get_attribute('#mg #wl','href')[:32])
    g.evaluate("location.hash='team'");g.wait_for_timeout(200);g.click('.tr:has-text("מירב")');g.wait_for_timeout(100);print('no login section:','יצירת סיסמה' not in g.inner_text('#dr'));g.keyboard.press('Escape')
    g.click('#sw >> text=גיא');g.wait_for_timeout(400);g.evaluate("location.hash='clients'");g.wait_for_timeout(200);t=g.inner_text('main');print('demo separate:','רחל כהן' not in t and 'יעקב' in t)
    g.click('text=העסק האמיתי');g.wait_for_timeout(500);g.evaluate("location.hash='clients'");g.wait_for_timeout(200);t=g.inner_text('main');print('real separate:','רחל כהן' in t and 'יעקב' not in t)
    g.evaluate("location.hash='settings'");g.wait_for_timeout(200);g.click('text=הורדת גיבוי');g.wait_for_timeout(300);bk=g.evaluate('SV');print('backup clients:',len(json.loads(bk)['clients']))
    g.evaluate("sessionStorage.removeItem('DB')");g.reload(wait_until='domcontentloaded');g.wait_for_timeout(900);g.evaluate("location.hash='settings'");g.wait_for_timeout(200)
    g.set_input_files('#rst',{'name':'b.json','mimeType':'application/json','buffer':bk.encode()});g.wait_for_timeout(600);print('restore:',g.inner_text('#ts').replace('\n',' '));g.reload(wait_until='domcontentloaded');g.wait_for_timeout(900);g.evaluate("location.hash='clients'");g.wait_for_timeout(200);print('restored:',"רחל כהן" in g.inner_text('main'))
    g.evaluate('window.FAIL=1');g.click('.wl >> nth=0');g.click('#dr >> text=הקפאה');g.wait_for_timeout(400);print('write refused:',g.inner_text('#ts').replace('\n',' '))
    q=b.new_page();q.add_init_script('window.NODB=1;'+MOCK);q.goto(U,wait_until='domcontentloaded');q.wait_for_timeout(300);q.click('text=העסק האמיתי');q.wait_for_timeout(300);print('no storage:',q.inner_text('#ts'))
    for w in(360,390):
        g.set_viewport_size({'width':w,'height':800});print(w,g.evaluate('document.documentElement.scrollWidth'),g.evaluate("document.getElementById('sw').scrollWidth"))
    print('ERR',er)
