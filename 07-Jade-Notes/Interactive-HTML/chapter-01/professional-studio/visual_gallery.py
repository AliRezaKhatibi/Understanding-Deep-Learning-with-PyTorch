"""Generate the standalone visual gallery for the Chapter 01 course handout."""

import base64
import io
import re
from html import escape
from pathlib import Path

import numpy as np
from PIL import Image
from skimage import color, data, filters, restoration
from sklearn.cluster import KMeans
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
DATA_DOC = "https://scikit-image.org/docs/stable/api/skimage.data.html"
CC0 = "https://creativecommons.org/publicdomain/zero/1.0/"
CC4 = "https://creativecommons.org/licenses/by/4.0/"
CC3 = "https://creativecommons.org/licenses/by-sa/3.0/"
NASA = "https://www.nasa.gov/nasa-brand-center/images-and-media/"
START = "<!-- BEGIN CHAPTER 01 VISUAL GALLERY -->"
END = "<!-- END CHAPTER 01 VISUAL GALLERY -->"
CODE_START = "/* BEGIN CHAPTER 01 VISUAL GALLERY */"
CODE_END = "/* END CHAPTER 01 VISUAL GALLERY */"
BLOCKS = re.compile(
    "|".join(re.escape(start) + r".*?" + re.escape(end)
             for start, end in [(START, END), (CODE_START, CODE_END)]),
    flags=re.S,
)

# These are source-image rights, independent of the scikit-image code license.
PHOTOGRAPHS = [
    ("chelsea", "گربهٔ چلسی", "برای دسته‌بندی، کل تصویر می‌تواند یک برچسب داشته باشد. برای تشخیص، مختصات جعبه هم لازم است.", "Stefan van der Walt", "CC0", CC0),
    ("camera", "عکس سیاه‌وسفید دوربین", "یک کانال شدت ممکن است برای یافتن لبه کافی باشد. شکل‌های مشابه را در نواحی روشن و تیره مقایسه کن.", "Lav Varshney", "CC0", CC0),
    ("astronaut", "آیلین کالینز", "یک تصویر RGB را می‌توان از روی شکلِ سر و لباس دسته‌بندی کرد یا برای هر شیء یک جعبه پیش‌بینی کرد.", "NASA", "تصویر آموزشی NASA", NASA),
    ("rocket", "پرتاب فالکون ۹", "برچسب «موشک» محل آن را نمی‌گوید. جعبه و ماسک دو شکل متفاوت از خروجی مکانی هستند.", "SpaceX Photos", "مالکیت عمومی", ""),
    ("coffee", "فنجان قهوه", "از یک تصویر رنگی می‌توان کانال‌ها را جدا کرد یا بدون برچسب، رنگ‌های پرتکرار را گروه‌بندی کرد.", "Rachel Michetti", "CC0", CC0),
    ("coins", "سکه‌های پمپئی", "برای شمارش سکه‌ها باید نمونه‌های مجزا را تشخیص داد. یک ماسک دودوییِ کلی هویت هر سکه را ثبت نمی‌کند.", "Brooklyn Museum Collection", "بدون محدودیت شناخته‌شده طبق منبع", ""),
    ("cell", "تصویر فازی یک سلول", "نوارهای پس‌زمینه مشاهدهٔ مرز را دشوار می‌کنند. آیا یک آستانه برای کل تصویر کافی است؟", "Paul Müller, Mirjam Schürmann, Salvatore Girardo, Gheorghe Cojoc, Jochen Guck", "CC0", CC0),
    ("retina", "تصویر شبکیه", "رگ باریک مثال خوبی از تفاوت تشخیص کلی یک تصویر و تصمیم پیکسل‌به‌پیکسل است.", "Mikael Häggström / Wikimedia Commons", "CC0", CC0),
    ("microaneurysms", "برش کوچک از تصویر شبکیه", "مدل قطعه‌بندی باید گاهی ساختارهایی کوچک‌تر از بافت غالب تصویر را پیدا کند. برش از کانال سبز یک تصویر پایگاه HRF است.", "Andreas Maier / High-Resolution Fundus Image Database", "CC0", CC0),
    ("clock", "ساعت با تاری حرکت", "تاری ناشی از حرکت دوربین نمونه‌ای از تغییر شرایط تصویربرداری است. قبل از آموزش باید معلوم باشد آیا چنین داده‌ای در محیط استفاده دیده می‌شود.", "Stefan van der Walt", "مالکیت عمومی", ""),
    ("hubble_deep_field", "میدان ژرف هابل", "اجرای یک آشکارساز روی منابع کم‌نور و درخشان به پوشش مناسب هر دو گروه در ارزیابی نیاز دارد.", "NASA, ESA, G. Illingworth, D. Magee, and P. Oesch (University of California, Santa Cruz), R. Bouwens (Leiden University), and the HUDF09 Team", "CC BY 4.0", CC4),
    ("brick", "بافت آجر", "تناوب بافت را می‌توان با اندازه‌گیری لبه و جهت توصیف کرد.", "CC0Textures", "CC0", CC0),
    ("grass", "بافت چمن", "در بافت‌های پیچیده، یک پیکسل برای تعیین نوع بافت کافی نیست. ناحیه‌ای از پیکسل‌های همسایه را بررسی کن.", "linolafett / DeviantArt", "CC0", CC0),
    ("gravel", "بافت سنگ‌ریزه", "میانگین شدت به‌تنهایی چیدمان پیکسل‌ها را نشان نمی‌دهد. دو بافت می‌توانند میانگین مشابهی داشته باشند.", "CC0Textures", "CC0", CC0),
    ("text", "نوشتهٔ تصویری", "OCR یک توالی از کاراکترها تولید می‌کند. ترتیب خروجی به اندازهٔ تشخیص خود کاراکترها اهمیت دارد.", "Wikimedia Commons (Corner.png)", "مالکیت عمومی طبق منبع", ""),
]

