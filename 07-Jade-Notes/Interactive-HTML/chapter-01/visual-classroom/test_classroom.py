"""Exercise the visual classroom from the published single HTML file."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from playwright.sync_api import sync_playwright

CHAPTER = Path(__file__).resolve().parent.parent


def main():
    book=json.loads((CHAPTER/'chapter01_visual_classroom.ipynb').read_text(encoding='utf-8'))
    code=[cell for cell in book['cells'] if cell['cell_type']=='code']
    assert len(code)==6
    for cell in code:
        run=subprocess.run([sys.executable,'-c',''.join(cell['source'])],capture_output=True,timeout=8,text=True)
        assert run.returncode==0 and run.stdout, (cell['id'],run.stderr)
    chromium={'executable_path':os.environ['CHROMIUM_PATH']} if os.environ.get('CHROMIUM_PATH') else {}
    output=Path(os.environ.get('VC_SCREENSHOTS',tempfile.gettempdir()))
    output.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as p:
        browser=p.chromium.launch(args=['--no-sandbox'],**chromium)
        page=browser.new_page(viewport={'width':1360,'height':920},accept_downloads=True)
        page.context.set_offline(True)
        errors,requests=[],[]
        page.on('pageerror',lambda error:errors.append(str(error)))
        page.on('request',lambda request:requests.append(request.url) if request.url.startswith(('http:','https:')) else None)
        page.goto((CHAPTER/'chapter-01.html').as_uri())
        page.wait_for_function("document.querySelectorAll('.vc-example .nw-panel').length === 19")
        assert page.locator('#vc-index li').count()==91
        assert page.locator('.vc-refs').count()==72
        assert page.locator('.stats .stat strong').first.inner_text()=='۳۱'
        assert page.evaluate("""() => [...document.querySelectorAll('.vc-refs a, #vc-index a, .vc-example figcaption a')]
            .every(a=>document.getElementById(a.hash.slice(1)))""")
        sources=page.locator('#vc-book a').evaluate_all("a=>a.map(e=>e.getAttribute('href'))")
        assert 'https://udlbook.github.io/udlbook/' in sources and 'https://github.com/udlbook/udlbook' in sources
        assert any('AliRezaKhatibi' in href for href in sources)
        assert page.locator('.pro-equation').count()==23
        assert page.locator('[data-experiment]').count()==8

        ex=page.locator('#fig-ex-04')
        assert '70' in ex.locator('.nw-panel').inner_text()
        ex.get_by_label('ساعت مطالعه').fill('4')
        assert '85' in ex.locator('.nw-panel').inner_text()
        ex.get_by_label('مقیاس محور عمودی').select_option('symlog')
        assert 'log₁₀' in ex.locator('.nw-panel').inner_text()
        mask=page.locator('#fig-ex-10')
        mask.get_by_role('button',name='پیکسل ماسک 2').click()
        assert '100%' in mask.locator('.nw-panel').inner_text()
        ex.get_by_role('button',name='نمای بزرگ و تنظیمات شکل').click()
        dialog=page.get_by_role('dialog')
        initial=dialog.locator('.vc-frame').bounding_box()['width']
        dialog.get_by_label('زوم شکل',exact=True).fill('2')
        assert dialog.locator('.vc-frame').bounding_box()['width'] > initial*1.8
        dialog.get_by_label('بوم',exact=True).select_option('night')
        assert dialog.locator('.vc-frame').get_attribute('data-bg')=='night'
        dialog.get_by_label('شبکهٔ راهنما',exact=True).select_option('off')
        assert dialog.locator('.vc-frame').get_attribute('data-grid')=='off'
        dialog.get_by_label('متن نشانهٔ تدریس').fill('نقطهٔ مشاهده')
        dialog.get_by_role('button',name='نشانه‌گذاری',exact=True).click()
        dialog.locator('.vc-scroll').click(position={'x':90,'y':60})
        assert dialog.locator('.vc-pin').text_content()=='نقطهٔ مشاهده'
        dialog.get_by_role('button',name='بازنشانی نما').click()
        assert dialog.get_by_label('زوم شکل',exact=True).input_value()=='1'
        dialog.get_by_role('button',name='بستن نمای شکل').click()
        assert not dialog.is_visible()

        journey=page.locator('#vc-digit')
        journey.get_by_label('مجموعهٔ ارقام',exact=True).select_option('optdigits')
        journey.get_by_label('عرض مربع پوشاندن').fill('16')
        assert journey.locator('canvas').first.get_attribute('width')=='32'
        assert journey.locator('canvas').nth(1).evaluate('''canvas=>{
          const before=canvas.parentElement.parentElement.querySelector('canvas');
          return before.toDataURL()!==canvas.toDataURL();
        }''')
        journey.get_by_role('button',name='لایهٔ دوم · ۳۲ واحد').click()
        assert journey.locator('canvas').nth(1).get_attribute('height')=='4'
        assert journey.locator('canvas').nth(1).get_attribute('width')=='8'
        journey.get_by_role('button',name='احتمال کلاس‌ها').click()
        assert journey.locator('meter').count()==6
        journey.get_by_label('تعداد امتیازها').select_option('10')
        assert journey.locator('meter').count()==20
        journey.screenshot(path=str(output/'vc-digit.png'))
        journey.get_by_label('تصویر دلخواه رقم').set_input_files(CHAPTER/'assets'/'coins.jpg')
        page.wait_for_function("document.querySelector('#vc-digit .vc-outcome').textContent.includes('بدون برچسب')")
        journey.get_by_role('button',name='بازگشت به نمونهٔ آزمون').click()
        assert 'برچسب آزمون' in journey.locator('.vc-outcome').inner_text()

        gallery=page.locator('#vc-errors')
        assert gallery.locator('.vc-error').count()>0
        gallery.get_by_label('نوع پیش‌بینی').select_option('confident')
        assert gallery.locator('.vc-error').count()>0
        gallery.get_by_role('link',name='دنبال کردن این رقم در شبکه').first.click()
        assert page.evaluate('location.hash')=='#vc-digit'
        assert journey.locator('canvas').count()==2
        atlas=page.locator('#vc-atlas')
        atlas.get_by_label('معماری انتخاب‌شده').select_option('3')
        atlas.get_by_label('ابعاد نمونهٔ ورودی').select_option('384')
        atlas.get_by_role('button',name='۳ · بردارها + CLS',exact=True).click()
        assert '577 × 768' in atlas.locator('.vc-outcome').inner_text()

        practice=page.locator('#vc-predict .vc-predict')
        for i,correct in enumerate(('0','2','2')):
            current=practice.nth(i)
            current.locator('select').select_option(correct)
            current.get_by_role('button',name='ثبت حدس و اجرای مقایسه').click()
            assert 'سازگار' in current.locator('.vc-outcome').inner_text()
            assert 'قبل' in current.locator('.nw-panel').inner_text()
        assert '14 × 14' in practice.nth(2).locator('.nw-panel').inner_text()
        notebook=page.locator('#vc-two-level')
        assert notebook.locator('textarea').count()==6
        notebook.get_by_label('سطح تمرین').select_option('کاوش')
        assert notebook.locator('.vc-note-shelf > details:visible').count()==3
        first=notebook.locator('.vc-note-shelf > details:visible').first
        first.locator('textarea').fill("print('visual notebook', 6*7)")
        first.get_by_role('button',name='اجرای آفلاین',exact=True).click()
        first.locator('pre').get_by_text('visual notebook 42').wait_for(timeout=50000)
        with page.expect_download() as downloaded:
            notebook.get_by_role('button',name='دریافت نوت‌بوک با تغییرات فعلی (.ipynb)').click()
        generated=json.loads(Path(downloaded.value.path()).read_text())
        assert any(cell.get('source')=="print('visual notebook', 6*7)" for cell in generated['cells'])
        for width in (390,768,1360):
            page.set_viewport_size({'width':width,'height':850})
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'), width
        page.set_viewport_size({'width':390,'height':850})
        atlas.screenshot(path=str(output/'vc-atlas-mobile.png'))
        assert not errors,errors
        assert not requests,requests
        browser.close()
    print('19 example figures, 72 contextual references, figure viewer, digit path, errors, experiments, atlas, and six offline notebook cells verified.')


if __name__=='__main__':
    main()
