"""Add the fully offline neural workshop to the published Chapter 01 HTML."""
import argparse
import hashlib
from html import escape
import json
from pathlib import Path
import re

from architectures import cards
from assets import build_assets

HERE = Path(__file__).resolve().parent
CHAPTER = HERE.parent
PAPER = 'CHAPTER 01 NEURAL WORKSHOP'
NOTEBOOK = 'chapter01_neural_workshop.ipynb'
CSS = ('workshop.css',)
JS = ('core.js','ui.js','notebook.js','labs.js','entry.js')
NEW_FILES = (NOTEBOOK, *(f'neural-workshop/{name}' for name in (
    'build.py','assets.py','architectures.py',*CSS,*JS,'test_workshop.py',
)))
MARKUP_OPEN = f'<!-- BEGIN {PAPER} -->'
MARKUP_CLOSE = f'<!-- END {PAPER} -->'
CODE_OPEN = f'/* BEGIN {PAPER} */'
CODE_CLOSE = f'/* END {PAPER} */'
MARKERS = re.compile('|'.join(re.escape(a)+r'.*?'+re.escape(b) for a,b in (
    (MARKUP_OPEN,MARKUP_CLOSE),(CODE_OPEN,CODE_CLOSE))), re.S)
RUNTIME = re.compile(r'\(\(\) => \{\n  const files = window\.CHAPTER01_PYODIDE;\n.*?\n\}\)\(\);\n', re.S)


def html_mark(content):
    return MARKUP_OPEN + content + MARKUP_CLOSE


def code_mark(content):
    return CODE_OPEN + '\n' + content + '\n' + CODE_CLOSE


def read(path):
    return path.read_text(encoding='utf-8')


def add_after(text, anchor, addition):
    match = re.search(anchor,text,re.S)
    if not match:
        raise ValueError(f'Chapter anchor missing: {anchor}')
    return text[:match.end()] + addition + text[match.end():]


def render_workshop(fashion_license):
    tabs = [('nw-labs','آزمایشگاه‌های شبکه'),('nw-architectures','اطلس معماری'),
            ('nw-dataset','نمونه‌های داده'),('nw-notebook','نوت‌بوک زنده')]
    nav = ''.join(f'<li><a href="#{key}">{label}</a></li>' for key,label in tabs)
    return f'''<section id="neural-workshop" class="chapter nw-workshop" aria-labelledby="nw-heading">
<h2 id="nw-heading">کارگاه نورون‌ها و معماری شبکه</h2>
<p>این کارگاه بخش تکمیلی فصل اول است. شبکه‌ها و آموزش آن‌ها در فصل‌های بعد به‌تفصیل بررسی می‌شوند. از یک نورون شروع کنید، خروجی یک شبکهٔ کوچک را پیش‌بینی کنید و بعد همان ایده‌ها را روی دادهٔ واقعی ببینید.</p>
<nav class="nw-nav" aria-label="بخش‌های کارگاه"><ul>{nav}</ul></nav>
<section id="nw-labs"><h3>هشت آزمایشگاه تعاملی</h3></section>
<section id="nw-architectures"><h3>اطلس معماری شبکه‌ها</h3>
<p>هر شکل اجزایی از شبکه را نشان می‌دهد که برای فهم جریان داده لازم‌اند. خط‌چین، مسیر میان‌بُر است. کارت‌ها منشأ مدل یا ماهیت آموزشی شکل را ذکر می‌کنند.</p>
<div class="nw-grid nw-arch-grid">{cards()}</div></section>
<section id="nw-dataset"><h3>گالری نمونه‌های دادهٔ واقعی</h3>
<p>نمونه‌ها را بر اساس منبع مرور کنید. PNGهای ارقام و پوشاک در اندازهٔ اصلی پیکسلی ذخیره شده‌اند و هنگام نمایش بزرگ‌نمایی می‌شوند. عکس‌ها و ریزنگاره‌ها با اندازهٔ پیش‌نمایش آمده‌اند. تصاویر آزمون برای مرور انتخاب شده‌اند و برای محاسبهٔ دقت از این گالری استفاده نمی‌شود.</p>
<details><summary>مجوز بازنشر Fashion-MNIST</summary><pre dir="ltr">{escape(fashion_license)}</pre></details>
</section>
<section id="nw-notebook" class="nw-notebook"><h3>نوت‌بوک زنده و قابل دانلود</h3>
<p>هر سلول را ویرایش و داخل صفحه اجرا کنید. اگر می‌خواهید همان تنظیمات آزمایشگاه را در پایتون آزمایش کنید، در بخش کد آن آزمایش روی «تمرین در نوت‌بوک» بزنید.</p></section>
</section>'''