MODELS = [
    ("رگرسیون خطی", "نظارت‌شده · خروجی عددی", ["ویژگی‌ها", "وزن و بایاس", "پیش‌بینی عدد"], "برای قد، قیمت یا فاصله یک مقدار پیوسته برمی‌گرداند.", "#lab-reg"),
    ("MLP ارقام این جزوه", "نظارت‌شده · طبقه‌بندی", ["پیکسل‌ها", "۶۴ نورون ReLU", "۳۲ نورون ReLU", "۱۰ لاجیت"], "ابعاد ورودی MNIST برابر ۷۸۴ و Optdigits برابر ۱۰۲۴ است. نمونه‌های آزمون بالا به همین مدل‌ها تعلق دارند.", "#real-digits"),
    ("CNN برای دسته‌بندی", "نظارت‌شده · طبقه‌بندی", ["تصویر", "کانولوشن و فعال‌سازی", "تجمیع مکانی", "امتیاز کلاس‌ها"], "کانولوشن در نواحی مختلف تصویر وزن مشترک دارد. خروجی نهایی می‌تواند یک برچسب برای کل تصویر باشد.", "#unit-03"),
    ("آشکارساز اشیا", "نظارت‌شده · خروجی ساختارمند", ["تصویر", "نقشهٔ ویژگی", "امتیاز کلاس + جعبه"], "مدل باید بگوید چه چیزی دیده و در کجای تصویر دیده است.", "#unit-04"),
    ("U-Net", "نظارت‌شده · قطعه‌بندی", ["تصویر", "رمزگذار", "رمزگشا", "ماسک پیکسلی"], "اتصال‌های میان‌بر، ویژگی‌های مراحل متناظر رمزگذار را به رمزگشا می‌رسانند تا اطلاعات مکانی حفظ شود.", "https://arxiv.org/abs/1505.04597"),
    ("رگرسیون عمق", "نظارت‌شده · خروجی متراکم", ["تصویر RGB", "ویژگی‌های صحنه", "یک مقدار برای هر پیکسل"], "نقشهٔ عمق مجموعه‌ای از برآوردهای عددی مکانی است. واحد و مقیاس به هدف آموزش وابسته‌اند.", "#lab-depth"),
    ("خودرمزگذار", "بازسازی · نمایش نهفته", ["ورودی", "رمزگذار", "بردار نهفته", "رمزگشا و بازسازی"], "زیان بازسازی مشاهدهٔ ورودی و خروجی را مقایسه می‌کند. نمایش نهفته می‌تواند بُعد کوچک‌تری داشته باشد.", "#unit-06"),
    ("خوشه‌بندی K-means", "بدون‌نظارت · گروه‌بندی", ["بردارهای ویژگی", "نزدیک‌ترین مرکز", "به‌روزرسانی مرکزها"], "این چرخه تا پایداری گروه‌ها یا رسیدن به حد تکرار ادامه دارد. عدد خوشه نامِ یک کلاس واقعی نیست.", "#lab-cluster"),
    ("مدل انتشار", "مولد · حذف نویز", ["نویز نمونه‌گیری‌شده", "چند گام حذف نویز آموخته‌شده", "نمونهٔ ساخته‌شده"], "در آموزش نویز به نمونه‌های واقعی اضافه می‌شود تا مدل وارون‌سازی مرحله‌ای را یاد بگیرد.", "https://arxiv.org/abs/2006.11239"),
    ("ترنسفورمر خودرگرسیو", "مولد · توالی", ["توکن‌های قبلی", "توجه علّی", "توزیع توکن بعدی"], "نمونه‌گیری یا انتخاب از توزیع، توکن بعدی را به دنباله اضافه می‌کند و فرایند تکرار می‌شود.", "#lab-token"),
    ("عامل تقویتی", "تقویتی · تصمیم‌گیری دنباله‌ای", ["مشاهدهٔ محیط", "سیاست و عمل", "پاداش و مشاهدهٔ بعدی"], "مشاهده و پاداش به عامل برمی‌گردند. هدف آموزش می‌تواند بیشینه کردن بازده تنزیل‌شده باشد.", "#lab-rl"),
]


