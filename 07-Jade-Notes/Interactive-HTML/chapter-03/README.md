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
