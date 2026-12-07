from pathlib import Path
import json, re
from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from xml.etree import ElementTree as ET
P=Path(__file__).parent
p=P/'chapter-05.html'
checks=[]; errors=[]
def check(name,condition):
    checks.append({'name':name,'passed':bool(condition)})
    if not condition: print('FAIL',name)
soup=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
for i,m in enumerate(soup.select('math'),1):
    try:
        t=ET.fromstring(str(m));ns='{http://www.w3.org/1998/Math/MathML}'; counts={'mfrac':2,'msub':2,'msup':2,'mover':2,'munder':2,'munderover':3,'msubsup':3}
        good=all(len(node)==counts.get(node.tag.replace(ns,''),len(node)) for node in t.iter());check('MathML structure '+str(i),good and m.get('dir')=='ltr')
    except ET.ParseError:check('MathML structure '+str(i),False)
check('all 34 sections',len(soup.select('[data-unit]'))==34);check('68 labs',len(soup.select('[data-lab]'))==68);check('72 exercises',len(soup.select('#practice ol > li'))==72);check('40 quiz questions',len(soup.select('.question'))==40);check('no external scripts or styles',not soup.select('script[src],link[rel=stylesheet]'));check('no white robot',not re.search('ربات سفید|white robot',soup.get_text(),re.I))
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);ctx=browser.new_context(viewport={'width':1440,'height':1000},offline=True,accept_downloads=True);page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e))); page.evaluate("Object.defineProperty(window,'localStorage',{value:{data:{},setItem(k,v){this.data[k]=String(v)},getItem(k){return this.data[k]??null}}})");page.set_content(p.read_text(encoding='utf-8'),wait_until='load');page.evaluate('document.fonts.ready');
    check('offline injected exact HTML',page.locator('html').get_attribute('lang')=='fa');check('rendered all labs',page.locator('.lab .viz svg').count()==68)
    results=page.evaluate('''() => {let ans=[];for(const el of document.querySelectorAll('.lab')){let inputs=[...el.querySelectorAll('input[type=range]')], id=el.dataset.lab;for(const [a,b] of [['defaultValue','defaultValue'],['min','min'],['max','max'],['min','max'],['max','min']]){try{inputs[0].value=inputs[0][a];inputs[1].value=inputs[1][b];inputs[0].dispatchEvent(new Event('input'));let result=el.querySelector('.viz svg');let bad=[...result.querySelectorAll('polyline,rect,circle,path')].some(n=>[...n.attributes].some(at=>/NaN|Infinity|undefined/.test(at.value)));ans.push([id+' '+a+' '+b,!!result&&!bad&&el.querySelector('.feedback').textContent.length>0]);}catch(e){ans.push([id+' '+a+' '+b+': '+e,false])}}try{el.querySelector('.reset').click();ans.push([id+' reset',inputs.every(x=>Number(x.value)===Number(x.defaultValue))]);el.querySelector('.expand').click();ans.push([id+' expand',el.classList.contains('expanded')]);el.querySelector('.expand').click();ans.push([id+' collapse',!el.classList.contains('expanded')]);}catch(e){ans.push([id+' actions '+e,false])}}return ans}''')
    for name,val in results:check(name,val)
    check('SVG export button count',page.locator('.lab .export').count()==68)
    with page.expect_download() as di:page.locator('.lab .export').first.click()
    download=di.value;check('SVG download',download.suggested_filename=='conditional.svg' and '<svg' in Path(download.path()).read_text())
    page.locator('#theme').click();check('dark theme',page.locator('body').evaluate("el=>el.classList.contains('dark')"));page.locator('#theme').click();
    page.locator('#present').click();check('presentation',page.locator('body').evaluate("el=>el.classList.contains('presentation')"));page.locator('#present').click();
    page.locator('[data-done]').first.check();check('progress',page.locator('#progresstext').inner_text().startswith('1 /'))
    page.locator('#search').fill('هیوبر');check('search filters sections',0<page.locator('[data-unit]:visible').count()<34);page.locator('#search').fill('')
    qs=page.evaluate('''() => {let a=[];for(let q of document.querySelectorAll('.question')){let k=+q.dataset.correct;let opts=q.querySelectorAll('input');opts[(k+1)%3].click();a.push(q.querySelector('.quizfeedback').textContent.startsWith('نادرست'));opts[k].click();a.push(q.querySelector('.quizfeedback').textContent.startsWith('درست'));}return a}''')
    for i,v in enumerate(qs):check('quiz feedback '+str(i),v)
    check('40 correct',page.locator('#quizscore').inner_text().startswith('40 '));page.locator('#resetquiz').click();check('quiz reset',page.locator('#quizscore').inner_text().startswith('0 '));
    page.locator('#flashshow').click();check('flash show',page.locator('#flashanswer').is_visible());page.locator('#flashnext').click();check('flash next',page.locator('#flashcount').inner_text().startswith('2 /'));page.locator('#flashprev').click();check('flash prev',page.locator('#flashcount').inner_text().startswith('1 /'))
    for i in range(page.locator('.gif-toggle').count()):
        btn=page.locator('.gif-toggle').nth(i);btn.evaluate('el=>el.click()');check('GIF play '+str(i),btn.evaluate("el=>el.previousElementSibling.previousElementSibling.src.startsWith('data:image/gif')"));btn.evaluate('el=>el.click()');check('GIF stop '+str(i),btn.evaluate("el=>el.previousElementSibling.previousElementSibling.src.startsWith('data:image/png')"))
    page.locator('#customlogits').fill('1000,1001,1002');page.locator('#customtarget').fill('2');page.locator('#calculate').click();check('stable custom CE','0.40761' in page.locator('#customout').inner_text());page.locator('#customlogits').fill('bad');page.locator('#calculate').click();check('invalid input rejected','نامعتبر' in page.locator('#customout').inner_text());page.locator('#customlogits').fill('1000,1001,1002');page.locator('#calculate').click()
    check('real digit image pixels',page.locator('.digit span').count()==64);check('real results agree Python',page.evaluate('''() => REPORT.results.filter(r=>r.seed===42&&r.raw).every(r=>{let v=realMetrics(REAL[r.dataset][r.method],1);return Math.abs(v.nll-r.raw.nll)<1e-5&&Math.abs(v.acc-r.raw.accuracy)<1e-5&&Math.abs(v.ece-r.raw.ece)<1e-5})'''))
    page.locator('#projectnotes').fill('QA notes');
    with page.expect_download() as d:page.locator('#exportnotes').click()
    check('notes JSON',json.loads(Path(d.value.path()).read_text())['notes']=='QA notes')
    with page.expect_download() as d:page.locator('#exportcsv').click()
    check('CSV 24 runs',len(Path(d.value.path()).read_text().splitlines())==25)
    with page.expect_download() as d:page.locator('#downloadcode').click()
    check('Python download','def bce_logits' in Path(d.value.path()).read_text())
    check('simulated storage contents',page.evaluate("JSON.parse(localStorage.getItem('xvarna-ch05-v1')).notes==='QA notes' && JSON.parse(localStorage.getItem('xvarna-ch05-v1')).done.s01"));page.locator('#projectnotes').fill('');page.locator('[data-done]').first.uncheck();
    page.evaluate("window.scrollTo({top:0,behavior:'instant'})");page.screenshot(path=str(P/'preview-desktop.png'),animations='disabled');
    page.locator('#s31').scroll_into_view_if_needed();page.locator('[data-lab=digit]').screenshot(path=str(P/'preview-real-digit.png'),animations='disabled');
    page.locator('[data-lab=jacobian]').screenshot(path=str(P/'preview-jacobian.png'),animations='disabled');
    page.locator('[data-lab=reliability]').screenshot(path=str(P/'preview-calibration.png'),animations='disabled');
    page.locator('[data-lab=ellipse]').screenshot(path=str(P/'preview-covariance.png'),animations='disabled');
    page.locator('[data-lab=hetero]').screenshot(path=str(P/'preview-variance.png'),animations='disabled');
    page.emulate_media(media='print');check('print hides header',not page.locator('header').is_visible());page.emulate_media(media='screen');
    page.set_viewport_size({'width':390,'height':844});page.evaluate("window.scrollTo({top:0,behavior:'instant'})");check('mobile viewport no horizontal page overflow',page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'));page.screenshot(path=str(P/'preview-mobile.png'),animations='disabled');page.locator('#mobilemenu').click();check('mobile menu opens',page.locator('.sidebar').is_visible());page.locator('#mobilemenu').click();check('mobile menu closes',not page.locator('.sidebar').is_visible());check('no uncaught page errors',not errors);browser.close()
result={'passed':sum(c['passed'] for c in checks),'total':len(checks),'checks':checks,'page_errors':errors,'environment':'Chromium offline exact HTML via set_content; file:// navigation blocked by administrator; localStorage simulated; reload persistence unverified; endpoint combinations not exhaustive; print CSS only; no Safari/Firefox checks'}
(P/'test-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2));print(result['passed'],'/',result['total'],'page errors',errors);assert result['passed']==result['total']
