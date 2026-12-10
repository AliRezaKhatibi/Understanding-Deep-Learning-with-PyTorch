# فصل چهارم — شبکه‌های عصبی عمیق | آکادمی رویش AI

مدرس: علیرضا خطیبی · توسعه: XVARNA · نسخه 1.2.0 — بسته نهایی محلی برای ورود به مخزن

## محتوا و اجرا
`chapter-04.html` را در مرورگر مدرن باز کنید. محتوای اصلی، MathML، نمودارها، داده‌ها و رسانه‌ها در HTML جاسازی شده‌اند و به CDN وابسته نیستند. Pyodide اختیاری آنلاین است؛ PyTorch در محیط محلی یا Colab اجرا می‌شود. ۲۴ بخش آموزشی همراه ۲۴ تحلیل تکمیلی، ۵۲ آزمایشگاه، ۲۶ مثال حل‌شده، ۵۲ تمرین با راهنما و پاسخ، ۲۶ سؤال با بازخورد توضیحی، ۳۲ فلش‌کارت، ۸ GIF و دو نوت‌بوک. ربات سفید در محتوای فصل وجود ندارد.

## تغییرات 1.2.0
- استدلال‌های استقرایی، هندسه ماسک، رتبه، جبر ترکیب و خطای درون‌یابی در متن گسترش یافتند.
- ۲۰ تمرین متنوع و چندمرحله‌ای جایگزین ۲۰ تمرین مشابه شدند؛ بازخورد تشریحی آزمون افزوده شد.
- هشت آزمایشگاه تازه: سطح سه‌بعدی، ماتریس خطا، بودجه نزدیک، اختلاف زوجی بذرها، ژاکوبین، پیش‌تصویر دقیق، تحلیل ارقام اشتباه و گلوگاه رتبه. چند نمایش قدیمی نیز متمایز شدند.
- دو GIF اختصاصی جدید، هشت پیش‌نمایش آزمایشگاهی تازه، ۳۱ فرمول بلوکی بومی MathML. عبارت‌های کوتاه داخل متن و کد همچنان نوشتاری‌اند.
- آزمایش جدید: ۶۴→۳۲→۱۰ با ۲۴۱۰ پارامتر و ۶۴→۲۷→۱۷→۱۰ با ۲۴۱۱ پارامتر. اختلاف یک پارامتر؛ سه بذر ثابت، ۶۰ دوره، Adam تمام‌دسته، تقسیم ۱۰۷۷/۲۷۰/۴۵۰. یک دیتاست و یک تقسیم؛ نتیجه تعمیم عمومی یا اثبات اثر علّی عمق نیست.

## بازتولید
```bash
python -m pip install numpy matplotlib pillow scikit-learn torch nbformat nbclient ipykernel playwright beautifulsoup4
# Node.js and Chromium are also required for build/test
python chapter04_example.py
python chapter04_pytorch.py
python make_assets.py
python make_notebooks.py
python build.py
python test_browser.py
```

## اعتبارسنجی
- 450/450 کنترل Chromium روی همان HTML تزریق‌شده در محیط آفلاین موفق؛ همه ۵۲ آزمایشگاه، نقاط انتهایی اسلایدرها، reset، نمای بزرگ، SVG، آزمون، فلش‌کارت، موبایل، MathML، هشت GIF و بازتولید دقت ۴۵۰ نمونه در مرورگر. گزارش `test-results.json`.
- اسکریپت Python و نوت‌بوک مدرس اجرا شدند؛ نوت‌بوک دانشجو از نظر ساختاری معتبر و TODOهای آن عمدی است.
- نتیجه آزمون‌های تکمیلی چاپ CSS در `runtime-validation.json`؛ اجرای مستقیم فایل، پایداری reload، چاپ صفحه‌بندی‌شده، Pyodide آنلاین، Firefox/Safari و همه ترکیب‌های ممکن پارامترها تأیید نشده‌اند. ذخیره در آزمون تزریقی شبیه‌سازی شده است.
- پیش از انتشار عمومی، انتساب و شرایط منبع اصلی Digits و بررسی CI مخزن لازم است. این بسته هنوز در GitHub بارگذاری یا merge نشده است.

## منابع
Prince, Understanding Deep Learning, MIT Press 2023: https://udlbook.github.io/udlbook/ ؛ Telgarsky 2016: https://proceedings.mlr.press/v49/telgarsky16.html ؛ Digits: https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html ؛ UCI: https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits . شکل و متن ناشر بازتوزیع نشده‌اند.

## ورود به مخزن
ZIP کامل در `temp/` قرار داده شود. پس از بررسی manifest و CI، مسیر نهایی `07-Jade-Notes/Interactive-HTML/chapter-04/` است.

## Scientific/editorial revision (in progress)
Additions are in `editorial-additions.json` and applied by `build.py`. See `CONTENT_COVERAGE.md`. Previous runtime reports remain historical.
