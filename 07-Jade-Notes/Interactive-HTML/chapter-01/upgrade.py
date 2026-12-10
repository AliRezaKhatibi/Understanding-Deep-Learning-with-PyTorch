from pathlib import Path
from bs4 import BeautifulSoup
P=Path(__file__).parent
p=P/'chapter-01.html'; s=BeautifulSoup(p.read_text(),'html.parser')
for tag in s.find_all(string=True):
 if tag.parent.name in ('script','style'):continue
 old=str(tag);new=old.replace('توسعهٔ آموزشی · فراتر از جزوه اولیه','کاوش عمیق‌تر').replace('مثال حل‌شده از جزوه','مثال حل‌شده').replace('نسخه 1.0.0','نسخه 1.1.0');
 if 'این فصل بر پایه جزوه ۲۷ صفحه‌ای' in old:new='در این فصل، با مشاهده مثال‌های واقعی و آزمایش مستقیم مدل‌ها، از داده و نمایش عددی تا پیش‌بینی، تولید و تصمیم‌گیری پیش می‌رویم. مثال‌های مصنوعی برای فهم مفهوم و داده‌های واقعی برای تجربه عملی به‌کار می‌روند.'
 if new!=old:tag.replace_with(new)
# Remove source name chips from cover; retain bibliography and footer citation.
for chip in s.select('.hero .chip'):
 if 'Prince' in chip.text or 'Understanding Deep Learning' in chip.text:chip.decompose()
stat=s.select_one('.stats .stat strong');stat.string='۲۳';
intro=s.select_one('.intro');intro.append(BeautifulSoup('''<div class="roadmap"><a href="#unit-01"><b>01 · CONCEPT</b>فهم مسئله</a><a href="#real-iris"><b>02 · DATA</b>داده واقعی</a><a href="#real-digits"><b>03 · MODEL</b>مدل آموزش‌دیده</a><a href="#unit-14"><b>04 · REVIEW</b>ارزیابی و مرور</a></div>''','html.parser'))
def add(u,html):s.select_one('#unit-%02d'%u).append(BeautifulSoup(html,'html.parser'))
add(2,'<h3>کاربرد واقعی: اندازه‌گیری ویژگی‌های گل</h3><p>در دیتاست زنبق، هر سطر چهار اندازه واقعی و یک برچسب گونه دارد. رابطه میان دو ویژگی و جدایی گونه‌ها را در آزمایشگاه زیر بررسی کنید.</p><div id="real-iris"></div>')
add(3,'<h3>مطالعه موردی: خواندن رقم دست‌نویس</h3><p>این مثال از یک مجموعه داده واقعی استفاده می‌کند. مدل ساده‌ آموزش‌دیده را روی نمونه‌های آزمون ببینید و تفاوت پیش‌بینی درست و اشتباه را تحلیل کنید.</p><div id="real-digits"></div>')
add(4,'<h3>از تصویر واقعی تا آرایه عددی</h3><div id="real-pixel"></div><h3>تفاوت ماسک آموزشی و عکس واقعی</h3><div id="real-coins"></div>')
add(5,'<h3>ترمیم تصویر روی یک نمونه واقعی</h3><div id="real-restore"></div>')
add(8,'<h3>آزمون حساسیت به روشنایی</h3><div id="real-light"></div><p>تمرین: در آزمایشگاه ارقام، نویز را تغییر دهید و ارزیابی ۴۵۰ نمونه را تکرار کنید. دقت به دست آمده برای داده آزمون با نویز مصنوعی است و نشان‌دهنده عملکرد در تمام شرایط واقعی نیست.</p>')
add(11,'''<h3>منابع تصاویر و داده‌های عملی</h3><ul><li><a href="https://scikit-image.org/docs/stable/api/skimage.data.html">scikit-image sample data</a> — Coffee: Rachel Michetti (CC0)، Coins: Brooklyn Museum Collection (no known restrictions)، Rocket: SpaceX (public domain).</li><li><a href="https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html">Digits dataset</a> و <a href="https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html">Iris dataset</a> — scikit-learn / UCI.</li><li>GIFها از پردازش عددی تصاویر واقعی تهیه شده‌اند. هیچ ویدئو یا مدل مولد شخص ثالث در بسته بازتوزیع نشده است.</li></ul>''')
# Insert real photographic case illustration; source explicitly cited.
import re
real=(P/'real-data.js').read_text();import json
assets=json.loads(real[len('const REAL='):].strip().rstrip(';'))
add(1,f'''<figure class="case-photo"><img src="{assets['rocket']}" alt="عکس واقعی پرتاب موشک Falcon 9" loading="lazy"><figcaption><h3>تصویر واقعی، چند مسئله متفاوت</h3><p>برای عکس پرتاب، می‌توان نوع شیء را طبقه‌بندی کرد، موقعیت آن را پیدا کرد، یا ماسک پیکسلی ساخت. عکس به‌تنهایی نتیجه هیچ مدل هوش مصنوعی نیست؛ نوع خروجی را هدف مسئله تعیین می‌کند.</p><p class="source-note">عکس: SpaceX، Falcon 9 / DSCOVR، حوزه عمومی؛ مجموعه scikit-image.</p></figcaption></figure>''')
s.style.append('\n'+(P/'visual-upgrade.css').read_text());s.script.append('\n'+real+'\n'+(P/'real-labs.js').read_text());p.write_text(str(s),encoding='utf-8');print(p.stat().st_size)

