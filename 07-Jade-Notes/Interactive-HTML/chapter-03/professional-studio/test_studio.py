"""Exercise the Chapter 03 file in an offline Chromium browser."""
import argparse
import os
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

CHAPTER = Path(__file__).resolve().parents[1]


def run(output):
    html = CHAPTER / "chapter-03.html"
    assert html.stat().st_size > 30_000_000
    output.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as p:
        extra = {"executable_path":os.environ["CHROMIUM_PATH"]} if "CHROMIUM_PATH" in os.environ else {}
        browser = p.chromium.launch(args=["--no-sandbox"],**extra)
        page = browser.new_context(offline=True,accept_downloads=True,viewport={"width":1366,"height":920}).new_page()
        errors, requests = [], []
        page.on("pageerror",lambda error:errors.append(str(error)))
        page.on("request",lambda req:requests.append(req.url) if req.url.startswith(("http:","https:")) else None)
        page.goto(html.as_uri(),wait_until="load")
        expect(page.locator(".lab[data-ready=true]")).to_have_count(32)
        expect(page.locator(".chapter")).to_have_count(20)
        expect(page.locator("#unit-18 .question")).to_have_count(40)
        expect(page.locator(".quiz")).to_have_count(20)
        for lab in page.locator(".lab").all():
            initial=lab.locator(".lab-metrics").inner_text()
            for control in lab.locator("[data-key]").all():
                control.evaluate("""e=>{
                    if(e.tagName==='SELECT')e.selectedIndex=(e.selectedIndex+1)%e.options.length;
                    else e.value=Number(e.value)===Number(e.max)?e.min:e.max;
                    e.dispatchEvent(new Event('input',{bubbles:true}));
                }""")
                assert lab.locator(".viz svg").count() > 0 and "NaN" not in lab.locator(".viz").inner_html()
                lab.locator("[data-action=reset]").evaluate("e=>e.click()")
            assert lab.locator(".lab-metrics").inner_text()==initial
        hinges=page.locator("#ch3-hinges")
        expect(hinges.locator(".pro-metrics strong")).to_have_text(["3","2","3","2"])
        sliders=hinges.locator("input[type=number]")
        sliders.nth(4).fill("0")
        sliders.nth(4).press("Tab")
        expect(hinges.locator(".pro-metrics strong").nth(1)).to_have_text("1")
        hinges.get_by_role("button",name="بازنشانی پارامترها").click()
        expect(hinges.locator(".pro-metrics strong").nth(1)).to_have_text("2")
        hinges.get_by_label("حالت استودیو").select_option("spline")
        size=hinges.get_by_label("تعداد واحدهای ReLU")
        size.select_option("2")
        few=float(hinges.locator(".pro-metrics strong").last.inner_text())
        size.select_option("16")
        many=float(hinges.locator(".pro-metrics strong").last.inner_text())
        assert many<few
        hinges.get_by_label("بزرگ‌نمایی محور افقی").select_option("4")
        with page.expect_download() as csv:
            hinges.get_by_role("button",name="دریافت CSV تابع").click()
        assert len(Path(csv.value.path()).read_text().splitlines())==402

        regions=page.locator("#ch3-regions")
        graph=regions.locator("canvas")
        classes=graph.evaluate("e=>e.toDataURL()")
        regions.get_by_label("رنگ پس‌زمینه").select_option("activation")
        assert classes!=graph.evaluate("e=>e.toDataURL()")
        graph.press("ArrowLeft")
        expect(regions.locator("output")).to_contain_text("الگوی فعال‌سازی")
        regions.get_by_label("مدل مرز تصمیم").select_option("linear")
        expect(regions.locator("output")).not_to_contain_text("الگوی فعال‌سازی")
        regions.get_by_label("مدل مرز تصمیم").select_option("shallow")
        regions.screenshot(path=str(output/"chapter-03-regions.png"))

        benchmark=page.locator("#ch3-benchmark")
        selector=benchmark.get_by_label("مجموعهٔ آزمون")
        index=benchmark.get_by_label("شمارهٔ نمونه")
        for key,n,side in (("fashion",10000,28),("mnist",10000,28),("optdigits",1797,32)):
            selector.select_option(key)
            index.fill(str(n-1)); index.press("Enter")
            canvas=benchmark.locator("canvas.ch2-pixel-canvas")
            assert canvas.evaluate("e=>e.width")==side
            original=canvas.evaluate("e=>e.toDataURL()")
            canvas.press("Space")
            assert canvas.evaluate("e=>e.toDataURL()")!=original
            benchmark.get_by_role("button",name="بازگردانی نمونه").click()
            assert canvas.evaluate("e=>e.toDataURL()")==original
            benchmark.get_by_role("button",name="اجرای مدل روی کل آزمون").click()
            expect(benchmark.locator(f'output[data-complete="{key}"]')).to_be_visible(timeout=60000)
            assert page.evaluate("""key => {
                const box=document.querySelector('#ch3-benchmark [data-ch2-accuracy]').parentElement;
                const meta=CHAPTER02_DATA.results[key];
                const matrix=Array.from(box.querySelectorAll('tbody tr'),row=>Array.from(row.querySelectorAll('td'),cell=>Number(cell.textContent)));
                return Number(box.querySelector('[data-ch2-accuracy]').dataset.ch2Accuracy)===meta.accuracy
                       && JSON.stringify(matrix)===JSON.stringify(meta.confusion);
           }""",key)
        page.locator("#ch3-pixels").locator("..").locator("summary").click()
        pixels=page.locator("#ch3-pixels")
        red=pixels.locator("[data-rgb-editor] input[type=number]").first
        expect(red).not_to_have_value("")
        original=red.input_value()
        red.fill("123" if original!="123" else "82")
        pixels.get_by_role("button",name="اعمال RGB").click()
        expect(pixels.locator("[data-rgb-editor] output")).to_contain_text("1")
        pixels.get_by_role("button",name="واگرد RGB").click()
        expect(red).to_have_value(original)
        mask=page.locator("#ch3-mask canvas")
        original_mask=mask.nth(1).evaluate("c=>c.toDataURL()")
        mask.first.click()
        assert original_mask!=mask.nth(1).evaluate("c=>c.toDataURL()")
        page.locator("#ch3-runpy").click()
        expect(page.locator("#ch3-pyout")).to_contain_text("x=4 -> output=4",timeout=47000)
        gallery=page.locator("#visual-gallery")
        expect(gallery.locator(".vg-photo")).to_have_count(6)
        gallery.locator(".vg-photo .vg-zoom").first.click()
        expect(gallery.locator("dialog")).to_be_visible()
        page.keyboard.press("Escape")
        for k in ("fit","evaluate"):
            gallery.locator(f'[data-ch3-video="ch2-video-{k}"]').click()
        page.wait_for_function("Array.from(document.querySelectorAll('#visual-gallery video')).every(v => v.readyState >= 1 && v.duration >= 6)")
        page.set_viewport_size({"width":390,"height":850})
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth+1")
        page.locator("#ch3-study").screenshot(path=str(output/"chapter-03-mobile.png"))
        assert not errors,errors
        assert not requests,requests
        browser.close()
    print("Passed: 32 existing labs, ReLU and approximation, Iris regions, full 21,797-sample benchmark, offline Python and video, mobile.")


if __name__=="__main__":
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("--out",type=Path,required=True)
    run(a.parse_args().out)
