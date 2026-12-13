"""Add the Chapter 01 visual classroom to the standalone HTML idempotently."""
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
CHAPTER = HERE.parent
NAME = 'CHAPTER 01 VISUAL CLASSROOM'
NOTEBOOK = 'chapter01_visual_classroom.ipynb'
JS = ('viewer.js','examples.js','digits.js','activities.js','classroom.js')
SOURCES = (NOTEBOOK, *(f'visual-classroom/{path}' for path in
                       ('build.py','create_notebook.py','classroom.css',*JS,'test_classroom.py')))
HTML_START, HTML_END = (f'<!-- {verb} {NAME} -->' for verb in ('BEGIN','END'))
CODE_START, CODE_END = (f'/* {verb} {NAME} */' for verb in ('BEGIN','END'))
MARKERS = re.compile('|'.join(re.escape(a)+r'.*?'+re.escape(b) for a,b in (
    (HTML_START,HTML_END),(CODE_START,CODE_END))),re.S)
EXAMPLES = re.compile(
    r'<blockquote\b[^>]*>\s*<p><strong>مثال حل‌شدهٔ\s+(\d+).*?</blockquote>',re.S
)
BOOK = '''<div id="vc-book" class="vc-intro">
<h3>منبع اصلی و مخزن‌ها</h3>
<p>مبنای علمی این فصل، فصل اول <cite lang="en" dir="ltr">Understanding Deep Learning</cite> نوشتهٔ Simon J. D. Prince است. شکل‌های این جزوه و کارگاه‌های تکمیلی برای دورهٔ آکادمی رویش AI تهیه شده‌اند.</p>
<div class="vc-nav"><a href="https://udlbook.github.io/udlbook/">وب‌سایت رسمی کتاب و فایل‌های همراه</a>
<a href="https://github.com/udlbook/udlbook">مخزن رسمی کتاب در گیت‌هاب</a>
<a href="https://mitpress.mit.edu/9780262048644/understanding-deep-learning/">صفحهٔ کتاب در MIT Press</a>
<a href="https://github.com/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch">مخزن اصلی همین جزوه</a>
<a href="#vc-classroom">کلاس تصویری فصل اول</a></div>
</div>'''
CLASSROOM = '''<section class="chapter vc-classroom" id="vc-classroom" aria-labelledby="vc-title">
<h2 id="vc-title">کلاس تصویری فصل اول</h2>
<p class="vc-intro">برای تدریس یک شکل، گزینهٔ نمای بزرگ را باز کنید. می‌توانید اندازه، رنگ تأکید، شبکهٔ راهنما و نشانه‌های روی شکل را تغییر دهید. کنترل‌های علمی هر شکل در آزمایشگاه یا مثال کنارش هستند.</p>
<nav class="vc-nav" aria-label="بخش‌های کلاس تصویری">
<a href="#vc-digit">از پیکسل تا تصمیم</a><a href="#vc-predict">پیش‌بینی و آزمایش</a><a href="#vc-errors">گالری خطاها</a>
<a href="#vc-atlas">اطلس مقایسه‌ای</a><a href="#vc-two-level">نوت‌بوک دو سطحی</a><a href="#vc-index">فهرست شکل‌ها</a><a href="#vc-book">منبع اصلی</a>
</nav>
<section id="vc-digit" class="vc-card"><h3>یک رقم، از پیکسل تا تصمیم</h3>
<p>یک نمونهٔ آزمون واقعی انتخاب کنید، بخشی از آن را بپوشانید و ببینید اثر تغییر از پیکسل ورودی تا فعال‌سازی لایه‌ها و امتیاز کلاس‌ها چگونه پیش می‌رود. وزن‌های مدل ثابت‌اند. برای <a href="#vc-errors">دیدن نمونه‌های خطا</a> به گالری بعد بروید.</p>
</section>
<section id="vc-predict" class="vc-card"><h3>پیش‌بینی کن، اجرا کن، توضیح بده</h3>
<p>ابتدا پاسخ مورد انتظار را ثبت کنید. سامانه سپس تنظیمات مشخص تمرین را روی آزمایشگاه اصلی اعمال می‌کند و دو نتیجهٔ واقعی را کنار هم نشان می‌دهد.</p>
</section>
<section id="vc-errors" class="vc-card"><h3>گالری پیش‌بینی‌های درست و خطاهای واقعی</h3>
<p>برچسب آزمون، پیش‌بینی و سه احتمال برتر از نمونه‌های قابل مرور همین مدل‌ها گرفته شده‌اند. از فیلتر اطمینان بالا برای یافتن مواردی استفاده کنید که امتیاز مدل بالا بوده ولی برچسب را اشتباه گفته است. تعدادهای این گالری آمار کل مجموعهٔ آزمون نیستند.</p>
</section>
<section id="vc-atlas" class="vc-card"><h3>اطلس مقایسه‌ای ابعاد لایه‌ها</h3>
<p>با یک کلیک، ورودی، بازنمایی میانی یا خروجی را برای هر معماری بررسی کنید. ابعاد را با <a href="#nw-architecture">شمارش پارامتر</a> و <a href="#nw-architectures">دیاگرام‌های معماری کارگاه</a> مقایسه کنید.</p>
</section>
<section id="vc-two-level" class="vc-card vc-split"><h3>نوت‌بوک دو سطحی</h3>
<p>تمرین مقدماتی یک نمونهٔ آماده و خروجی آغازین دارد. در تمرین کاوش، پارامترها، یک ماتریس پیکسلی دلخواه یا نتایج یک نمونهٔ واقعی را جایگزین کنید. هر سلول با پایتون استاندارد آفلاین اجرا می‌شود.</p>
</section>
<details id="vc-index" class="vc-index"><summary>فهرست شکل‌های متن و مثال‌ها</summary><ol></ol></details>
</section>'''


