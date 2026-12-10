"""Open the shipped Chapter 02 file offline and verify its learning activities."""
import argparse
import os
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

HERE = Path(__file__).resolve().parent
CHAPTER = HERE.parent


def run(output):
    html = CHAPTER / "chapter-02.html"
    assert html.stat().st_size > 30_000_000
    output.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        executable = os.environ.get("CHROMIUM_PATH")
        options = {"executable_path": executable} if executable else {}
        browser = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage"], **options)
        ctx = browser.new_context(offline=True, viewport={"width": 1366, "height": 900}, accept_downloads=True)
        page = ctx.new_page()
        blocked = []
        errors = []
        page.on("request", lambda req: blocked.append(req.url) if req.url.startswith(("http:", "https:")) else None)
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(html.as_uri(), wait_until="load")
        expect(page.locator(".lab[data-ready=true]")).to_have_count(27)
        expect(page.locator(".chapter")).to_have_count(16)
        expect(page.locator("#unit-14 .question")).to_have_count(32)
        expect(page.locator(".quiz")).to_have_count(15)
        for lab in page.locator(".lab").all():
            initial = lab.locator(".lab-metrics").inner_text()
            lab.locator("[data-key]").first.evaluate("""control => {
                if(control.tagName === 'SELECT') control.selectedIndex = (control.selectedIndex + 1) % control.options.length;
                else control.value = Number(control.value) === Number(control.max) ? control.min : control.max;
                control.dispatchEvent(new Event('input', {bubbles:true}));
            }""")
            assert lab.locator(".viz svg").count() >= 1
            assert "NaN" not in lab.locator(".viz").inner_html()
            lab.locator("[data-action=reset]").evaluate("el=>el.click()")
            assert lab.locator(".lab-metrics").inner_text() == initial
        reg = page.locator("#ch2-regression")
        expect(reg.locator("math")).to_have_count(1)
        table = reg.locator(".ch2-table").first
        initial = float(table.locator("tbody tr").first.locator("td").nth(1).inner_text())
        reg.get_by_role("button", name="۲۰ گام").click()
        learned = float(table.locator("tbody tr").first.locator("td").nth(1).inner_text())
        assert learned < initial
        reg.get_by_role("button", name="برازش بسته با دادهٔ آموزش").click()
        fitted = float(table.locator("tbody tr").first.locator("td").nth(1).inner_text())
        assert fitted <= learned
        reg.get_by_label("نمودار خروجی").select_option("1")
        reg.get_by_label("بزرگ‌نمایی محور افقی").first.select_option("4")
        with page.expect_download() as item:
            reg.get_by_role("button", name="دریافت CSV و پیش‌بینی").click()
        assert item.value.suggested_filename == "chapter02-regression.csv"
        assert len(Path(item.value.path()).read_text().splitlines()) == 443

        studio = page.locator("#ch2-benchmark")
        index = studio.get_by_label("شمارهٔ نمونه")
        selector = studio.get_by_label("مجموعهٔ آزمون")
        for key, size, side in (("fashion", 10000, 28), ("mnist", 10000, 28), ("optdigits", 1797, 32)):
            selector.select_option(key)
            index.fill(str(size - 1))
            index.press("Enter")
            assert studio.locator("canvas.ch2-pixel-canvas").evaluate("c => c.width") == side
            before = studio.locator("canvas.ch2-pixel-canvas").evaluate("c => c.toDataURL()")
            studio.locator("canvas.ch2-pixel-canvas").focus()
            studio.locator("canvas.ch2-pixel-canvas").press("Space")
            after = studio.locator("canvas.ch2-pixel-canvas").evaluate("c => c.toDataURL()")
            assert before != after
            studio.get_by_role("button", name="بازگردانی نمونه").click()
            assert studio.locator("canvas.ch2-pixel-canvas").evaluate("c => c.toDataURL()") == before
            studio.get_by_role("button", name="اجرای مدل روی کل آزمون").click()
            expect(studio.locator(f'output[data-complete="{key}"]')).to_be_visible(timeout=60000)
            match = page.evaluate("""key => {
                const meta = CHAPTER02_DATA.results[key];
                const container = document.querySelector('#ch2-benchmark .ch2-scroll');
                const accuracy = Number(container.querySelector('[data-ch2-accuracy]').dataset.ch2Accuracy);
                const cells = Array.from(container.querySelectorAll('tbody tr'), tr => Array.from(tr.querySelectorAll('td'), t => Number(t.textContent)));
                return accuracy === meta.accuracy && JSON.stringify(cells) === JSON.stringify(meta.confusion);
            }""", key)
            assert match, key

        page.locator("#ch2-images summary").click()
        pixel = page.locator('#ch2-pixels [data-studio="pixel"]')
        expect(page.locator("#ch2-mask [data-studio=mask]")).to_have_count(1)
        expect(pixel.locator("canvas").first).to_be_visible()
        expect(pixel.locator("[data-rgb-editor]")).to_have_count(1)
        page.locator("#runpython").click()
        expect(page.locator("#pyout")).to_contain_text("MSE", timeout=47000)
        page.locator("#runpy").click()
        expect(page.locator("#ch2-pyout")).to_contain_text("MSE train=", timeout=47000)

        gallery = page.locator("#visual-gallery")
        expect(gallery.locator(".vg-photo")).to_have_count(8)
        gallery.locator(".vg-photo .vg-zoom").first.click()
        expect(gallery.locator("dialog")).to_be_visible()
        page.keyboard.press("Escape")
        expect(gallery.locator("dialog")).not_to_be_visible()
        for name in ("fit", "evaluate"):
            gallery.locator(f'[data-ch2-video="ch2-video-{name}"]').click()
        expect(gallery.locator("video")).to_have_count(2)
        page.wait_for_function("Array.from(document.querySelectorAll('#visual-gallery video')).every(v => v.readyState >= 1 && v.duration >= 6)")
        page.locator("#theme").click()
        assert page.locator("body").evaluate("el => el.classList.contains('dark')")
        page.locator("#theme").click()
        page.locator("#ch2-regression").screenshot(path=str(output / "chapter-02-regression.png"))
        page.set_viewport_size({"width":390,"height":850})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1")
        page.locator("#ch2-study").screenshot(path=str(output / "chapter-02-mobile.png"))
        assert not blocked, blocked
        assert not errors, errors
        browser.close()
    print("Passed: 27 legacy labs, regression/CSV, all 21,797 benchmark predictions, native pixel editing, image gallery, offline Python/video, theme and mobile.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    run(args.out)
