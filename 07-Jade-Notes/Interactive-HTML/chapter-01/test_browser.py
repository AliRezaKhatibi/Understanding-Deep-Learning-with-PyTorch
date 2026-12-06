from pathlib import Path
from playwright.sync_api import sync_playwright
import json
base=Path(__file__).parent
errors=[]; results=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':1000});page.on('pageerror',lambda e: errors.append(str(e)));page.set_content((base/'chapter-01.html').read_text().replace('<head>','<head><script>window.__testStore={}; Object.defineProperty(window,\"localStorage\",{value:{getItem:k=>window.__testStore[k]??null,setItem:(k,v)=>window.__testStore[k]=v,clear:()=>window.__testStore={}}});</script>'));page.wait_for_selector('#lab-reg .metrics');page.wait_for_selector('#real-pixel .metric');page.wait_for_selector('#real-coins .metric');page.screenshot(path=str(base/'preview-desktop.png'));
 def check(name,cond):
  results.append({'test':name,'passed':bool(cond)});assert cond,name
 check('23 labs initialized',page.locator('.lab .metrics').count()==23)
 check('no conversion explanation', 'جزوه ۲۷ صفحه‌ای ارسالی' not in page.locator('main').inner_text() and 'فراتر از جزوه اولیه' not in page.locator('main').inner_text())
 check('6 real labs',page.locator('.real-lab').count()==6)
 check('23 expanded-view buttons',page.locator('.lab-expand').count()==23)
 page.locator('#digit-eval').click();check('digits test accuracy 96.22%', '96.22%' in page.locator('#digit-all').inner_text());page.locator('#real-digits').screenshot(path=str(base/'preview-digits.png'))
 page.locator('#digit-noise').evaluate('(e)=>{e.value=10;e.dispatchEvent(new Event("input"))}');page.locator('#digit-eval').click();check('digits corruption changes accuracy','96.22%' not in page.locator('#digit-all').inner_text());page.locator('#digit-reset').click()
 page.locator('#iris-filter').select_option('0');check('iris subset 50 rows','50' in page.locator('#real-iris .metrics').inner_text());page.locator('#iris-filter').select_option('all');page.locator('#real-iris').screenshot(path=str(base/'preview-iris.png'))
 page.locator('#coins-th').evaluate('(e)=>{e.value=0;e.dispatchEvent(new Event("input"))}');check('coins threshold zero all pixels','116352' in page.locator('#real-coins .metrics').inner_text());page.locator('#coins-reset').click();page.locator('#real-coins').screenshot(path=str(base/'preview-coins.png'))
 page.locator('#rgb-x').evaluate('(e)=>{e.value=10;e.dispatchEvent(new Event("input"))}');check('RGB slider and real photo canvas',page.locator('#rgb-x-value').inner_text()=='10' and page.locator('#real-pixel .metric').count()==3);page.locator('#rgb-reset').click();page.locator('#real-pixel').screenshot(path=str(base/'preview-pixels.png'))
 page.locator('#restore-next').click();check('inpaint next stage','ناحیه حذف‌شده' in page.locator('#restore-label').inner_text());page.locator('#restore-gif').click();check('real inpaint gif',page.locator('#restore-image').get_attribute('src').startswith('data:image/gif'));page.locator('#restore-gif').click()
 page.locator('#light-gif').click();check('real light gif',page.locator('#light-photo').get_attribute('src').startswith('data:image/gif'));page.locator('#light-gif').click()
 page.locator('#real-digits .lab-expand').click();check('expanded view',page.locator('#real-digits').evaluate('(e)=>e.classList.contains("lab-expanded")'));page.keyboard.press('Escape');check('escape closes expanded view',not page.locator('#real-digits').evaluate('(e)=>e.classList.contains("lab-expanded")'))
 check('19 worked examples',page.locator('blockquote').filter(has_text='مثال حل‌شدهٔ').count()==19)
 check('21 original exercise inputs',page.locator('.exercise-note').count()==21)
 check('12 quiz questions',page.locator('.question').count()==12)
 check('MathML',page.locator('math').count()>=100)
 page.locator('#lab-reg [data-action=fit]').click();check('OLS MAE zero and prediction 70','0.00' in page.locator('#lab-reg .metrics').inner_text() and '70.0' in page.locator('#lab-reg .metrics').inner_text());page.locator('#lab-reg').screenshot(path=str(base/'preview-regression.png'))
 page.locator('#lab-mask [data-action=clear]').click();check('mask clear',page.locator('#lab-mask button.on').count()==0);page.locator('#lab-mask [data-pixel="0"]').click();check('mask edit',page.locator('#lab-mask button.on').count()==1)
 page.locator('#lab-cluster [data-action=finish]').click();check('kmeans finite', 'NaN' not in page.locator('#lab-cluster .metrics').inner_text())
 page.locator('#lab-rl [data-action=learn]').click();check('Q-learning reaches goal','هدف' in page.locator('#lab-rl .metrics').inner_text())
 for slider in page.locator('.lab input[type=range]').all():
  for v in ['min','max']:
   slider.evaluate('(e,a)=>{e.value=e[a]; e.dispatchEvent(new Event("input", {bubbles:true}))}',v)
 check('all lab slider extremes finite',not page.locator('.lab .metrics').filter(has_text='NaN').count())
 for btn in page.locator('.lab [data-action=reset]').all():btn.click()
 page.locator('input[name=q0][value="1"]').check();check('quiz feedback','1 پاسخ درست' in page.locator('#quizscore').inner_text());page.locator('#done-unit-01').check();page.locator('#notepad').fill('یادداشت آزمایشی');check('progress storage write',page.evaluate('JSON.parse(window.__testStore["xvarna-udl01-done"])["unit-01"]')==True);check('note storage write',page.evaluate('JSON.parse(window.__testStore["xvarna-udl01-notepad"])')=='یادداشت آزمایشی');check('quiz storage write',page.evaluate('JSON.parse(window.__testStore["xvarna-udl01-quiz"])[0]')==1)
 page.locator('#theme').click();check('dark theme',page.locator('body').evaluate('(e)=>e.classList.contains("dark")'));page.locator('#theme').click();page.locator('#search').fill('تقویتی');check('search works','بخش منطبق' in page.locator('#searchstatus').inner_text());page.locator('#search').fill('');page.locator('#flip').click();check('flashcard works','Artificial Intelligence' in page.locator('#flashtext').inner_text());
 page.locator('#present').click();check('presentation mode',page.locator('body').evaluate('(e)=>e.classList.contains("present")'));page.locator('#present').click();
 page.evaluate('localStorage.clear();document.documentElement.style.scrollBehavior="auto";window.scrollTo(0,0)');page.set_viewport_size({'width':390,'height':844});page.evaluate('window.scrollTo(0,0)');page.wait_for_timeout(300);page.screenshot(path=str(base/'preview-mobile.png'));check('mobile no global horizontal overflow',page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'));page.locator('#mobilemenu').click();check('mobile menu visible',page.locator('.sidebar').is_visible());check('no JS page errors',not errors);b.close()
(base/'test-results.json').write_text(json.dumps({'tests':results,'errors':errors,'browser':'Chromium','note':'HTML injected into Chromium blank page due to navigation policy. Storage emulated; persistence across real reload and Pyodide CDN execution not tested.'},ensure_ascii=False,indent=2));print(json.dumps(results,ensure_ascii=False));
