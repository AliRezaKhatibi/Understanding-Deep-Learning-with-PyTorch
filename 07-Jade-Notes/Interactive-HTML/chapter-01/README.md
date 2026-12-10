# آکادمی رویش AI — فصل اول کتاب تعاملی یادگیری عمیق

مدرس: علیرضا خطیبی | طراحی و توسعه: XVARNA | نسخه 1.1.0

## اجرا
`chapter-01.html` را در Chrome/Edge/Firefox جدید باز کنید. محتوای علمی، ۲۳ آزمایشگاه، GIFها، تصاویر، MathML، آزمون و نمودارها بدون CDN کار می‌کنند. فقط Python مرورگری با Pyodide و لینک‌های خارجی به اینترنت نیاز دارند. PyTorch در محیط محلی یا Colab اجرا می‌شود. در برخی مرورگرها ذخیره‌سازی محلی فایل محدود است؛ با سرور محلی یا GitHub Pages قابل استفاده است.

## تغییرات نسخه 1.1.0
- حفظ ۱۷ آزمایشگاه پیشین، ۱۹ مثال حل‌شده، ۲۵ تمرین و ۱۲ سؤال آزمون؛ افزودن شش آزمایشگاه مبتنی بر داده/عکس واقعی.
- حذف توضیح فرایند تبدیل جزوه از رابط دانشجو؛ حفظ ارجاعات علمی در بخش منابع.
- نمای بزرگ، دریافت نمودار/تصویر، طراحی گرافیکی بازبینی‌شده و نقشه مسیر مطالعه.
- مدل واقعی logistic regression روی ۱۳۴۷ تصویر دست‌نویس؛ ۴۵۰ تصویر آزمون مستقل؛ دقت ۹۶٫۲۲٪ بدون نویز. این مدل عمیق نیست. Iris شامل ۱۵۰ مشاهده واقعی است. تغییر نور و نویز، دستکاری آزمایشی‌اند و معادل داده واقعی شب نیستند. ترمیم Biharmonic خروجی محاسبه کلاسیک است، نه مدل مولد.

## بازسازی
```
python -m pip install beautifulsoup4 playwright numpy pillow scikit-image scikit-learn
python make_real_assets.py
python build.py
python upgrade.py
python test_browser.py
```
نسخه‌های محیط تولید: scikit-learn 1.8.0، scikit-image 0.26.0. `build.py` پایه را از متن و فایل‌های CSS/JS می‌سازد؛ `upgrade.py` ارتقا را اعمال می‌کند (همیشه ابتدا build.py را اجرا کنید). داده و رسانه‌ها در real-data.js تعبیه شده‌اند؛ assets/ نسخه مستقل رسانه‌هاست. آزمون Chromium در محیط صفحه تزریق‌شده با storage شبیه‌سازی‌شده انجام شد. Pyodide آنلاین، چاپ واقعی و پایداری ذخیره پس از reload واقعی همچنان تأیید نشده‌اند. برای اجرای مثال‌های PyTorch وابستگی torch لازم است. گزارش‌ها: test-results.json، real-data-report.json و python-test-results.json (آزمون نسخه پیشین برای کدهای بدون تغییر).

## منابع و حقوق
- Prince, Understanding Deep Learning, MIT Press, 2023: https://udlbook.github.io/udlbook/ . هیچ شکل ناشر بازتوزیع نشده است.
- Coffee: Rachel Michetti (CC0); Coins: Brooklyn Museum Collection (no known restrictions per scikit-image); Rocket: SpaceX (public domain). https://scikit-image.org/docs/stable/api/skimage.data.html
- Digits و Iris: scikit-learn / UCI، https://scikit-learn.org/stable/datasets/toy_dataset.html . مدل روی داده آموزشی مستقل برازش شده است. GIFها از محاسبات و تغییرات تصویر تهیه شده‌اند.

## انتقال به GitHub
پوشه استخراج‌شده `chapter-01` را در `temp/chapter-01/` آپلود کنید. مسیر نهایی: `07-Jade-Notes/Interactive-HTML/chapter-01/`. پیش از جابه‌جایی manifest.json برای کنترل SHA-256 فایل‌ها استفاده شود. نسخه قبلی لازم نیست جداگانه آپلود شود.

## Scientific/editorial revision (in progress)
`editorial-additions.json` stores nine original narrative additions; `upgrade.py` integrates them after math formatting. See `CONTENT_COVERAGE.md` for the preliminary section-level audit and pending checks. Existing runtime reports remain historical.
