# فصل سوم — شبکه‌های عصبی کم‌عمق | آکادمی رویش AI

مدرس: علیرضا خطیبی · توسعه: XVARNA · نسخه 1.1.0

## استفاده
- `chapter-03.html` را در مرورگر مدرن باز کنید؛ CSS، JavaScript، داده‌ها و GIFها در فایل جاسازی شده‌اند و آزمایشگاه‌ها آفلاین کار می‌کنند. اجرای اختیاری Python در مرورگر به اینترنت و Pyodide نیاز دارد.
- ۲۰ بخش، ۳۲ آزمایشگاه، ۱۸ مثال، ۴۰ تمرین با راهنما/پاسخ، ۲۰ سؤال آزمون، ۲۲ فلش‌کارت و ۴ GIF.
- دو نوت‌بوک مدرس و دانشجو و دو اسکریپت مستقل Python/PyTorch در بسته موجودند.

## بازتولید
1. نصب وابستگی‌ها: `pip install numpy matplotlib pillow scikit-learn torch nbformat playwright` و نصب Chromium.
2. `python make_assets.py` برای آموزش مدل‌های scikit-learn و بازسازی داده و GIFها.
3. `python chapter03_example.py` و `python chapter03_pytorch.py` برای بررسی محاسبات و آموزش جداگانه PyTorch روی CPU.
4. `python build.py` برای ساخت HTML مستقل.
5. `python test_browser.py` برای آزمون Chromium (مسیر Chromium در اسکریپت مشخص شده است).

## اعتبارسنجی و محدودیت‌ها
- ۱۸۵/۱۸۵ کنترل تعریف‌شده Chromium در سند تزریق‌شده موفق؛ کنترل‌های منفرد، بازنشانی، پخش، خروجی SVG، تطبیق پیش‌بینی‌های مستقل مرورگر، رابط موبایل، آزمون و فلش‌کارت. همه ترکیب‌های ممکن پارامترها آزموده نشده‌اند.
- URL واقعی، ماندگاری بعد از reload، چاپ و Pyodide آنلاین هنوز بررسی کامل نشده‌اند. نسخه دانشجو دارای TODO عمدی است؛ نوت‌بوک‌ها از نظر ساختار معتبرند، اسکریپت‌های متناظر اجرا شده‌اند.
- شبکه‌های scikit-learn و PyTorch مستقل آموزش داده شده‌اند؛ آزمون ثابت طبقه‌بندی‌شده با seed 42. نتیجه Iris با دو ویژگی و تنظیم ثابت متوسط است؛ بر اساس آزمون تنظیم مجدد نشده است. نتایج یک بذر را نباید به کارایی عمومی تعمیم داد.
- شکل‌ها و GIFها تألیف/تولید مستقل‌اند؛ ویدئوهای بیرونی فقط پیوند دارند. داده‌ها از مجموعه نصب‌شده scikit-learn استخراج شده‌اند؛ حقوق و انتساب منبع اصلی داده پیش از بازنشر عمومی بررسی شود. متن کتاب بازنشر نشده است.
- `real-data-report.json`، `pytorch-results.json` و `test-results.json` نتایج ثبت‌شده هستند. `manifest.json` هش فایل‌ها را ثبت می‌کند.

## Scientific/editorial revision (in progress)
Additions are in `editorial-additions.json` and applied by `build.py`. See `CONTENT_COVERAGE.md`. Previous runtime reports remain historical.

## Professional offline studio

Open the final single-file `chapter-03.html` in a modern Chromium browser. The original 20 sections, 32 labs, 40 exercises, 20 quiz items and four GIFs remain available. The standard-library Python editor now runs offline, including the original workshop editor. PyTorch runs in the existing local scripts and notebooks.

- Edit four ReLU units and observe their hinge locations, active-set changes and piecewise slope. The approximation view uses a constructive linear spline and exposes the maximum error on the plotted grid.
- On Iris, compare a linear classifier with a six-unit, one-hidden-layer ReLU classifier. The plot separates activation boundaries, activation patterns and decision classes. Feature normalization uses the training set only. Train, validation and test each have their own displayed results.
- On Fashion-MNIST, compare hidden widths 16 and 64 by validation accuracy, then run the selected network on the official 10,000 held-out images. Each candidate has one hidden layer. The full MNIST and Optdigits test sets reuse the trained Chapter 1 models as companion examples. Images are stored at their native resolution. The worker evaluates every sample without depending on a server.
- Six photographs, two silent instructional videos with written explanations, editable RGB/masks, an offline Python exercise and an exit problem complement the existing lessons.

To build the studio from the repository version, install NumPy, scikit-learn, scikit-image, Pillow, Matplotlib, FFmpeg with VP9, and Playwright Chromium. Run `python professional-studio/build_chapter03.py` from this directory. It uses the pinned test archives and runtime sources documented by Chapters 1 and 2. Run `python professional-studio/test_studio.py --out /tmp/chapter-03-browser` for offline checks. See `professional-studio/results.json` for measured study results and the exact HTML hash.