def source_link(url, text):
    return f'<a href="{escape(url, quote=True)}">{escape(text)}</a>'


def photograph_source(name):
    if name == "hubble_deep_field":
        return "https://esahubble.org/images/heic1214a/"
    return DATA_DOC + "#skimage.data." + name


def thumbnail(array, size=640):
    image = Image.fromarray(array)
    image.thumbnail((size, size), Image.Resampling.LANCZOS)
    return image


def encoded(image, *, png=False):
    buffer = io.BytesIO()
    if png:
        image.save(buffer, "PNG", optimize=True)
        media = "png"
    else:
        image.save(buffer, "JPEG", quality=86, optimize=True)
        media = "jpeg"
    return f"data:image/{media};base64," + base64.b64encode(buffer.getvalue()).decode("ascii")


def photo(image, title, *, png=False):
    return (f'<img src="{encoded(image, png=png)}" width="{image.width}" height="{image.height}" '
            f'alt="{escape(title, quote=True)}" loading="lazy" decoding="async">')


def photo_figure(name, title, lesson, author, license_name, license_url):
    image = thumbnail(getattr(data, name)())
    rights = source_link(license_url, license_name) if license_url else escape(license_name)
    return (
        f'<figure class="vg-photo" data-source="{name}">{photo(image, title)}'
        f'<figcaption><strong>{escape(title)}</strong><p>{escape(lesson)}</p>'
        f'<small><bdi>{source_link(photograph_source(name), author)}</bdi> · {rights} · نمایش در اندازهٔ پیش‌نمایش</small>'
        '</figcaption></figure>'
    )


def prediction_of(sample):
    logits = np.asarray(sample["logits"], dtype=np.float64)
    prediction = int(np.argmax(logits))
    return prediction, 100 / np.exp(logits - logits[prediction]).sum()


def digit_tile(sample, side, index, *, review=False):
    array = np.asarray(sample["pixels"], dtype=np.uint8).reshape((side, side))
    label = sample["label"]
    prediction, confidence = prediction_of(sample)
    key = "data-review" if review else "data-digit"
    mistake = ' data-error=""' if review and label != prediction else ""
    reason = ("خطای مدل" if mistake else "پیش‌بینی درست با احتمال پایین‌تر") if review else ""
    return (
        f'<figure class="vg-digit" {key}="{index}" data-label="{label}" data-prediction="{prediction}"{mistake}>'
        f'{photo(Image.fromarray(array), f"نمونهٔ آزمون رقم {label}", png=True)}'
        f'<figcaption>برچسب <bdi>{label}</bdi> · پیش‌بینی <bdi>{prediction}</bdi>'
        f'<br><small>احتمال کلاس برتر <bdi>{confidence:.1f}%</bdi></small>'
        f'{f"<br><small>{reason}</small>" if reason else ""}</figcaption></figure>'
    )


