# فصل پنجم — توابع هزینه | آکادمی رویش AI

مدرس: علیرضا خطیبی · توسعه: XVARNA · نسخه 1.0.0 — بسته محلی آماده ورود به مخزن

## محتوا و اجرا
`chapter-05.html` را در یک مرورگر مدرن باز کنید. محتوای اصلی، MathML، نمودارها، نمونه‌های واقعی و GIFها در فایل جاسازی شده‌اند و به CDN یا سرویس خارجی وابسته نیستند. اجرای Python و PyTorch در محیط محلی یا Jupyter است (اجرای Python داخل مرورگر ارائه نشده است). قالب رنگی و معماری UI مطابق فصل چهارم: Jade، طلایی، کرم، RTL، حالت تاریک، ارائه، جست‌وجو، نشانگر پیشرفت، نمایش بزرگ آزمایشگاه و خروجی SVG.

- ۳۴ بخش آموزشی، ۳۴ مثال حل‌شده، ۳۴ تحلیل تکمیلی، ۳۴ فرمول بلوکی MathML.
- ۶۸ آزمایشگاه محاسباتی با ۱۳۶ کنترل پارامتر، ۷۲ تمرین با راهنما و پاسخ، ۴۰ سؤال آزمون با بازخورد، ۴۸ فلش‌کارت.
- ۱۹ تصویر PNG شامل نمودارها و نمونه‌های واقعی، ۱۰ GIF اختصاصی، ۷ پیش‌نمایش Chromium.
- ۲ نوت‌بوک (مدرس و دانشجو)، هر کدام ۱۲ فعالیت کدنویسی؛ نوت‌بوک مدرس اجرا شده، TODOهای دانشجو عمدی هستند.
- ۲۴ اجرای CPU PyTorch روی Digits، Diabetes و Breast Cancer، سه بذر ثابت، جدول مقایسه، تصاویر واقعی ارقام، منحنی یادگیری، ماتریس خطا و کالیبراسیون؛ خروجی CSV و دفتر پژوهش JSON.
- ماشین حساب logits دلخواه، هزینه و گرادیان با کنترل ورودی؛ کد Python قابل ویرایش و دانلود. بدون ربات سفید.

## نگاشت محتوایی
مسیر اصلی فصل ۵ کتاب Prince: درستنمایی و NLL → دستور ساخت هزینه → رگرسیون گاوسی و MSE → برنولی و BCE → توزیع دسته‌ای و CE → خروجی‌های پیچیده‌تر → ارتباط Cross Entropy و KL. موضوعات Huber، Focal، Label Smoothing، Temperature Scaling، Brier، پایداری عددی، مثال‌های PyTorch و پروتکل پژوهش تکمیلی‌اند؛ متن و شکل‌ها تألیف مستقل هستند، نه بازتوزیع کتاب.

## بازتولید
```bash
python -m pip install numpy matplotlib pillow scikit-learn torch nbformat nbclient ipykernel playwright beautifulsoup4
# Node.js and Chromium are required for build/browser QA
python chapter05_example.py
python chapter05_pytorch.py
python make_assets.py
python make_notebooks.py
python -m jupyter nbconvert --to notebook --execute --inplace chapter05_teacher.ipynb
python build.py
python test_browser.py
```

## پروتکل آزمایش واقعی
سه بذر 42، 123، 2026؛ تقسیم ثابت نمونه‌محور 60/15/25 با stratification در طبقه‌بندی؛ Adam تمام‌دسته با 80 epoch و نرخ 0.01، مدل MLP با 32 نورون پنهان. تقسیم دقیق هر دیتاست در `pytorch-results.json` موجود است. Digits: CE، MSE روی probability، CE با smoothing=0.1. Breast Cancer: BCE و MSE probability. Diabetes: MSE، MAE، Huber. پیش‌پردازش و استانداردسازی روی train، کالیبراسیون دما روی validation، گزارش نهایی روی test. مقایسه با نرخ ثابت، برآورد بهترین عملکرد هر loss نیست. داده پزشکی صرفاً آموزشی؛ کلاس 0 بدخیم و 1 خوش‌خیم در داده Breast Cancer. مدل برای استفاده بالینی معتبر نیست. ECE با 10 bin هم‌عرض، Brier طبقه‌بندی به صورت مجموع مربعات برداری است. محاسبات browser برای seed=42 از logits ثبت‌شده و نه اجرای مجدد مدل هستند. نمایش تغییر دما و آستانه روی داده آزمون صرفاً توصیفی است و در انتخاب تنظیمات استفاده نشده است. نتایج یک تقسیم و سه بذر، مدرک تعمیم جهانی نیستند.

## اعتبارسنجی محلی
- 710/710 کنترل موفق در Chromium آفلاین روی HTML تزریق‌شده؛ 68 آزمایشگاه در مقادیر پیش‌فرض و چهار ترکیب مرزی، reset و expand، آزمون، فلش‌کارت، GIF، SVG، CSV، JSON، ورودی نامعتبر، تطابق معیارهای مرورگر و Python، اندازه موبایل و CSS چاپ.
- فایل `chapter05_example.py` با 7 assertion موفق؛ نوت‌بوک مدرس 12/12 سلول کد را اجرا کرده است؛ 24 اجرای واقعی PyTorch تکمیل شده‌اند.
- باز کردن مستقیم فایل با `file://` توسط سیاست محیط آزمون مسدود بود. از `set_content` با HTML دقیق و localStorage شبیه‌سازی‌شده استفاده شد. اجرای مستقیم فایل، پایداری reload واقعی، چاپ صفحه‌بندی‌شده، سایر مرورگرها و همه ترکیب‌های ممکن اسلایدرها آزموده نشده‌اند. برای نصب روی مخزن، CI جداگانه لازم است.
- `manifest.json` اندازه و SHA-256 تمام فایل‌ها به جز خود manifest را ثبت می‌کند. ZIP قبل از تحویل با CRC و manifest تطبیق داده شده است.

## منابع و انتساب
- Simon J. D. Prince, Understanding Deep Learning, MIT Press, 2023: https://udlbook.github.io/udlbook/
- PyTorch: https://pytorch.org/docs/stable/generated/torch.nn.CrossEntropyLoss.html و https://pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html
- Guo et al. (2017), On Calibration of Modern Neural Networks: https://proceedings.mlr.press/v70/guo17a.html
- Lin et al. (2017), Focal Loss for Dense Object Detection: https://arxiv.org/abs/1708.02002
- UCI Optical Recognition of Handwritten Digits: https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits
- scikit-learn Digits: https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html
- Diabetes: https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_diabetes.html
- Breast Cancer Wisconsin: https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_breast_cancer.html

نمونه‌های واقعی ارقام و مقادیر مشتق‌شده از دیتاست‌های عمومی به همراه انتساب ارائه شده‌اند؛ پیش از انتشار عمومی، شرایط و مجوز منبع اصلی بررسی شود. متن و شکل‌های کتاب ناشر بازتوزیع نشده‌اند.

## ورود به مخزن
ZIP کامل در `temp/` قرار داده شود. پس از بررسی manifest و CI، محتوا در `07-Jade-Notes/Interactive-HTML/chapter-05/` ادغام و مسیرهای دسترسی به روز شوند. این بسته هنوز در GitHub بارگذاری یا merge نشده است.

## Scientific/editorial revision (in progress)
Additions are in `editorial-additions.json` and applied by `build.py`. See `CONTENT_COVERAGE.md`. Previous runtime reports remain historical.
