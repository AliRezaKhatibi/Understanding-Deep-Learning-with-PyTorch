"""Chromium checks on standalone HTML via injected HTML (no network)."""
from pathlib import Path
import json,shutil
from playwright.sync_api import sync_playwright
P=Path(__file__).parent
checks=[]; errors=[]
def check(name,condition):checks.append({'check':name,'passed':bool(condition)})
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=shutil.which('chromium'),headless=True,args=['--no-sandbox'])
 ctx=browser.new_context(viewport={'width':1366,'height':900},accept_downloads=True);ctx.set_offline(True)
 page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.evaluate('Object.defineProperty(window,"localStorage",{value:(()=>{let m=new Map();return {getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,v)}})()})');page.set_content((P/"chapter-04.html").read_text());page.wait_for_selector('.lab .viz svg')
 check('52 labs rendered',page.locator('.lab .viz svg').count()==52);check('31 native MathML blocks',page.locator('math').count()==31);check('MathML namespace',page.locator('math').first.evaluate('e=>e.namespaceURI')=='http://www.w3.org/1998/Math/MathML')
 for lab in page.locator('.lab').all():
  id=lab.get_attribute('data-lab');inputs=lab.locator('input[type=range]');before=inputs.evaluate_all('es=>es.map(e=>e.value)')
  for i in range(2):
   for endpoint in ['min','max']:
    inputs.nth(i).evaluate('(e,k)=>{e.value=e[k];e.dispatchEvent(new Event("input",{bubbles:true}))}',endpoint)
    check(id+f' slider {i} {endpoint}',lab.locator('.viz svg').count()==1 and bool(lab.locator('.feedback').inner_text()) and not any(v in lab.locator('.viz').inner_html() for v in ['NaN','Infinity']))
  lab.locator('.reset').evaluate('e=>e.click()');check(id+' reset',inputs.evaluate_all('es=>es.map(e=>e.value)')==before)
  lab.locator('.expand').evaluate('e=>e.click()');check(id+' expand','expanded' in lab.get_attribute('class'));page.keyboard.press('Escape');check(id+' escape','expanded' not in lab.get_attribute('class'))
  with page.expect_download() as download:lab.locator('.export').evaluate('e=>e.click()')
  check(id+' SVG export',download.value.suggested_filename==id+'.svg')
 # Browser computation independent of Python-generated weights.
 check('tent reference identity',page.evaluate('()=>[1,2,3,4,5,6].every(k=>Array.from({length:2**k+1},(_,i)=>Math.abs(iter(i/2**k,k)-i%2)<1e-10).every(Boolean))'))
 check('all 450 predictions reproduce shallow seed 42 accuracy',page.evaluate('()=>Math.abs(REAL.samples.filter(s=>{let z=forward(s.x,REAL.models.shallow).at(-1);return z.indexOf(Math.max(...z))===s.y}).length/450-REAL.report.results[0].accuracy)<1e-12'))
 check('all 450 predictions reproduce deep seed 42 accuracy',page.evaluate('()=>Math.abs(REAL.samples.filter(s=>{let z=forward(s.x,REAL.models.deep).at(-1);return z.indexOf(Math.max(...z))===s.y}).length/450-REAL.report.results[1].accuracy)<1e-12'))
 page.locator('#theme').click();check('dark theme',page.locator('body').evaluate('e=>e.classList.contains("dark")'));page.locator('[data-done]').first.evaluate('e=>e.click()');check('theme stored in mocked storage',page.evaluate('localStorage.getItem("udl04:dark")==="true"'));check('study progress stored in mocked storage',page.evaluate('JSON.parse(localStorage.getItem("udl04:done")).s01===true'));page.locator('#theme').click();page.locator('[data-done]').first.evaluate('e=>e.click()')
 page.locator('#search').fill('کارایی عمق');check('search filters units',page.locator('[data-unit]:visible').count()<24);page.locator('#search').fill('')
 page.locator('#present').click();check('presentation mode',page.locator('body').evaluate('e=>e.classList.contains("presentation")'));page.locator('#present').click()
 for q in page.locator('.question').all():q.locator('input[value="'+q.get_attribute('data-correct')+'"]').evaluate('e=>e.click()')
 check('quiz all correct','26 / 26' in page.locator('#quizscore').inner_text());page.locator('#resetquiz').evaluate('e=>e.click()');check('quiz reset','0 / 26' in page.locator('#quizscore').inner_text());page.locator('#flashshow').evaluate('e=>e.click()');check('flashcard answer',page.locator('#flashanswer').is_visible());page.locator('#flashnext').evaluate('e=>e.click()');check('flashcard next','2 / 32' in page.locator('#flashcount').inner_text())
 for f in page.locator('.gif-toggle').all():
  f.evaluate('e=>e.click()');check('GIF play '+str(f),f.get_attribute('data-play')=='1');f.evaluate('e=>e.click()');check('GIF stop '+str(f),f.get_attribute('data-play')=='0')
 page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(P/'preview-desktop.png'),animations='disabled');page.locator('[data-lab="depth"]').screenshot(path=str(P/'preview-depth.png'))
 for id in ['surface','heatmap','errorgrid','jacobian','budgetmatch','knotmap','rank','paired']:
  page.locator(f'[data-lab="{id}"]').screenshot(path=str(P/f'preview-{id}.png'),animations='disabled')
 page.set_viewport_size({'width':390,'height':844});page.evaluate('window.scrollTo(0,0)');page.wait_for_timeout(200);check('mobile no page overflow',page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'));page.locator('#mobilemenu').click();check('mobile navigation',page.locator('.sidebar').is_visible());page.locator('#mobilemenu').click();page.screenshot(path=str(P/'preview-mobile.png'),animations='disabled');check('no uncaught page errors',not errors);browser.close()
result={'passed':sum(c['passed'] for c in checks),'total':len(checks),'errors':errors,'checks':checks,'limitations':['file:// and test-origin navigation blocked by environment policy; injected HTML with mocked storage used; actual reload not tested','Optional online Pyodide not tested','Print output not verified','All slider combinations not exhaustively tested','Only Chromium, not Firefox/Safari']};(P/'test-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(result['passed'],result['total'],errors);print([c for c in checks if not c['passed']]);assert result['passed']==result['total']