def integrate_workshop(html, cache):
    base = MARKERS.sub('',html)
    runtime_src=read(CHAPTER/'professional-studio'/'offline-python.js')
    base, count=RUNTIME.subn(lambda _: runtime_src, base)
    if count!=1:
        raise ValueError(f'Expected an embedded offline Python runtime, found {count}')
    studio=CHAPTER/'professional-studio'
    models=json.loads(read(studio/'digit-models.json'))
    notebook=json.loads(read(CHAPTER/NOTEBOOK))
    assets, patches=build_assets(cache,models)
    fashion_license=read(CHAPTER.parent/'chapter-02'/'professional-studio'/'FASHION-MNIST-LICENSE.txt')
    result=add_after(base,r'<button id="theme">[^<]+</button>',html_mark('''
<select id="nw-palette" aria-label="رنگ‌بندی جزوه">
<option value="jade">یشمی اصلی</option><option value="ocean">اقیانوسی</option>
<option value="sand">کاغذی</option><option value="violet">بنفش شب</option>
<option value="contrast">کنتراست بالا</option>
</select>'''))
    result=add_after(base,r'<button id="theme">[^<]+</button>',html_mark('''
<select id="nw-palette" aria-label="رنگ‌بندی جزوه">
<option value="jade">یشمی اصلی</option><option value="ocean">اقیانوسی</option>
<option value="sand">کاغذی</option><option value="violet">بنفش شب</option>
<option value="contrast">کنتراست بالا</option>
</select>'''))
    result=add_after(result,
        r'<section\b[^>]*id="unit-02"[^>]*>\s*<h2\b[^>]*>.*?</h2>'
        r'<!-- BEGIN CHAPTER 01 TEACHING VISUALS -->.*?<!-- END CHAPTER 01 TEACHING VISUALS -->',
        html_mark('<p class="nw-nav"><a href="#neural-workshop">رفتن به کارگاه نورون‌ها، معماری و نوت‌بوک زنده</a></p>'))
    gallery=result.index('<!-- BEGIN CHAPTER 01 VISUAL GALLERY --><section')
    result=result[:gallery]+html_mark(render_workshop(fashion_license))+result[gallery:]
    css=code_mark('\n'.join(read(HERE/name) for name in CSS))
    result=result.replace('</style>',css+'</style>',1)
    payload=json.dumps({'notebook':notebook,'assets':assets,'patches':patches},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    js=code_mark('window.NW_DATA='+payload+';\n'+'\n'.join(read(HERE/name) for name in JS))
    pos=result.rindex('</script>')
    result=result[:pos]+js+result[pos:]
    assert MARKERS.sub('',result)==base
    return result, len(assets)


def update_manifest():
    path=CHAPTER/'manifest.json'
    manifest=json.loads(read(path))
    manifest['version']='1.5.0'
    files={item['path']:item for item in manifest['files']}
    for name in NEW_FILES:
        files.setdefault(name,{'path':name})
    for name,entry in files.items():
        data=(CHAPTER/name).read_bytes()
        entry.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    manifest['files']=list(files.values())
    path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fashion-cache',type=Path,default=HERE/'.fashion-cache')
    args=parser.parse_args()
    html=CHAPTER/'chapter-01.html'
    result,count=integrate_workshop(read(html),args.fashion_cache)
    html.write_text(result,encoding='utf-8')
    update_manifest()
    print(f'{html.stat().st_size} bytes and {count} credited dataset previews')


if __name__=='__main__':
    main()
