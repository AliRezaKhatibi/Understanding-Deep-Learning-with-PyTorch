"""Fresh Chapter 01 browser acceptance test. Never overwrites historical reports."""
from pathlib import Path
import base64, json, os, struct
from playwright.sync_api import sync_playwright

BASE = Path(__file__).resolve().parent
OUT = BASE / "validation-latest"
OUT.mkdir(exist_ok=True)
results, errors = [], []

def check(name, condition):
    results.append({"name": name, "pass": bool(condition)})
    assert condition, name

try:
    with sync_playwright() as p:
        args = {"headless": True, "args": ["--no-sandbox"]}
        if os.environ.get("CHROMIUM_PATH"):
            args["executable_path"] = os.environ["CHROMIUM_PATH"]
        browser = p.chromium.launch(**args)
        page = browser.new_page(viewport={"width": 1440, "height": 1000}, accept_downloads=True)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto((BASE / "chapter-01.html").as_uri())
        page.wait_for_function("document.querySelectorAll('.lx-panel').length === 23")
        page.wait_for_function("document.querySelector('#real-coins .lx-pair canvas').width === 384")
        page.evaluate("document.querySelectorAll('.pro-old').forEach(e => e.open = true)")
        check("23 old labs", page.locator(".lab .metrics").count() == 23)
        check("23 formula panels", page.locator(".lx-panel .lx-math").count() == 23)
        check("21 independent numerical examples", page.locator(".lx-micro").count() == 21)
        check("6 real data labs", page.locator(".real-lab").count() == 6)
        check("original quiz retained", page.locator(".question").count() == 12)
        check("MathML in all labs", page.locator(".lx-panel math").count() >= 40)
        for lab in page.locator(".lx-micro").all():
            for slider in lab.locator("input[type=range]").all():
                for bound in ["min","max"]:
                    slider.evaluate("(e,b)=>{e.value=e[b];e.dispatchEvent(new Event('input',{bubbles:true}))}",bound)
                    check("finite micro-lab output", not any(v in lab.locator(".lx-live").inner_text() for v in ("NaN","Infinity","undefined")))
            lab.get_by_role("button", name="بازنشانی مثال").click()
        reg = page.locator("#lab-reg")
        reg.locator("[data-action=fit]").click()
        check("original regression MSE", float(reg.locator(".metrics .metric").filter(has_text="MSE").locator("strong").inner_text()) == 0)
        reg.get_by_role("button", name="ثبت وضعیت برای مقایسه").click()
        check("comparison captures snapshot", reg.locator(".lx-table tr").count() == 2)
        reg.get_by_role("button", name="پاک‌کردن مقایسه").click()
        check("comparison reset", reg.locator(".lx-table").count() == 0)
        digits = page.locator("#real-digits .pro-old, #real-digits .lab-body:not(:has(.pro-old))")
        digits.locator("#digit-eval").click()
        check("original held-out accuracy", "96.22%" in digits.locator("#digit-all").inner_text())
        c = digits.locator(".lx-digit")
        check("editable 32x32 canvas", c.evaluate("(e)=>e.width===32 && e.height===32"))
        check("digit studio prediction present", "کلاس" in digits.locator(".lx-result").inner_text())
        digits.get_by_role("button",name="بوم خالی", exact=True).click()
        check("blank digit canvas", c.evaluate("(e)=>[...e.getContext('2d').getImageData(0,0,32,32).data].every((v,i)=>i%4===3?v===255:v===0)"))
        c.scroll_into_view_if_needed()
        c.click(position={"x": 20, "y": 20})
        check("digit paint changes pixels", c.evaluate("(e)=>[...e.getContext('2d').getImageData(0,0,32,32).data].some((v,i)=>i%4!==3 && v>0)"))
        digits.get_by_role("button",name="نمونه اصلی", exact=True).click()
        with page.expect_download() as downloaded:
            digits.get_by_role("button",name="PNG ۳۲×۳۲").click()
        check("digit export PNG native 32", struct.unpack(">II", Path(downloaded.value.path()).read_bytes()[16:24])==(32,32))
        mask = page.locator("#real-coins .lx-special")
        original, output = mask.locator("canvas").nth(0), mask.locator("canvas").nth(1)
        check("native coin image and mask dimensions", original.evaluate("(e)=>[e.width,e.height]")==output.evaluate("(e)=>[e.width,e.height]")==[384,303])
        slider=mask.locator("input[type=range]").first
        slider.evaluate("(e)=>{e.value=0;e.dispatchEvent(new Event('input',{bubbles:true}))}")
        mask.get_by_role("button",name="پاک‌کردن ماسک").click()
        original.scroll_into_view_if_needed()
        original.click(position={"x": 30, "y": 30})
        selected = "(e)=>{let a=e.getContext('2d').getImageData(0,0,e.width,e.height).data,n=0;for(let i=0;i<a.length;i+=4)n+=a[i]===255;return n}"
        check("single pixel mask", output.evaluate(selected)==1)
        mask.get_by_role("button",name="واگرد (سه گام)").click()
        check("undo mask", output.evaluate(selected)==0)
        mask.get_by_role("button",name="ماسک از آستانه").click()
        check("threshold mask nonempty", 0 < output.evaluate(selected) < 384*303)
        with page.expect_download() as downloaded:
            mask.get_by_role("button",name="دریافت ماسک PNG").click()
        check("mask PNG preserves native dimensions",struct.unpack(">II",Path(downloaded.value.path()).read_bytes()[16:24])==(384,303))
        img = page.evaluate("()=>{let c=document.createElement('canvas');c.width=17;c.height=11;let x=c.getContext('2d');x.fillStyle='red';x.fillRect(0,0,17,11);return c.toDataURL('image/png').split(',')[1]}")
        mask.locator("input[type=file]").set_input_files({"name":"test.png","mimeType":"image/png","buffer":base64.b64decode(img)})
        page.wait_for_function("document.querySelector('#real-coins .lx-pair canvas').width===17")
        check("uploaded image native dimensions",output.evaluate("(e)=>[e.width,e.height]")==[17,11])
        mask.get_by_role("button",name="تصویر سکه‌ها").click()
        page.wait_for_function("document.querySelector('#real-coins .lx-pair canvas').width===384")
        page.locator("#real-digits .lx-special").last.screenshot(path=str(OUT/"digit-studio.png"))
        mask.screenshot(path=str(OUT/"mask-studio.png"))
        page.locator("#theme").click()
        check("dark theme", page.locator("body").evaluate("(e)=>e.classList.contains('dark')"))
        page.set_viewport_size({"width":390,"height":844})
        check("mobile global width",page.evaluate("document.documentElement.scrollWidth <= innerWidth+1"))
        page.locator("#real-digits .lx-special").last.screenshot(path=str(OUT/"digit-mobile.png"))
        check("no browser errors",not errors)
        browser.close()
finally:
    (OUT/"browser-report.json").write_text(json.dumps({"checks":results,"errors":errors,"runtime":"Chromium file://","limitations":["Pyodide online runtime and physical printing not tested"]},ensure_ascii=False,indent=2),encoding="utf-8")