def digits_gallery(models):
    if not models:
        return '<p>برای مشاهدهٔ نمونه‌های آزمون، جزوه را با فایل وزن‌ها و دادهٔ همراه بازسازی کنید.</p>'
    sources = (
        ("optdigits", "Optdigits · ۳۲ × ۳۲", source_link("https://doi.org/10.24432/C50P49", "E. Alpaydin, C. Kaynak / UCI") + " · " + source_link(CC4, "CC BY 4.0")),
        ("mnist", "MNIST · ۲۸ × ۲۸", source_link("https://keras.io/api/datasets/mnist/", "Yann LeCun, Corinna Cortes, Christopher J. C. Burges") + " · " + source_link(CC3, "CC BY-SA 3.0")),
    )
    result = []
    for key, title, credit in sources:
        model = models[key]
        labeled = {}
        for i, sample in enumerate(model["samples"]):
            labeled.setdefault(sample["label"], (i, sample))
        shown = {i for i, _ in labeled.values()}
        ranked = []
        for i, sample in enumerate(model["samples"]):
            if i not in shown:
                prediction, confidence = prediction_of(sample)
                ranked.append((prediction == sample["label"], confidence, i, sample))
        balanced = "".join(digit_tile(sample, model["side"], i) for _, (i, sample) in sorted(labeled.items()))
        challenging = "".join(
            digit_tile(sample, model["side"], i, review=True)
            for _, _, i, sample in sorted(ranked)[:2]
        )
        review = f'<p>دو نمونه برای بررسی بیشتر</p><div class="vg-digits">{challenging}</div>'
        result.append(f'<section class="vg-slab" data-dataset="{key}"><h4 dir="ltr">{title}</h4>'
                      f'<div class="vg-digits">{balanced}</div>{review}<p class="vg-source" dir="ltr">{credit}</p></section>')
    return "".join(result)


def comparison_card(title, text, views, credit):
    content = "".join(
        f'<figure>{photo(image, label, png=lossless)}<figcaption>{escape(label)}</figcaption></figure>'
        for label, image, lossless in views
    )
    return (f'<article class="vg-slab"><h4>{escape(title)}</h4><p>{escape(text)}</p>'
            f'<div class="vg-comparison">{content}</div><p class="vg-source">{credit}</p></article>')


