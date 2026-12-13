"""Browser acceptance for the offline neural and presentation upgrades."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from playwright.sync_api import sync_playwright

CHAPTER = Path(__file__).resolve().parent.parent


def main():
    html = CHAPTER / 'chapter-01.html'
    book = json.loads((CHAPTER / 'chapter01_neural_workshop.ipynb').read_text(encoding='utf-8'))
    code = [cell for cell in book['cells'] if cell['cell_type'] == 'code']
    for cell in code:
        run = subprocess.run([sys.executable, '-c', ''.join(cell['source'])],
                             capture_output=True, text=True, timeout=5)
        assert run.returncode == 0 and run.stdout, (cell['id'], run.stderr)

    chromium = {"executable_path":os.environ["CHROMIUM_PATH"]} if os.environ.get("CHROMIUM_PATH") else {}
    output_dir = Path(os.environ.get("NW_SCREENSHOTS", tempfile.gettempdir()))
    output_dir.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(args=['--no-sandbox'], **chromium)
        page = browser.new_page(viewport={'width':1360,'height':920}, accept_downloads=True)
        page.context.set_offline(True)
        errors, requests = [], []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.on('request', lambda request: requests.append(request.url) if request.url.startswith(('http:', 'https:')) else None)
        page.goto(html.as_uri())
        page.wait_for_function("document.querySelectorAll('[data-experiment]').length === 8")
        assert page.locator('.pro-equation').count() == 23
        assert page.locator('.lesson-figure').count() == 72
        assert page.locator('.nw-arch-grid svg').count() == 8

        themes = page.locator('#nw-palette')
        results = []
        for palette in ('ocean','sand','violet','contrast'):
            themes.select_option(palette)
            assert page.locator('body').get_attribute('data-palette') == palette
            results.append(page.locator('body').evaluate("e => getComputedStyle(e).backgroundColor"))
        assert len(set(results)) == 4
        page.reload()
        assert themes.input_value() == 'contrast'
        page.locator('#theme').click()
        assert themes.input_value() == 'jade'
        assert page.locator('body').get_attribute('data-palette') is None

        def lab(id):
            return page.locator('#nw-'+id)

        def values(id):
            return lab(id).locator('.nw-metrics strong').all_text_contents()

        assert list(map(float,values('neuron')))[:3] == [1.2,-.21,1.19]
        lab('neuron').get_by_label('فعال‌سازی',exact=True).select_option('step')
        assert values('neuron')[-1] == '1'
        for weight in ('وزن افقی','وزن عمودی'):
            lab('boundary').get_by_label(weight,exact=True).fill('0')
        assert values('boundary')[-1] == 'خروجی ثابت'
        lab('boundary').get_by_label('وزن افقی',exact=True).fill('1')
        assert values('boundary')[-1] == 'خط در قاب'
        assert values('xor')[0] == '4 / 4'
        lab('xor').get_by_label('مدل XOR').select_option('linear')
        assert values('xor')[0] == '3 / 4'
        assert values('architecture') == ['72','14','86']
        lab('architecture').get_by_label('لایهٔ پنهان',exact=True).fill('1')
        assert values('architecture') == ['36','8','44']
        lab('architecture').screenshot(path=str(output_dir/'nw-architecture.png'))

        assert values('convolution')[0] == '28 × 28'
        lab('convolution').get_by_label('حاشیهٔ صفر').select_option('0')
        lab('convolution').get_by_label('گام کرنل').select_option('2')
        assert values('convolution')[0] == '13 × 13'
        lab('convolution').get_by_label('درایهٔ کرنل 1',exact=True).fill('0.5')
        lab('convolution').get_by_label('درایهٔ کرنل 1',exact=True).press('Tab')
        assert lab('convolution').get_by_label('نوع کرنل').input_value() == 'custom'
        assert values('pooling') == ['14 × 14','1','0.5']
        analytic, numeric, start, end = map(float, values('gradients'))
        assert abs(analytic-numeric) < 1e-5 and end < start
        lab('gradients').get_by_label('نرخ یادگیری',exact=True).fill('0')
        assert values('gradients')[2] == values('gradients')[3]

        for key, side in (('mnist',28),('optdigits',32)):
            lab('inspection').get_by_label('مدل رقم',exact=True).select_option(key)
            lab('inspection').get_by_label('رقم آزمون',exact=True).select_option('7')
            assert values('inspection')[0] == '7'
            assert lab('inspection').locator('canvas').first.get_attribute('width') == str(side)
            output_js = int(values('inspection')[1])
            model_ref=page.evaluate("""key => {
                const model = PRO_MODELS[key], sample = model.samples.find(s=>s.label === 7);
                return NWMath.argmax(NWMath.forward(model, sample.pixels).probabilities);
            }""",key)
            assert model_ref == output_js
        lab('inspection').locator('.nw-script summary').click()
        compiled=lab('inspection').locator('.nw-script pre').text_content()
        run=subprocess.run([sys.executable,'-'],input=compiled,capture_output=True,text=True,timeout=10)
        assert run.returncode == 0 and f'original class: {output_js}' in run.stdout, run.stderr

        catalog=page.locator('#nw-dataset')
        assert catalog.locator('.nw-catalog figure').count() == 24
        assert page.evaluate('NW_DATA.assets.length') == 146
        catalog.get_by_role('button',name='Fashion-MNIST',exact=True).click()
        assert catalog.locator('.nw-catalog figure').count() == 24
        assert catalog.locator('.nw-catalog img').first.get_attribute('width') == '28'
        catalog.get_by_role('button',name='صفحهٔ بعد',exact=True).click()
        catalog.get_by_role('button',name='صفحهٔ بعد',exact=True).click()
        assert catalog.locator('.nw-catalog figure').count() == 12

        notebook=page.locator('#nw-notebook')
        notebook.get_by_role('button',name='اجرای همهٔ سلول‌های آموزشی',exact=True).click()
        page.wait_for_function("document.querySelector('#nw-notebook [aria-live]').textContent.includes('8 از 8')", timeout=50000)
        assert 'Total: 86' in notebook.locator('pre').nth(3).text_content()
        lab('neuron').locator('.nw-script summary').click()
        lab('neuron').get_by_role('button',name='تمرین در نوت‌بوک').click()
        scratch=notebook.locator('details').last
        assert scratch.locator('textarea').input_value().startswith('x1 = 0.8')
        scratch.locator('textarea').fill("print('editable cell', 3**2)")
        scratch.get_by_role('button',name='اجرای سلول',exact=True).click()
        page.wait_for_function("document.querySelector('#nw-notebook details:last-child pre').textContent.includes('editable cell 9')", timeout=50000)
        with page.expect_download() as downloaded:
            notebook.get_by_role('button',name='دریافت نوت‌بوک با تغییرات فعلی',exact=True).click()
        edited=json.loads(Path(downloaded.value.path()).read_text())
        assert edited['cells'][-1]['source'] == "print('editable cell', 3**2)"
        for width in (390,768,1360):
            page.set_viewport_size({'width':width,'height':850})
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1')
        page.set_viewport_size({'width':390,'height':850})
        lab('convolution').screenshot(path=str(output_dir/'nw-convolution-mobile.png'))
        assert not errors, errors
        assert not requests, requests
        browser.close()
    print('8 Python scripts, 8 labs, 4 palettes, 8 diagrams, 146 previews and editable offline notebook verified.')


if __name__ == '__main__':
    main()
