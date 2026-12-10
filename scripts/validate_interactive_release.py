"""Independent real-origin browser and deterministic rebuild checks.

Run per chapter in a clean checkout. Reports are written outside the lesson
directory so the release manifest and historical evidence are not mutated.
"""
import argparse
import functools
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = Path(__file__).resolve().parents[1]
LABS = {1: 23, 2: 27, 3: 32, 4: 52, 5: 68}
# Static HTML math elements, excluding JS templates (10 in ch02, 11 in ch03).
MATH = {1: 144, 2: 145, 3: 177, 4: 34, 5: 43}


def rebuild(folder, n, out):
    page = folder / f"chapter-{n:02d}.html"
    original = page.read_bytes()
    try:
        subprocess.run([sys.executable, "build.py"], cwd=folder, check=True)
        if n == 1:
            subprocess.run([sys.executable, "upgrade.py"], cwd=folder, check=True)
        rebuilt = page.read_bytes()
        result = {
            "original_sha256": hashlib.sha256(original).hexdigest(),
            "rebuilt_sha256": hashlib.sha256(rebuilt).hexdigest(),
            "identical": original == rebuilt,
        }
        if not result["identical"]:
            pos = next((i for i, (a, b) in enumerate(zip(original, rebuilt)) if a != b),
                       min(len(original), len(rebuilt)))
            result["first_difference_byte"] = pos
            result["original_context"] = original[max(0, pos-80):pos+250].decode("utf-8", "replace")
            result["rebuilt_context"] = rebuilt[max(0, pos-80):pos+250].decode("utf-8", "replace")
            (out / "rebuilt.html").write_bytes(rebuilt)
        return result
    finally:
        page.write_bytes(original)


def browser_check(folder, n, out):
    from playwright.sync_api import sync_playwright
    checks, errors = [], []
    def check(name, value):
        checks.append({"name": name, "passed": bool(value)})
    class QuietHandler(SimpleHTTPRequestHandler):
        def log_message(self, *_):
            pass
    server = ThreadingHTTPServer(
        ("127.0.0.1", 0), functools.partial(QuietHandler, directory=str(folder)))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    filename = f"chapter-{n:02d}.html"
    local = f"http://127.0.0.1:{server.server_port}/"
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True)
            for mode, url in [("file", (folder / filename).as_uri()),
                              ("http", local + filename)]:
                static = browser.new_context(java_script_enabled=False)
                static.route("**/*", lambda route: route.continue_()
                             if route.request.url.startswith((local, "file:", "data:", "blob:"))
                             else route.abort())
                static_page = static.new_page()
                static_page.goto(url, wait_until="load")
                static_count = static_page.locator("math").count()
                check(mode + " static MathML count", static_count == MATH[n])
                static.close()
                ctx = browser.new_context(viewport={"width": 1440, "height": 1000})
                # No outside network, while preserving a real local origin.
                ctx.route("**/*", lambda route: route.continue_()
                          if route.request.url.startswith((local, "file:", "data:", "blob:"))
                          else route.abort())
                page = ctx.new_page()
                page.on("pageerror", lambda exc: errors.append(str(exc)))
                page.set_default_timeout(12000)
                page.goto(url, wait_until="load")
                selector = (".lab .metrics" if n == 1 else
                            ".lab[data-ready=true]" if n in (2, 3) else ".lab .viz svg")
                page.wait_for_function(
                    "a => document.querySelectorAll(a[0]).length === a[1]",
                    arg=[selector, LABS[n]])
                check(mode + " all labs initialized", page.locator(selector).count() == LABS[n])
                live_count = page.locator("math").count()
                print(f"{mode}: static math={static_count}, live math={live_count}")
                check(mode + " native MathML preserved", live_count >= static_count)
                check(mode + " MathML namespace",
                      page.locator("math").evaluate_all(
                          "es => es.every(e => e.namespaceURI === 'http://www.w3.org/1998/Math/MathML')"))
                check(mode + " Persian RTL",
                      page.locator("html").get_attribute("dir") == "rtl")
                check(mode + " brand", "آکادمی رویش AI" in page.locator("body").inner_text())
                # All original lab controls have their dedicated historical regression suite.
                # Here check real-origin rendering and theme persistence without emulating storage.
                page.screenshot(path=str(out / (mode + "-desktop.png")))
                if mode == "http":
                    before = page.locator("body").evaluate("e => e.classList.contains('dark')")
                    page.locator("#theme").evaluate("e => e.click()")
                    after = page.locator("body").evaluate("e => e.classList.contains('dark')")
                    check("http theme toggled", before != after)
                    page.reload(wait_until="load")
                    check("http theme persisted across reload",
                          page.locator("body").evaluate("e => e.classList.contains('dark')") == after)
                    page.locator("#theme").evaluate("e => e.click()")
                page.set_viewport_size({"width": 390, "height": 844})
                page.wait_for_timeout(300)
                check(mode + " mobile no horizontal overflow",
                      page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
                page.screenshot(path=str(out / (mode + "-mobile.png")))
                ctx.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join()
    check("no uncaught page errors", not errors)
    return {"checks": checks, "errors": errors,
            "passed": sum(c["passed"] for c in checks), "total": len(checks)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--chapter", type=int, choices=LABS, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mode", choices=["browser", "rebuild"], required=True)
    args = parser.parse_args()
    folder = ROOT / "07-Jade-Notes" / "Interactive-HTML" / f"chapter-{args.chapter:02d}"
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    try:
        result = (rebuild(folder, args.chapter, out) if args.mode == "rebuild"
                  else browser_check(folder, args.chapter, out))
    except Exception as exc:
        result = {"exception": repr(exc)}
    (out / (args.mode + ".json")).write_text(json.dumps(result, indent=2, ensure_ascii=False))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    good = result.get("identical") if args.mode == "rebuild" else (
        result.get("total", 0) > 0 and result.get("passed") == result.get("total"))
    return 0 if good else 1


if __name__ == "__main__":
    raise SystemExit(main())