# Presentation-only MathML patches; all original calculations remain unchanged.
def apply_math_format(html, base):
    import json, re
    patches = dict(json.loads((base / "math-format.json").read_text(encoding="utf-8")))
    cut = html.index("<script>")
    body, script = html[:cut], html[cut:]
    body = re.sub(r'(<(div|p)\b[^>]*class="formula"[^>]*>)([\s\S]*?)(</\2>)', lambda m: patches.get(m.group(0), m.group(0)), body)
    parts = re.split(r'(<(?:/?[\w:-]+)(?:\s[^<>]*?)?/?>)', body)
    protected = []
    for i, part in enumerate(parts):
        tag = re.match(r'^<(/?)([\w:-]+)', part)
        if tag:
            name = tag.group(2).lower()
            if tag.group(1):
                if name in protected:
                    protected.pop(len(protected) - 1 - protected[::-1].index(name))
            elif name in ("style", "math", "code", "pre", "svg", "script", "textarea", "option", "button", "title"):
                protected.append(name)
        elif not protected and part in patches:
            parts[i] = patches[part]
    return "".join(parts) + script

p.write_text(apply_math_format(p.read_text(encoding='utf-8'), P), encoding='utf-8')


# Additive editorial revision: keep the previously generated markup and scripts intact.
import re, json
editorial = json.loads((P / "editorial-additions.json").read_text(encoding="utf-8"))
current = p.read_text(encoding="utf-8")
for anchor, addition in editorial.items():
    pattern = r'(<section\b[^>]*id="' + re.escape(anchor) + r'"[^>]*>[\s\S]*?)(</section>)'
    current, count = re.subn(pattern, lambda m: m.group(1) + addition + m.group(2), current)
    if count != 1:
        raise ValueError(f"Expected one editorial anchor: {anchor}, got {count}")
p.write_text(current, encoding="utf-8")


# Additive chapter-01 laboratory enhancement; retain the standalone offline runtime.
css_extension = '\n/* BEGIN CHAPTER 01 LAB ENHANCEMENT */\n' + (P/'lab-enhancement.css').read_text(encoding='utf-8') + '\n/* END CHAPTER 01 LAB ENHANCEMENT */\n'
js_extension = '\n/* BEGIN CHAPTER 01 LAB ENHANCEMENT */\n' + (P/'lab-enhancement.js').read_text(encoding='utf-8') + '\n/* END CHAPTER 01 LAB ENHANCEMENT */\n'
current = p.read_text(encoding='utf-8')
assert current.count('</style>') == 1 and current.count('</script></body></html>') == 1
current = current.replace('</style>', css_extension + '</style>', 1).replace('</script></body></html>', js_extension + '</script></body></html>', 1)
p.write_text(current, encoding='utf-8')

# Bundle the professional studio when its trained model artifacts are available.
trained = P / "professional-studio" / "digit-models.json"
if trained.is_file():
    import subprocess
    import sys

    subprocess.run(
        [sys.executable, str(trained.with_name("build_studios.py")), "--chapter", str(p), "--out", str(p)],
        check=True,
    )