def comparisons():
    coins = data.coins()
    threshold = filters.threshold_otsu(coins)
    mask = coins > threshold
    overlay = np.repeat(coins[..., None], 3, axis=2)
    overlay[mask] = (0.50 * overlay[mask] + 0.50 * np.array([53, 225, 153])).astype(np.uint8)
    coin_panels = [
        ("ورودی واقعی", Image.fromarray(coins), False),
        ("ماسک خودکار Otsu", Image.fromarray(mask.astype(np.uint8) * 255), True),
        ("هم‌پوشانی روی ورودی", Image.fromarray(overlay), False),
    ]
    coffee = np.asarray(thumbnail(data.coffee(), 360))
    source = Image.fromarray(coffee)
    h, w = coffee.shape[:2]
    region = np.zeros((h, w), dtype=bool)
    region[h * 42 // 100:h * 67 // 100, w * 46 // 100:w * 66 // 100] = True
    occluded = coffee.copy()
    occluded[region] = [30, 30, 30]
    reconstructed = restoration.inpaint_biharmonic(occluded / 255.0, region, channel_axis=-1)
    reconstructed = np.rint(np.clip(reconstructed * 255, 0, 255)).astype(np.uint8)
    mae = np.abs(reconstructed[region].astype(float) - coffee[region]).mean()
    restore_panels = [
        ("مرجع واقعی", source, False),
        ("حذف عمدی یک ناحیه", Image.fromarray(occluded), False),
        ("بازسازی کلاسیک", Image.fromarray(reconstructed), False),
    ]
    pixels = coffee.reshape(-1, 3)
    with threadpool_limits(limits=1):
        kmeans = KMeans(n_clusters=4, n_init=5, random_state=42).fit(pixels[::8])
        labels = kmeans.predict(pixels)
    colors = np.rint(kmeans.cluster_centers_).astype(np.uint8)
    quantized = colors[labels].reshape(coffee.shape)
    darker = np.rint((coffee / 255.0) ** 2.2 * 255).astype(np.uint8)
    channels = [("تصویر RGB", source, False)]
    for i, name in enumerate("RGB"):
        channels.append((f"شدت کانال {name}", Image.fromarray(coffee[:, :, i]), False))
    channels.append(("خاکستری با وزن‌دهی روشنایی", Image.fromarray(np.rint(color.rgb2gray(coffee) * 255).astype(np.uint8)), False))
    coins_credit = source_link(photograph_source("coins"), "Brooklyn Museum Collection") + " · بدون محدودیت شناخته‌شده طبق منبع"
    coffee_credit = source_link(photograph_source("coffee"), "Rachel Michetti") + " · " + source_link(CC0, "CC0") + " · نمونه‌های مشتق‌شده برای آموزش"
    return "".join((
        comparison_card("ورودی و کانال‌های رنگی", "در نماهای تک‌کاناله، شدت همان کانال به‌صورت خاکستری نمایش داده شده است. تصویر خاکستری ترکیب وزن‌دار کانال‌هاست.", channels, coffee_credit),
        comparison_card("قطعه‌بندی سکه‌ها با آستانه", f"آستانهٔ سراسری Otsu در این تصویر {threshold} است. ماسک خروجی یک روش کلاسیک است و پیکسل‌های روشنِ پس‌زمینه نیز ممکن است انتخاب شوند.", coin_panels, coins_credit),
        comparison_card("بازسازی بخش پوشانده‌شده", f"جای خالی با روش بی‌هارمونیک پر شده است. میانگین خطای مطلق در ناحیهٔ حذف‌شده و روی سه کانال برابر {mae:.1f} از ۲۵۵ است.", restore_panels, coffee_credit),
        comparison_card("گروه‌بندی رنگ بدون برچسب", "K-means در فضای RGB چهار مرکز رنگ را از همین عکس یاد گرفته است. هر پیکسل رنگ نزدیک‌ترین مرکز را می‌گیرد.", [("ورودی واقعی", source, False), ("بازنمایی با چهار مرکز رنگ", Image.fromarray(quantized), True)], coffee_credit),
        comparison_card("شبیه‌سازی تغییر روشنایی", "نمای تیره با تبدیل گامای ۲٫۲ از همان ورودی ساخته شده است. برای برآورد تعمیم به شب، تصاویر واقعی شب باید جداگانه ارزیابی شوند.", [("ورودی واقعی", source, False), ("نور کمتر · تبدیل آموزشی", Image.fromarray(darker), False)], coffee_credit),
    ))


def model_gallery():
    models = []
    for title, task, nodes, explanation, url in MODELS:
        flow = "".join(f'<li>{escape(text)}</li>' for text in nodes)
        label = "رفتن به فصل یا آزمایشگاه" if url.startswith("#") else "مقالهٔ مرجع"
        models.append(
            f'<article class="vg-slab vg-model"><h4>{escape(title)}</h4>'
            f'<p class="vg-category">{escape(task)}</p><ol class="vg-flow">{flow}</ol>'
            f'<p>{escape(explanation)}</p>{source_link(url, label)}</article>'
        )
    return "".join(models)


def gallery(models):
    photos = "".join(photo_figure(*item) for item in PHOTOGRAPHS)
    return (
        '<section class="chapter vg" id="visual-gallery" aria-labelledby="visual-gallery-title">'
        '<h2 id="visual-gallery-title">گالری تصویری فصل اول</h2>'
        '<p>ورودی، پاسخ و معماری را کنار هم ببینید. برای دیدن جزئیات، دکمهٔ بزرگ‌نمایی هر تصویر را بزنید.</p>'
        '<nav class="vg-nav" aria-label="بخش‌های گالری">'
        '<a href="#vg-photos">عکس‌ها</a><a href="#vg-digits">ارقام واقعی</a>'
        '<a href="#vg-outputs">ورودی و خروجی</a><a href="#vg-models">معماری‌ها</a></nav>'
        '<h3 id="vg-photos">عکس‌های واقعی از حوزه‌های مختلف</h3>'
        f'<div class="vg-grid">{photos}</div>'
        '<h3 id="vg-digits">دادهٔ آزمون و پیش‌بینی مدل</h3>'
        '<p>در هر مجموعه، از هر رقم یک نمونه آمده است. دو نمونهٔ جدا برای بررسی خطاها یا پیش‌بینی‌های درست با احتمال پایین‌تر آورده شده‌اند. '
        'این گزینش برای بررسی بصری است. دقت مدل از کل مجموعهٔ آزمون مستقل گزارش می‌شود.</p>'
        f'{digits_gallery(models)}'
        '<h3 id="vg-outputs">ورودی واقعی و نتیجهٔ پردازش</h3>'
        f'{comparisons()}'
        '<h3 id="vg-models">معماری‌ها و جریان‌های کاری</h3>'
        f'<p>شماتیک‌های آموزشی XVARNA بر پایهٔ مفاهیم مقدمهٔ {source_link("https://udlbook.github.io/udlbook/", "کتاب سیمون پرینس")}. '
        'همهٔ مسیرها نمای ساده‌شده‌اند. مدل MLP ارقام به وزن‌های آموزش‌دیدهٔ همین جزوه متصل است.</p>'
        f'<div class="vg-grid vg-models">{model_gallery()}</div>'
        '<aside class="vg-slab"><h4>تمرین مقایسه</h4>'
        '<ol><li>برای تصویر گربه، خروجی دسته‌بندی، جعبه و ماسک را با سه پاسخ جدا توصیف کنید.</li>'
        '<li>یک خطای ارقام را بررسی کنید. کدام بخش رقم می‌تواند آن را به کلاس دیگری شبیه کرده باشد؟</li>'
        '<li>مرز ماسک Otsu را با تصویر سکه‌ها مقایسه کنید. خطای مثبت کاذب را در یک ناحیه پیدا کنید.</li>'
        '<li>یک ویژگی پیشنهاد کنید که چمن و سنگ‌ریزه را حتی در صورت شباهت میانگین شدت جدا کند.</li></ol></aside>'
        '<dialog class="vg-dialog" aria-label="بزرگ‌نمایی تصویر"><button type="button" class="vg-close" aria-label="بستن بزرگ‌نمایی">×</button>'
        '<img alt=""><p class="vg-dialog-caption"></p></dialog></section>'
    )


def marked(content):
    return START + content + END


def integrate_gallery(html, models):
    original = BLOCKS.sub("", html)
    if not all(anchor in original for anchor in ("</main>", "</style>", "</script>")):
        raise ValueError("Chapter main, style or script element was not found")
    end_of_main = original.index("</main>")
    footer = original.rfind("<footer", 0, end_of_main)
    insertion = end_of_main if footer < 0 else footer
    html = original[:insertion] + marked(gallery(models)) + original[insertion:]
    refs = {
        "01": ("visual-gallery", "مرور تصویری فصل اول"),
        "03": ("vg-digits", "داده‌های آزمون و پیش‌بینی ارقام"),
        "04": ("vg-outputs", "نمونه‌های پیکسلی، ماسک و خروجی ساختارمند"),
        "05": ("vg-models", "جریان تولید تصویر و توکن"),
        "06": ("vg-outputs", "گروه‌بندی رنگ در یک عکس واقعی"),
        "07": ("vg-models", "شماتیک عامل و محیط"),
        "08": ("vg-digits", "نمونه‌های خطای مدل روی دادهٔ آزمون"),
    }
    for unit, (target, title) in refs.items():
        anchor = re.compile(r'(<section\b[^>]*id="unit-' + unit + r'"[^>]*>\s*<h2\b[^>]*>.*?</h2>)', re.S)
        link = marked(f'<p class="vg-context"><a href="#{target}">{title}</a></p>')
        html, count = anchor.subn(lambda match: match[0] + link, html, count=1)
        if count != 1:
            raise ValueError(f"Visual gallery could not find unit {unit}")
    css = CODE_START + (HERE / "visual-gallery.css").read_text(encoding="utf-8") + CODE_END
    js = CODE_START + (HERE / "visual-gallery.js").read_text(encoding="utf-8") + CODE_END
    html = html.replace("</style>", css + "</style>", 1)
    script_end = html.rindex("</script>")
    html = html[:script_end] + js + html[script_end:]
    assert BLOCKS.sub("", html) == original
    return html