def read(path):
    return path.read_text(encoding='utf-8')


def mark(html):
    return HTML_START+html+HTML_END


def block(code):
    return CODE_START+'\n'+code+'\n'+CODE_END


def integrate(raw):
    base = MARKERS.sub('',raw)
    before, rest = base.split('</main>',1)
    idx=before.index('<section class="chapter" data-unit="" id="unit-01">')
    before=before[:idx]+mark(BOOK)+before[idx:]
    numbers=[]
    def add_example(match):
        i=int(match[1])
        numbers.append(i)
        return match[0]+mark(f'<figure class="vc-example vc-illustration" id="fig-ex-{i:02}" data-example="{i}"><h4>شکل نمونهٔ {i}</h4></figure>')
    before=EXAMPLES.sub(add_example,before)
    if numbers!=list(range(1,20)):
        raise ValueError(f'Unexpected solved examples: {numbers}')
    idx=before.index('<!-- BEGIN CHAPTER 01 NEURAL WORKSHOP --><section')
    before=before[:idx]+mark(CLASSROOM)+before[idx:]
    html=before+'</main>'+rest
    style=block(read(HERE/'classroom.css'))
    html=html.replace('</style>',style+'</style>',1)
    note=json.loads(read(CHAPTER/NOTEBOOK))
    payload=json.dumps({'notebook':note},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    js=block('window.VC_DATA='+payload+';\n'+'\n'.join(read(HERE/src) for src in JS))
    pos=html.rindex('</script>')
    html=html[:pos]+js+html[pos:]
    assert MARKERS.sub('',html)==base
    return html


def update_manifest():
    path=CHAPTER/'manifest.json'
    manifest=json.loads(read(path))
    manifest['version']='1.6.0'
    files={item['path']:item for item in manifest['files']}
    for name in SOURCES:
        files.setdefault(name,{'path':name})
    for name,entry in files.items():
        data=(CHAPTER/name).read_bytes()
        entry.update(bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    manifest['files']=list(files.values())
    path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


if __name__ == '__main__':
    path=CHAPTER/'chapter-01.html'
    path.write_text(integrate(read(path)),encoding='utf-8')
    update_manifest()
    print(f'{path.stat().st_size} bytes')
