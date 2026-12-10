"""Assemble the Chapter 02 offline edition around the original lesson bytes."""
import argparse
import base64
import hashlib
import json
import re
import sys
from html import escape
from pathlib import Path

from datasets import CH1, CHAPTER, FASHION_SOURCE, build_data
from video import make_videos

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(CH1))
from offline_python import runtime_payload
from visual_gallery import PHOTOGRAPHS, photo_figure

HTML_START = "<!-- BEGIN CHAPTER 02 PROFESSIONAL STUDIO -->"
HTML_END = "<!-- END CHAPTER 02 PROFESSIONAL STUDIO -->"
CODE_START = "/* BEGIN CHAPTER 02 PROFESSIONAL STUDIO */"
CODE_END = "/* END CHAPTER 02 PROFESSIONAL STUDIO */"
BLOCKS = re.compile("|".join(
    re.escape(start) + r"[\s\S]*?" + re.escape(end)
    for start, end in ((HTML_START, HTML_END), (CODE_START, CODE_END))
))


def encode(data):
    return base64.b64encode(data).decode("ascii")


def json_text(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def read(path):
    return path.read_text(encoding="utf-8")


def video_panels():
    return """
      <div class="pro-grid">
        <article class="ch2-video"><h4>۱. از خط اولیه تا برازش</h4>
          <p>خط مدل، پس از هر گام، با دادهٔ آموزش به‌روزرسانی می‌شود. داده‌های آبی در به‌روزرسانی نقشی ندارند.</p>
          <button type="button" data-ch2-video="ch2-video-fit">پخش ویدئوی برازش</button></article>
        <article class="ch2-video"><h4>۲. ارزیابی پس از ثابت کردن مدل</h4>
          <p>فاصلهٔ عمودی نقاط آبی از خط، باقیماندهٔ نمونهٔ آزمون است. این خطا فقط پس از برازش محاسبه می‌شود.</p>
          <button type="button" data-ch2-video="ch2-video-evaluate">پخش ویدئوی ارزیابی</button></article>
      </div>
    """


def gallery(license_text):
    selected = {"chelsea", "coffee", "coins", "cell", "grass", "rocket", "hubble_deep_field", "text"}
    cards = "".join(photo_figure(*row) for row in PHOTOGRAPHS if row[0] in selected)
    return f"""
<section class="intro vg" id="visual-gallery">
  <h2>گالری داده‌های واقعی و ویدئوهای آموزشی</h2>
  <p>با بزرگ‌نمایی هر عکس، مشخص کنید ورودی، هدف و شکل خروجی مناسب چیست. تصاویر اصلی دیتاست‌های ارقام و پوشاک در <a href="#ch2-benchmark">استودیوی طبقه‌بندی</a> بررسی می‌شوند.</p>
  {video_panels().strip()}
  <div class="vg-grid">{cards}</div>
  <details class="ch2-disclosure"><summary>مجوز Fashion-MNIST</summary><pre dir="ltr">{escape(license_text)}</pre></details>
  <dialog class="vg-dialog" aria-label="بزرگ‌نمایی تصویر"><button type="button" class="vg-close" aria-label="بستن">×</button><img alt=""><p class="vg-dialog-caption"></p></dialog>
</section>"""


def payload_tags(binaries, videos):
    blocks = []
    for key, binary in binaries.items():
        values = "|".join(binary[field] for field in ("pixels", "labels", "prediction"))
        blocks.append(f'<script type="application/octet-stream" id="ch2-data-{key}">{values}</script>')
    for key, video in zip(("fit", "evaluate"), videos):
        blocks.append(f'<script type="application/octet-stream" id="ch2-video-{key}">{encode(video.read_bytes())}</script>')
    return "".join(blocks)


def assemble(existing, runtime_cache, fashion_cache, video_dir):
    original = BLOCKS.sub("", existing)
    (models, results, layers, binaries), regression = build_data(fashion_cache)
    videos = make_videos(video_dir, regression)
    metadata = {"results": results, "regression": regression, "layers": layers}
    from skimage import data
    from PIL import Image
    import io
    images = {}
    for name in ("coffee", "coins"):
        target = io.BytesIO()
        Image.fromarray(getattr(data, name)()).save(target, "PNG", optimize=True)
        images[name.title()] = "data:image/png;base64," + encode(target.getvalue())
    css = "".join(read(path) for path in (CH1/"studio.css", CH1/"visual-gallery.css", HERE/"studio.css"))
    # Reuse Chapter 1 renderers without registering its chapter-specific mount points.
    shared_studio = read(CH1 / "studio.js")
    start = shared_studio.index("function init(){for(let [id,c]")
    shared_studio = shared_studio[:start] + read(HERE/"studio.js") + "\n})();\n"
    shared_python = read(CH1/"offline-python.js")
    python = shared_python.replace("#pyout", "#ch2-pyout")
    old_python = shared_python.replace("#runpy", "#runpython").replace("#pyeditor", "#pycode")
    old_python = chr(10).join(
        '    button.textContent = "اجرای Python آفلاین";' if "note.textContent" in line else line
        for line in old_python.splitlines()
        if "const note =" not in line
    ) + chr(10)
    if old_python == shared_python or "note.textContent" in old_python:
        raise ValueError("Offline Python binding changed upstream")
    license_text = read(HERE/"FASHION-MNIST-LICENSE.txt")
    js = ("window.PRO_ASSETS={images:" + json_text(images) + "};\n"
          "window.PRO_MODELS=" + json_text(models) + ";\n"
          "window.CHAPTER02_DATA=" + json_text(metadata) + ";\n"
          + runtime_payload(runtime_cache) + python + old_python + shared_studio + read(CH1/"visual-gallery.js"))
    nav = read(HERE/"studio.html")
    lessons = read(HERE/"extension.html") + gallery(license_text)
    html = original.replace("</style>", CODE_START+css+CODE_END+"</style>", 1)
    html = html.replace('<section class="chapter" id="unit-01"', HTML_START+nav+HTML_END+'<section class="chapter" id="unit-01"', 1)
    html = html.replace("</script></body></html>", CODE_START+js+CODE_END+"</script>"+HTML_START+payload_tags(binaries, videos)+HTML_END+"</body></html>", 1)
    html = html.replace("<footer style=", HTML_START+lessons+HTML_END+"<footer style=", 1)
    if BLOCKS.sub("", html) != original or "id=\"ch2-study\"" not in html:
        raise ValueError("The published baseline changed or the new block has no insertion point")
    if not 30_000_000 < len(html.encode()) < 100_000_000:
        raise ValueError(f"Unexpected standalone HTML size: {len(html.encode())}")
    return html, {
        "regression": regression["multivariate"]["report"],
        "benchmark": {key: {k:value for k,value in record.items() if k != "gallery"} for key,record in results.items()},
        "source": {"fashion_mnist": FASHION_SOURCE, "digit_models": "chapter-01/professional-studio/digit-models.json"},
        "embedded_video_bytes": {p.name:p.stat().st_size for p in videos},
    }


def manifest():
    path = CHAPTER/"manifest.json"
    previous = json.loads(read(path))
    paths = set(previous) | {"professional-studio/" + p.name for p in HERE.iterdir() if p.is_file()}
    entries = {}
    for name in sorted(paths):
        data = (CHAPTER/name).read_bytes()
        entries[name] = {"bytes":len(data), "sha256":hashlib.sha256(data).hexdigest()}
    path.write_text(json.dumps(entries,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pyodide-cache", type=Path, default=Path.home()/".cache"/"chapter01-pyodide")
    parser.add_argument("--fashion-cache", type=Path, default=Path.home()/".cache"/"chapter02-fashion")
    parser.add_argument("--video-dir", type=Path, default=Path.home()/".cache"/"chapter02-videos")
    args = parser.parse_args()
    html = CHAPTER/"chapter-02.html"
    result, report = assemble(read(html),args.pyodide_cache,args.fashion_cache,args.video_dir)
    html.write_text(result,encoding="utf-8")
    report["html"] = {"bytes":html.stat().st_size,"sha256":hashlib.sha256(html.read_bytes()).hexdigest()}
    (HERE/"results.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    manifest()
    print(json.dumps(report["html"]))


if __name__ == "__main__":
    main()
