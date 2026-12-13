# آکادمی رویش AI — فصل اول کتاب تعاملی یادگیری عمیق

مدرس: علیرضا خطیبی | طراحی و توسعه: XVARNA | نسخه توسعهٔ 1.2.0-rc1 (پایه 1.1.0)

## اجرا
`chapter-01.html` را در Chrome/Edge/Firefox جدید باز کنید. محتوای علمی، ۲۳ آزمایشگاه تقویت‌شده، GIFها، تصاویر، MathML، آزمون و نمودارها بدون CDN کار می‌کنند. فقط Python مرورگری با Pyodide و لینک‌های خارجی به اینترنت نیاز دارند. PyTorch در محیط محلی یا Colab اجرا می‌شود. در برخی مرورگرها ذخیره‌سازی محلی فایل محدود است؛ با سرور محلی یا GitHub Pages قابل استفاده است.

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


## توسعهٔ آزمایشگاه‌ها — 1.2.0-rc1

- هر ۲۳ آزمایشگاه و تمامی اجزای پیشین محفوظ‌اند؛ ۲۳ پنل تشریح ریاضی با MathML بومی، پرسش‌های پژوهشی، ابزار مقایسه ۸ اجرا و دریافت JSON با یادداشت دانشجو اضافه شدند.
- ۲۱ مثال عددی مستقل و زنده با کنترل‌های اختصاصی؛ دو استودیوی تخصصی رقم و قطعه‌بندی.
- ارقام واقعی Digits: داده و وزن مدل اصلی ۸×۸ هستند؛ بوم قابل‌ویرایش ۳۲×۳۲، قلم/پاک‌کن، شدت و اندازه، کنترل صفحه‌کلید، دریافت PNG، بازگشت به نمونه، و استنتاج پس از میانگین‌گیری بلوک‌های ۴×۴. بزرگ‌نمایی جزئیات جدید تولید نمی‌کند. ارزیابی اصلی ۴۵۰ نمونه دست‌نخورده باقی مانده است.
- استودیوی ماسک روی عکس واقعی سکه‌ها یا قهوه، یا فایل تصویری محلی: انتخاب تک‌پیکسل/قلم، پوشش شفاف، پاک‌کن، سه گام واگرد، آستانه و وارونگی، IoU/Dice نسبت به ماسک آستانه‌ای (نه مرجع انسانی)، دریافت PNG دودویی و تصویر پوشش‌دار در ابعاد واقعی فایل ورودی. سقف ۱۶ میلیون پیکسل؛ تصویر قهوهٔ بسته نسخه کوچک‌شده است. هیچ فایل ورودی به سرور ارسال نمی‌شود.
- CSS واکنش‌گرا با پالت قبلی و MathML بدون CDN؛ فایل‌های `lab-enhancement.js` و `lab-enhancement.css` به‌طور قطعی در `upgrade.py` تعبیه می‌شوند.
- برای آزمون تازه: `python -m pip install playwright`، `python -m playwright install chromium`، سپس `python test_lab_enhancement.py`. خروجی تازه در `validation-latest/` ذخیره می‌شود؛ گزارش تاریخی `test-results.json` تغییر نکرده است.
- وضعیت اعتبارسنجی اولیه: تطابق منبع و HTML و حفظ دقیق خط مبنا، بررسی نحوی اسکریپت و ۱۷۱ حالت محاسباتی مثال‌های جدید موفق. آزمون مرورگر، بازسازی کامل و پوشش کامل منبع علمی هنوز نیازمند تأیید مستقل‌اند؛ این نسخه نامزد انتشار است، نه نسخه نهایی تأییدشده.


## Professional Studio v1.3.0-rc1

Open the standalone [Chapter 01 HTML](chapter-01.html) directly in a modern browser.
All 23 labs have editable MathML and sensitivity plots. Earlier controls are accessible under expandable sections.
Optdigits and MNIST have separate native-resolution trained networks. Image studios provide native mask PNG,
four aligned RGB/Y channel matrices, histograms, local image input and full channel CSV exports.
The standard-library Python editor runs from the embedded Pyodide runtime. The downloadable PyTorch example is available for local execution.

See [training and dataset documentation](professional-studio/README.md) and the [validation report](professional-studio/intake-report.json).


## گالری تصویری فصل اول

