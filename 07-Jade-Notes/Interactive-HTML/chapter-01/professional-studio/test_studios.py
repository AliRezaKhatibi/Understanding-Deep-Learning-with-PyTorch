"""Acceptance tests for trained, offline Chapter 01 HTML."""
import argparse
import csv
import json
import os
import struct
import subprocess
import sys
from pathlib import Path
from time import perf_counter

from playwright.sync_api import sync_playwright


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("html", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--preview", action="store_true")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    checks, errors, requests, timings = [], [], [], {}

    def check(name, passed):
        checks.append({"name": name, "passed": bool(passed)})
        assert passed, name

    def png_size(download):
        with Path(download.path()).open("rb") as stream:
            return struct.unpack(">II", stream.read(24)[16:24])

    def dimensions(canvas):
        return canvas.evaluate("(e) => [e.width, e.height]")

    def red_pixels(canvas):
        return canvas.evaluate("""e => {
          const data = e.getContext("2d").getImageData(0, 0, e.width, e.height).data;
          return Array.from(data).filter((_, i) => i % 4 === 0);
        }""")

    try:
        with sync_playwright() as p:
            executable = {"executable_path": os.environ["CHROMIUM_PATH"]} if os.environ.get("CHROMIUM_PATH") else {}
            browser = p.chromium.launch(args=["--no-sandbox"], **executable)
            page = browser.new_page(viewport={"width": 1440, "height": 960}, accept_downloads=True)
            page.context.set_offline(True)
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("request", lambda request: requests.append(request.url) if request.url.startswith(("http:", "https:")) else None)
            start = perf_counter()
            page.goto(args.html.resolve().as_uri())
            page.wait_for_function("document.querySelectorAll('.pro-equation').length === 23")
            page.wait_for_function("document.querySelector('#real-pixel .pro canvas').width === 600")
            timings["ready_ms"] = round((perf_counter() - start) * 1000)
            check("23 editable MathML studios", page.locator(".pro-equation math").count() == 23)
            check("both course brands", all(brand in page.locator("body").inner_text() for brand in ("XVARNA", "آکادمی رویش AI")))

            for eq in page.locator(".pro-equation").all():
                panel = eq.locator("..")
                lab = panel.evaluate("e => e.closest('[id]').id")
                variables = list(dict.fromkeys(eq.locator("[data-var]").evaluate_all("nodes => nodes.map(e => e.dataset.var)")))
                for key in variables:
                    token = eq.locator(f'[data-var="{key}"]').first
                    token.press("Enter")
                    field = panel.locator(".pro-pop input")
                    check(f"{lab} opens {key} with keyboard", field.is_visible())
                    for bound in ("min", "max"):
                        value = field.get_attribute(bound)
                        field.fill(value)
                        check(f"{lab} {key} at {bound}", abs(float(token.text_content()) - float(value)) < 0.00005)
                        result = panel.locator(".pro-metrics").inner_text()
                        check(f"{lab} {key} finite at {bound}", result and not any(bad in result for bad in ("NaN", "Infinity", "undefined")))
                    panel.get_by_role("button", name="بستن", exact=True).click()
                panel.get_by_role("button", name="بازنشانی", exact=True).click()

            teaching = "CHAPTER 01 TEACHING VISUALS" in args.html.read_text(encoding="utf-8")
            if teaching:
                check("all 72 lesson headings have adjacent figures", page.evaluate("""() => {
                    const headings = [...document.querySelectorAll('section[data-unit] h2, section[data-unit] h3')]
                        .filter(heading => !heading.closest('.lab-body, .lab-head'));
                    return headings.length === 72 && headings.every(heading =>
                        heading.nextElementSibling?.classList.contains('lesson-figure'));
                }"""))
                check("trained models have real native test examples and matching architectures",
                      page.locator("#teaching-trained-models .lesson-model img").count() == 6 and
                      "92.21%" in page.locator("#teaching-trained-models").inner_text() and
                      "97.14%" in page.locator("#teaching-trained-models").inner_text())
                check("23 live topic visuals have graphics", page.locator(".topic-visual svg").count() == 23)
                code_samples = page.locator(".lab-python code").all_text_contents()
                check("23 copyable lab programs", len(code_samples) == 23)
                for index, code in enumerate(code_samples):
                    run = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=10)
                    check(f"teaching Python example {index + 1} executes", run.returncode == 0 and bool(run.stdout))

                network = page.locator("#lab-network .pro-root")
                graphic = network.locator(".topic-visual")
                check("network visual uses layer budgets 12, 20 and 5", {"12", "20", "5"} <= set(
                    graphic.locator("svg text").all_text_contents()))
                graphic.screenshot(path=str(args.out / "network-topic-desktop.png"))
                network.get_by_label("ورودی · d", exact=True).fill("3")
                check("network topic and Python capture changed architecture",
                      "16" in graphic.locator("svg text").all_text_contents() and
                      "d = 3" in network.locator(".lab-python code").text_content())
                network.locator(".lab-python summary").click()
                with page.expect_download() as downloaded:
                    network.get_by_role("button", name="دریافت فایل .py", exact=True).click()
                check("downloaded Python equals the current code", Path(downloaded.value.path()).read_text() ==
                      network.locator(".lab-python code").text_content())
                integer_ticks = network.locator(".pro-interactive-plot").evaluate("""canvas => {
                    const ctx = canvas.getContext('2d'), draw = ctx.fillText, ticks = [];
                    const height = canvas.getBoundingClientRect().height;
                    ctx.fillText = function(text, x, y, ...extra) {
                        if (Math.abs(y - (height - 21)) < 1) ticks.push(text);
                        return draw.call(this, text, x, y, ...extra);
                    };
                    canvas.closest('.pro-pane').querySelector('select').dispatchEvent(new Event('change'));
                    ctx.fillText = draw;
                    return ticks;
                }""")
                check("network input ticks are whole numbers", len(integer_ticks) == 5 and
                      all(tick.isdecimal() for tick in integer_ticks))
                network.locator(".lab-python summary").click()

            regression = page.locator("#lab-reg .pro-root")
            check("known linear regression output", regression.locator(".pro-metrics strong").all_inner_texts() == ["7", "0", "0"])
            softmax = page.locator("#real-digits .pro-equation + .pro-pop + .pro-metrics strong")
            check("three class softmax sums to one", abs(sum(map(float, softmax.all_inner_texts())) - 1) < 0.0002)
            inertia = regression.locator("canvas")
            before = inertia.evaluate("e => e.toDataURL()")
            regression.locator("input[type=range]").first.fill("5")
            check("editing regression updates results and sensitivity canvas", regression.locator(".pro-metrics strong").first.inner_text() == "16" and inertia.evaluate("e => e.toDataURL()") != before)
            regression.get_by_role("button", name="ثبت نتیجه", exact=True).click()
            with page.expect_download() as downloaded:
                regression.get_by_role("button", name="دریافت JSON", exact=True).click()
            saved = json.loads(Path(downloaded.value.path()).read_text())
            check("editable equation export", saved[0]["parameters"]["w"] == 5 and saved[0]["result"][0][1] == 16)

            plot = regression.locator(".pro-interactive-plot")
            chart = plot.locator("..")
            shape = chart.get_by_label("نمای نمودار", exact=True)
            zoom = chart.get_by_label("بزرگ‌نمایی محور افقی", exact=True)
            scale = chart.get_by_label("مقیاس عمودی", exact=True)
            renders = []
            for view in ("line", "points", "area"):
                shape.select_option(view)
                renders.append(plot.evaluate("canvas => canvas.toDataURL()"))
            check("line, points and area have different renderings", len(set(renders)) == 3)
            scale.select_option("symlog")
            check("symmetric log scale renders signed values", plot.evaluate("canvas => canvas.toDataURL()") != renders[-1])
            zoom.select_option("4")
            panning = chart.get_by_label("جابجایی افقی", exact=True)
            zoomed = plot.evaluate("canvas => canvas.toDataURL()")
            panning.fill("0")
            check("zoom enables pan and shifts the chart", panning.is_enabled() and plot.evaluate("canvas => canvas.toDataURL()") != zoomed)
            chart.get_by_role("button", name="بازنشانی نما", exact=True).click()
            check("reset restores scale, zoom and pan", zoom.input_value() == "1" and scale.input_value() == "linear" and panning.is_disabled())
            shape.select_option("line")
            plot.press("ArrowLeft")
            check("keyboard inspection gives a sampled numeric pair", "w = 4.9" in chart.locator(".pro-plot-readout").inner_text())
            plot.press("Escape")
            check("escape returns to the current numeric pair", "w = 5" in chart.locator(".pro-plot-readout").inner_text())

            cover = page.locator("#lab-mask .pro-equation").locator("..")
            cover.get_by_label("خروجی محور عمودی", exact=True).select_option("1")
            check("mask coverage is a chartable percentage", "25" in cover.locator(".pro-plot-readout").inner_text())

            digit = page.locator('#real-digits [data-studio="digits"]')
            check("trained digit studio enabled", digit.locator(".pro-warning").count() == 0)
            for key, side in (("optdigits", 32), ("mnist", 28)):
                digit.locator("select").first.select_option(key)
                canvas = digit.locator("canvas").first
                check(f"{key} native input dimensions", dimensions(canvas) == [side, side])
                sample_ms = []
                for index in (0, 19, 40, 120, 199):
                    ms = digit.locator('input[type="range"]').first.evaluate("""(input, index) => {
                      input.value = index;
                      const start = performance.now();
                      input.dispatchEvent(new Event("input"));
                      return performance.now() - start;
                    }""", index)
                    sample_ms.append(ms)
                    expected = page.evaluate("""([key, index]) => {
                      const s = PRO_MODELS[key].samples[index];
                      const max = Math.max(...s.logits);
                      return {pixels: s.pixels, label: s.label, cls: s.logits.indexOf(max),
                        probabilities: s.logits.map(v => 100 * Math.exp(v - max) /
                          s.logits.reduce((sum, w) => sum + Math.exp(w - max), 0))};
                    }""", [key, index])
                    values = digit.locator(".pro-metrics strong").all_inner_texts()
                    probabilities = digit.locator(".pro-grid").first.locator(".pro-bar span:last-child").all_inner_texts()
                    check(f"{key} {index} original pixels and label", red_pixels(canvas) == expected["pixels"] and int(values[1]) == expected["label"])
                    check(f"{key} {index} PyTorch argmax parity", int(values[2]) == expected["cls"])
                    check(f"{key} {index} PyTorch probabilities", len(probabilities) == 10 and all(abs(float(a) - b) < 0.01 for a, b in zip(probabilities, expected["probabilities"])))
                timings[f"{key}_inference_and_ui_median_ms"] = round(sorted(sample_ms)[len(sample_ms) // 2], 2)
                digit.get_by_role("button", name="قلم", exact=True).click()
                digit.get_by_role("button", name="بوم خالی", exact=True).click()
                check(f"{key} blank drawing canvas", not any(red_pixels(canvas)))
                canvas.click(position={"x": 20, "y": 20})
                check(f"{key} paint edits native pixels", sum(red_pixels(canvas)) == 255)
                digit.get_by_role("button", name="پاک‌کن", exact=True).click()
                canvas.click(position={"x": 20, "y": 20})
                check(f"{key} eraser edits native pixels", not any(red_pixels(canvas)))
                digit.get_by_role("button", name="نمونه اصلی", exact=True).click()
                with page.expect_download() as downloaded:
                    digit.get_by_role("button", name="PNG واقعی", exact=True).click()
                check(f"{key} PNG native dimensions", png_size(downloaded.value) == (side, side))

            mask = page.locator('#lab-mask [data-studio="mask"]')
            original, output = mask.locator("canvas").nth(0), mask.locator("canvas").nth(1)
            check("native Coins photo and mask", dimensions(original) == dimensions(output) == [384, 303])
            original.click(position={"x": 40, "y": 40})
            check("precise single pixel mask", sum(red_pixels(output)) == 255)
            with page.expect_download() as downloaded:
                mask.get_by_role("button", name="PNG ماسک اصلی", exact=True).click()
            check("mask PNG preserves native dimensions", png_size(downloaded.value) == (384, 303))
            mask.get_by_role("button", name="واگرد", exact=True).click()
            check("mask undo restores all pixels", not any(red_pixels(output)))
            mask.locator(".pro-matrix").last.locator("td").first.press("Enter")
            check("keyboard matrix cell edits mask", sum(red_pixels(output)) == 255)
            mask.get_by_role("button", name="واگرد", exact=True).click()
            check("undo also covers matrix edit", not any(red_pixels(output)))
            mask.get_by_role("button", name="ماسک آستانه‌ای", exact=True).click()
            check("threshold selects a nontrivial subset", 0 < sum(red_pixels(output)) < 255 * 384 * 303)

            pixel = page.locator('#real-pixel [data-studio="pixel"]')
            check("four registered channel matrices", pixel.locator(".pro-matrix table").count() == 4)
            check("pixel studio has original, channels, ROI and histogram", pixel.locator("canvas").count() == 7)
            pixel.locator(".pro-matrix td").first.click()
            check("matrix selection synchronized across channels", pixel.locator(".pro-matrix td.selected").count() == 4)
            from PIL import Image
            from io import BytesIO
            fixture = BytesIO()
            Image.new("RGB", (17, 11), color=(200, 50, 20)).save(fixture, format="PNG")
            pixel.locator('input[type="file"]').set_input_files({"name": "rgb.png", "mimeType": "image/png", "buffer": fixture.getvalue()})
            page.wait_for_function("document.querySelector('#real-pixel .pro canvas').width === 17")
            check("local upload retains resolution", dimensions(pixel.locator("canvas").first) == [17, 11])
            check("matrix values match BT.601", pixel.locator(".pro-matrix td.selected").all_inner_texts() == ["200", "50", "20", "91"])
            with page.expect_download() as downloaded:
                pixel.get_by_role("button", name="CSV کامل کانال‌ها", exact=True).click()
            with Path(downloaded.value.path()).open(newline="") as stream:
                rows = list(csv.DictReader(stream))
            check("complete CSV preserves all pixel coordinates and channels",
                  len(rows) == 17 * 11 and rows[-1] == {"x": "16", "y": "10", "R": "200", "G": "50", "B": "20", "Y": "91"})

            editor = pixel.locator("[data-rgb-editor]")
            fields = editor.locator('input[type="number"]')
            apply = editor.get_by_role("button", name="اعمال RGB", exact=True)
            undo_rgb = editor.get_by_role("button", name="واگرد RGB", exact=True)
            set_original = editor.get_by_role("button", name="رنگ اصلی پیکسل", exact=True)
            for field, value in zip(fields.all(), ("0", "120", "255")):
                field.fill(value)
            apply.click()
            check("RGB edit updates all four selected channel matrices",
                  pixel.locator(".pro-matrix td.selected").all_inner_texts() == ["0", "120", "255", "100"])
            with page.expect_download() as downloaded:
                pixel.get_by_role("button", name="CSV کامل کانال‌ها", exact=True).click()
            with Path(downloaded.value.path()).open(newline="") as stream:
                edited_rows = list(csv.DictReader(stream))
            check("only the chosen pixel is edited in the full CSV",
                  sum(a != b for a, b in zip(rows, edited_rows)) == 1
                  and edited_rows[5 * 17 + 8] == {"x":"8", "y":"5", "R":"0", "G":"120", "B":"255", "Y":"100"})
            with page.expect_download() as downloaded:
                pixel.get_by_role("button", name="PNG نمای فعلی", exact=True).click()
            with Image.open(downloaded.value.path()) as exported:
                check("PNG preserves dimensions and the edited RGB triplet",
                      exported.size == (17, 11) and exported.convert("RGB").getpixel((8, 5)) == (0, 120, 255))
            gain = pixel.get_by_label("ضریب روشنایی α", exact=True)
            gain.fill("0.5")
            check("adjustment is applied to edited source values",
                  pixel.locator(".pro-matrix td.selected").all_inner_texts()[:3] == ["0", "60", "128"])
            gain.fill("1")
            set_original.click()
            check("restore uses the source pixel", pixel.locator(".pro-matrix td.selected").all_inner_texts()[:3] == ["200", "50", "20"])
            undo_rgb.click()
            check("restore is undoable", pixel.locator(".pro-matrix td.selected").all_inner_texts()[:3] == ["0", "120", "255"])
            undo_rgb.click()
            check("undo recovers source and clears the edit history", fields.first.input_value() == "200" and undo_rgb.is_disabled())
            picker = editor.locator('input[type="color"]')
            picker.fill("#34aa65")
            apply.click()
            check("color picker and numeric fields are synchronized",
                  pixel.locator(".pro-matrix td.selected").all_inner_texts()[:3] == ["52", "170", "101"])
            fields.first.fill("256")
            apply.click()
            check("out-of-range RGB is rejected",
                  pixel.locator(".pro-matrix td.selected").all_inner_texts()[:3] == ["52", "170", "101"])
            set_original.click()

            hist = pixel.locator('canvas[aria-label="هیستوگرام RGB و شدت"]')
            hist_panel = hist.locator("..")
            hist_shape = hist_panel.get_by_label("نمای نمودار", exact=True)
            hist_shape.select_option("cdf")
            hist.press("ArrowLeft")
            check("cumulative histogram starts at zero for absent pixels",
                  "R = 0%" in hist_panel.locator(".pro-plot-readout").inner_text())
            hist.focus()
            for _ in range(2):
                hist.press("ArrowRight")
            blue = hist_panel.get_by_role("checkbox", name="B", exact=True)
            blue.uncheck()
            hist.press("ArrowRight")
            check("histogram channel toggles affect the displayed readings",
                  "B =" not in hist_panel.locator(".pro-plot-readout").inner_text())
            blue.check()

            if not args.preview:
                gallery = page.locator("#visual-gallery")
                sources = gallery.locator(".vg-photo")
                check("15 attributed source photographs", sources.count() == 15 and all(
                    tile.locator("small a").count() >= 1 for tile in sources.all()))
                check("five sets of processing comparisons", gallery.locator(".vg-comparison").count() == 5)
                check("11 diagrams link to a source or matching lab", gallery.locator(".vg-model").count() == 11 and all(
                    tile.locator("ol li").count() >= 3 and tile.locator("a").count() == 1
                    for tile in gallery.locator(".vg-model").all()))
                check("all gallery figures include alternative text", gallery.locator("figure img:not([alt]), figure img[alt='']").count() == 0)
                check("all gallery images decode from offline data", gallery.locator("figure img").evaluate_all("""async nodes =>
                    (await Promise.all(nodes.map(async img => {
                        img.loading = 'eager';
                        await img.decode();
                        return img.src.startsWith('data:image/') && img.naturalWidth > 0;
                    }))).every(Boolean)"""))
                for dataset, side in (("optdigits", 32), ("mnist", 28)):
                    tiles = gallery.locator(f'[data-dataset="{dataset}"]')
                    check(f"{dataset} gallery labels, predictions and native bitmap fidelity",
                          tiles.locator("figure").evaluate_all("""async (figures, [key, side]) => {
                              const canvas = document.createElement('canvas');
                              canvas.width = canvas.height = side;
                              const ctx = canvas.getContext('2d', {willReadFrequently:true});
                              const chosen = new Set();
                              let reviewed = 0, errors = 0;
                              for (const figure of figures) {
                                  const review = figure.hasAttribute('data-review');
                                  const isError = figure.hasAttribute('data-error');
                                  const index = Number(review ? figure.dataset.review : figure.dataset.digit);
                                  const sample = PRO_MODELS[key].samples[index];
                                  const prediction = sample.logits.indexOf(Math.max(...sample.logits));
                                  if (review) {
                                      reviewed++;
                                      if (isError) errors++;
                                  } else chosen.add(sample.label);
                                  if (isError !== (review && prediction !== sample.label)
                                      || Number(figure.dataset.label) !== sample.label
                                      || Number(figure.dataset.prediction) !== prediction) return false;
                                  const image = figure.querySelector('img');
                                  await image.decode();
                                  if (image.naturalWidth !== side || image.naturalHeight !== side) return false;
                                  ctx.drawImage(image, 0, 0);
                                  const pixels = ctx.getImageData(0, 0, side, side).data;
                                  if (!sample.pixels.every((value, i) => value === pixels[4*i])) return false;
                              }
                              return chosen.size === 10 && reviewed === 2 && errors >= 1;
                          }""", [dataset, side]))
                zoom = gallery.locator(".vg-photo button").first
                source = zoom.locator("img").get_attribute("src")
                zoom.press("Enter")
                dialog = gallery.get_by_role("dialog")
                check("image zoom shows the selected bitmap and caption",
                      dialog.is_visible() and dialog.locator("img").get_attribute("src") == source
                      and dialog.locator(".vg-dialog-caption").inner_text())
                page.keyboard.press("Escape")
                check("image zoom closes with escape and restores focus",
                      not dialog.is_visible() and zoom.evaluate("el => el === document.activeElement"))
                gallery.locator(".vg-nav").screenshot(path=str(args.out / "gallery-navigation.png"))
                check("all original lab controls expandable", page.locator(".pro-old").count() == 23)
                page.locator("#pyeditor").fill("from math import sqrt\nprint('offline:', sqrt(81))")
                start = perf_counter()
                page.locator("#runpy").click()
                page.wait_for_function("document.querySelector('#runpy').disabled === false", timeout=45000)
                timings["python_wall_ms"] = round((perf_counter() - start) * 1000)
                check("edited Python with standard-library import runs offline", page.locator("#pyout").inner_text() == "offline: 9.0")
                digit.locator("canvas").first.screenshot(path=str(args.out / "digit-desktop.png"))
                mask.locator("canvas").nth(1).screenshot(path=str(args.out / "mask-desktop.png"))

            for width in (390, 768, 1440):
                page.set_viewport_size({"width": width, "height": 844})
                check(f"no horizontal page overflow at {width}px", page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"))
            page.set_viewport_size({"width": 390, "height": 844})
            shape.select_option("line")
            ticks = plot.evaluate("""canvas => {
              const ctx = canvas.getContext('2d');
              const fillText = ctx.fillText;
              const ticks = [];
              ctx.fillText = function(text, x, y, maxWidth) {
                if (/^-?[0-9]/.test(String(text))) {
                  const size = ctx.measureText(text).width;
                  const left = this.textAlign === 'right' ? x - size : x - size / 2;
                  ticks.push([String(text), left, left + size]);
                }
                return maxWidth === undefined ? fillText.call(this, text, x, y) : fillText.call(this, text, x, y, maxWidth);
              };
              canvas.closest('.pro-pane').querySelector('select').dispatchEvent(new Event('change'));
              ctx.fillText = fillText;
              return {ticks, width: canvas.getBoundingClientRect().width, direction: ctx.direction};
            }""")
            check("signed axis ticks fit the mobile canvas in an RTL document",
                  ticks["direction"] == "ltr" and any(text.startswith("-") for text, _, _ in ticks["ticks"])
                  and all(left >= 0 and right <= ticks["width"] for _, left, right in ticks["ticks"]))
            plot.screenshot(path=str(args.out / "sensitivity-mobile.png"))
            if teaching:
                page.wait_for_function("""() => {
                    const svg = document.querySelector('#lab-network .topic-visual svg');
                    return svg.viewBox.baseVal.width < 300;
                }""")
                check("topic chart labels stay readable on mobile",
                      network.locator(".topic-visual svg text").first.bounding_box()["height"] >= 11)
                network.locator(".topic-visual").screenshot(path=str(args.out / "network-topic-mobile.png"))
            pixel.locator(".pro-matrix").first.screenshot(path=str(args.out / "channel-mobile.png"))
            check("zero HTTP requests with browser networking offline", not requests)
            check("zero JavaScript runtime errors", not errors)
            browser.close()
    finally:
        report = {"checks": checks, "errors": errors, "http_requests": requests, "timings_ms": timings}
        (args.out / "browser-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(checks)} browser checks passed; timings: {timings}")


if __name__ == "__main__":
    main()
