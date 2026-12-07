from pathlib import Path
import json, threading, functools
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(SimpleHTTPRequestHandler,directory=str(p)));threading.Thread(target=server.serve_forever,daemon=True).start();url=f'http://127.0.0.1:{server.server_port}/chapter-02.html'
results=[];errors=[]
def check(name,condition): results.append({'test':name,'passed':bool(condition)})
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);ctx=browser.new_context(viewport={'width':1440,'height':1000},accept_downloads=True);page=ctx.new_page();page.on('pageerror',lambda e: errors.append(str(e)))
 page.set_default_timeout(5000)
 page.set_content((p/'chapter-02.html').read_text(),wait_until='domcontentloaded',timeout=15000)
 page.wait_for_timeout(500)
 check('27 labs initialized',page.locator('.lab[data-ready=true]').count()==27)
 check('16 sections',page.locator('.chapter').count()==16)
 check('32 exercises',page.locator('#unit-14 .question').count()==32)
 check('15 quiz questions',page.locator('.quiz').count()==15)
 page.screenshot(path=str(p/'preview-desktop.png'))
 for l in page.locator('.lab').all():
  name=l.get_attribute('data-lab');print('test',name,flush=True);before=l.locator('.lab-metrics').inner_text();controls=l.locator('[data-key]'); c=controls.first
  c.evaluate('e=>{if(e.tagName==="SELECT"){e.selectedIndex=(e.selectedIndex+1)%e.options.length}else{e.value=Number(e.value)===Number(e.max)?e.min:e.max}e.dispatchEvent(new Event("input",{bubbles:true}))}')
  check('control renders '+name,l.locator('.viz svg').count()>0 and 'NaN' not in l.locator('.viz').inner_html());l.locator('[data-action=reset]').evaluate('e=>e.click()');check('reset '+name,l.locator('.lab-metrics').inner_text()==before)
 for name in ['heat','surface','gd','diabetes','digits']:
  l=page.locator('#lab-'+name);l.scroll_into_view_if_needed();l.screenshot(path=str(p/f'preview-{name}.png'))
 l=page.locator('#lab-gd');before=l.locator('[data-key=step]').input_value();l.locator('[data-action=step]').evaluate('e=>e.click()');check('step changes',l.locator('[data-key=step]').input_value()!=before);l.locator('[data-action=play]').evaluate('e=>e.click()');page.wait_for_timeout(400);l.locator('[data-action=play]').evaluate('e=>e.click()');check('play advances',int(l.locator('[data-key=step]').input_value())>int(before)+1)
 l.locator('.expand').evaluate('e=>e.click()');check('expand',l.evaluate('e=>e.classList.contains("expanded")'));page.keyboard.press('Escape');check('escape closes',not l.evaluate('e=>e.classList.contains("expanded")'))
 with page.expect_download() as dl: l.locator('.export').evaluate('e=>e.click()')
 check('SVG export',dl.value.suggested_filename=='gd.svg')
 for b in page.locator('.gif-toggle').all():
  b.evaluate('e=>e.click()');check('gif plays',b.evaluate('e=>e.closest("figure").querySelector("img").src.startsWith("data:image/gif")'));b.evaluate('e=>e.click()');check('gif stops',b.evaluate('e=>e.closest("figure").querySelector("img").src.startsWith("data:image/png")'))
 page.locator('#theme').evaluate('e=>e.click()');check('theme',page.locator('body').evaluate('e=>e.classList.contains("dark")'));page.locator('#theme').evaluate('e=>e.click()')
 page.locator('#present').evaluate('e=>e.click()');check('presentation',page.locator('body').evaluate('e=>e.classList.contains("presentation")'));page.locator('#present').evaluate('e=>e.click()')
 page.locator('#search').fill('کمترین');check('search',page.locator('.chapter[hidden]').count()>0);page.locator('#search').fill('')
 page.locator('.quiz').first.locator('input').nth(1).evaluate('e=>e.click()');check('quiz feedback','درست' in page.locator('.quiz').first.locator('.feedback').inner_text());page.locator('#resetquiz').evaluate('e=>e.click()');check('quiz reset',page.locator('.quiz input:checked').count()==0)
 page.locator('#flashshow').evaluate('e=>e.click()');check('flash reveal',page.locator('#flashanswer').is_visible());page.locator('#flashnext').evaluate('e=>e.click()');check('flash next',not page.locator('#flashanswer').is_visible())
 page.locator('[data-done]').first.evaluate('e=>e.click()');page.locator('#projectnotes').fill('Persistence test');
 if page.url.startswith('http'):
  page.reload(wait_until='domcontentloaded');check('persistent progress',page.locator('[data-done]').first.is_checked());check('persistent notes',page.locator('#projectnotes').input_value()=='Persistence test')
 else: check('storage in current document',page.locator('[data-done]').first.is_checked())
 page.set_viewport_size({'width':390,'height':844});page.evaluate('window.scrollTo(0,0)');page.wait_for_timeout(300);page.screenshot(path=str(p/'preview-mobile.png'));check('mobile no horizontal overflow',page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'));page.locator('#mobilemenu').evaluate('e=>e.click()');check('mobile menu',page.locator('.sidebar').is_visible());
 check('no page JS errors',len(errors)==0);browser.close()
server.shutdown()
report={'passed':sum(x['passed'] for x in results),'total':len(results),'checks':results,'page_errors':errors,'limitations':['Online Pyodide and actual print output not tested','Controls tested at one endpoint plus reset; no exhaustive combinatorial verification']};(p/'test-results.json').write_text(json.dumps(report,indent=2,ensure_ascii=False));print(json.dumps({'passed':report['passed'],'total':report['total'],'failed':[x for x in results if not x['passed']],'errors':errors},ensure_ascii=False))