[گالری آفلاین](chapter-01.html#visual-gallery) شامل ۱۵ عکس واقعی با منبع و حق استفاده، ۲۴ نمونهٔ آزمون Optdigits و MNIST با پیش‌بینی مدل، ۱۵ نمای مقایسه‌ای از ورودی و پردازش، و ۱۱ شماتیک آموزشی است. برای دیدن جزئیات روی عکس بزنید. نتیجهٔ قطعه‌بندی آستانه‌ای، ترمیم بی‌هارمونیک و خوشه‌بندی رنگ از دادهٔ واقعی محاسبه شده‌اند. منابع و روش بازسازی در [راهنمای استودیو](professional-studio/README.md) آمده‌اند.

## شکل‌های درسی و آزمایشگاه‌ها · نسخهٔ 1.4.0

- هر ۷۲ عنوان سطح دوم و سومِ چهارده واحد جزوه یک شکل یا نمودار در همان بخش دارد. شکل‌های معماری و تصاویر آزمون از دو شبکهٔ MNIST و Optdigits همین نسخه استخراج شده‌اند. نمونه‌های مقایسهٔ کانال، ماسک و نور از داده‌های واقعی جزوه دوباره در محل تدریس نمایش داده می‌شوند.
- هر ۲۳ آزمایشگاه یک نمودار موضوعی زنده و یک اسکریپت Python 3.10+ دارد که با پارامترهای جاری ساخته می‌شود. اسکریپت‌ها مستقل از مرورگر و با کتابخانهٔ استاندارد اجرا می‌شوند. کپی، دریافت فایل و تمرین تکمیلی در همان آزمایشگاه قرار دارند.
- نمودار حساسیت امکان تغییر نما، بزرگ‌نمایی، جابه‌جایی، مقیاس متقارن و پیمایش با صفحه‌کلید را دارد. محور متغیرهایی مانند تعداد ورودی، عمق و تعداد پیکسل فقط مقادیر صحیح نشان می‌دهد.
- بازسازی از نسخهٔ HTML تعبیه‌شده و منابع محلی، بدون آموزش دوباره: `python professional-studio/build_teaching.py --refresh-manifest`.

## کارگاه نورون‌ها، معماری و نوت‌بوک زنده · 1.5.0

- [باز کردن کارگاه در HTML](chapter-01.html#neural-workshop) · [نوت‌بوک مستقل Jupyter/Colab](chapter01_neural_workshop.ipynb).
- هشت آزمایش تازه برای محاسبهٔ نورون، مرز تصمیم، XOR، ساخت و شمارش پارامتر شبکه، کانولوشن، pooling، پس‌انتشار و مشاهدهٔ اثر خاموش‌کردن نورون در مدل آموزش‌دیدهٔ ارقام اضافه شده‌اند. نسخهٔ پایتون هر آزمایش از مقادیر جاری ساخته می‌شود.
- نوت‌بوک تعبیه‌شده هر سلول را با محیط متغیرهای مستقل و کتابخانهٔ استاندارد اجرا می‌کند. می‌توانید کد آزمایشگاه را به پیش‌نویس بفرستید و نوت‌بوک را با ویرایش‌های خود دانلود کنید. نوت‌بوک مستقل برای شروع از آرایه‌های آموزشی کوچک بهره می‌برد. برای تکرار محاسبهٔ مدل واقعی، کد تولیدشده داخل آزمایشگاه را دریافت کنید.
- اطلس دارای هشت دیاگرام برای مدل‌های مرجع و آموزشی و مدل‌های آموزش‌دیدهٔ همین جزوه است. ۱۴۶ نمونهٔ واقعی شامل عکس و ریزنگاره و نمونه‌های انتخابی Fashion-MNIST، MNIST و Optdigits در سه وضوح اصلی پیکسلی هستند. منبع و اعتبار هر گروه در خود جزوه آمده است.
- کلید روشن/تاریک یشمی در کنار چهار رنگ‌بندی اقیانوسی، کاغذی، بنفش شب و کنتراست بالا در دسترس است.
- برای بازسازی از HTML مستقل: `python -m pip install pillow scikit-image scikit-learn` و سپس `python neural-workshop/build.py`. بازسازی دو فایل آزمون Fashion-MNIST را در اولین اجرا از مخزن رسمی با کنترل SHA-256 دریافت می‌کند. برای استفاده از نسخهٔ محلی فایل‌ها، `--fashion-cache /path/to/cache` را بدهید. HTML ساخته‌شده با شبکهٔ قطع‌شده قابل استفاده است.

## کلاس تصویری فصل اول · 1.6.0

- [کلاس تصویری در HTML](chapter-01.html#vc-classroom) · [نوت‌بوک دو سطحی](chapter01_visual_classroom.ipynb).
- ۱۹ شکل تعاملی کنار ۱۹ مثال حل‌شده قرار گرفته‌اند. ۷۲ شکل درسی شماره، نشانی مستقیم و ارجاع به آزمایشگاه یا بخش مرتبط دارند. نمای شکل در متن و آزمایشگاه برای بزرگ‌نمایی، جابه‌جایی، تنظیم نوشته‌های برداری و نشانه‌گذاری هنگام تدریس قابل استفاده است.
- مسیر رقم با وزن‌های واقعی MNIST و Optdigits، ورودی اصلی و دستکاری‌شده را در چهار مرحله مقایسه می‌کند. تصویر دلخواه در مرورگر پردازش می‌شود. در گالری، سه امتیاز برتر و برچسب نمونه‌های قابل مرور دیده می‌شوند.
- تمرین‌های «پیش‌بینی، اجرا و توضیح» روی سه آزمایشگاه اصلی اجرا می‌شوند. اطلس ابعاد چهار مدل با نمونه‌های ورودی مختلف و نوت‌بوک شش‌سلولی قابل ویرایش و اجرا در مرورگر یا Jupyter نیز تعبیه شده‌اند.
- [وب‌سایت اصلی Understanding Deep Learning](https://udlbook.github.io/udlbook/) · [مخزن رسمی کتاب](https://github.com/udlbook/udlbook) · [مخزن جزوه](https://github.com/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch).
- بازسازی بدون شبکه از HTML نسخهٔ 1.5.0 یا خروجی 1.6.0 با `python visual-classroom/create_notebook.py` و سپس `python visual-classroom/build.py`.
