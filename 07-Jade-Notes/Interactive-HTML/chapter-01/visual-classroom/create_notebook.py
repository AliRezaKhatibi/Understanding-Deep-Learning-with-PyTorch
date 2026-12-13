"""Generate the portable two-level Chapter 01 visual classroom notebook."""
import json
from pathlib import Path
from textwrap import dedent

CHAPTER = Path(__file__).resolve().parent.parent

LESSONS = [
    (
        'sensors','مقدماتی','عامل نهفته و سه حسگر',
        'با z برابر ۲ شروع کنید. ابتدا سه مقدار را حدس بزنید و بعد سلول را اجرا کنید. سپس z را یک واحد بیشتر کنید.',
        'خروجی آغازین A=4 ، B=3 و C=6 است.',
        '''z = 2
signals = {"A": 2*z, "B": z+1, "C": 3*z}
for sensor, value in signals.items():
    print(sensor, value)
''',
    ),
    (
        'threshold','مقدماتی','مرز تصمیم با یک بایاس',
        'بایاس را از صفر به −۱٫۵ عوض کنید. پاسخ نمونه‌های مثبت را قبل و بعد مقایسه کنید.',
        'با بایاس آغازین، هر چهار پاسخ با برچسب نمونه‌ها تطابق دارند.',
        '''samples = [(-1,-1,0), (-1,1,0), (1,-1,1), (1,1,1)]
b = 0
correct = 0
for x, y, label in samples:
    score = x + 0.35*y + b
    prediction = int(score >= 0)
    correct += prediction == label
    print((x, y), round(score, 2), prediction, label)
print("matched:", correct)
''',
    ),
    (
        'xor','مقدماتی','چرا XOR به دو مسیر نیاز دارد؟',
        'در اجرای دوم، ضریب مسیر دوم را از ۲ به ۱ کم کنید. توضیح دهید کدام ورودی‌ها تغییر می‌کنند.',
        'ترتیب خروجی‌ها برای (۰،۰)، (۱،۰)، (۰،۱)، (۱،۱) برابر ۰، ۱، ۱، ۰ است.',
        '''gain = 2
for x, y in ((0,0), (1,0), (0,1), (1,1)):
    score = max(0, x+y) - gain*max(0, x+y-1)
    print((x, y), int(score >= 0.5))
''',
    ),
    (
        'pixel-edit','کاوش','آزمایش با ماتریس پیکسلی خودتان',
        'ماتریس را با یک تصویر خاکستری کوچک از اعداد ۰ تا ۲۵۵ جایگزین کنید. یک خانه را بپوشانید و مشخص کنید تغییر در کدام همسایه‌ها پاسخ ایجاد می‌کند. در HTML نیز می‌توانید تصویرتان را به مسیر رقم بدهید و کد همان آزمایش را به نوت‌بوک بفرستید.',
        'در نمونهٔ آماده، بیشترین تغییر قدرمطلق پاسخ از تغییر پیکسل مرکزی محاسبه می‌شود.',
        '''pixels = [[0, 0, 0, 0, 0],
          [0, 0, 220, 0, 0],
          [0, 0, 255, 0, 0],
          [0, 0, 200, 0, 0],
          [0, 0, 0, 0, 0]]
kernel = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]

def correlate(arr):
    return [[sum(kernel[j][i] * arr[y+j][x+i] / 255
                 for i in range(3) for j in range(3))
             for x in range(len(arr[0])-2)]
            for y in range(len(arr)-2)]

changed = [row[:] for row in pixels]
changed[2][2] = 0
before, after = correlate(pixels), correlate(changed)
for y, (a, b) in enumerate(zip(before, after)):
    print(y, "before", [round(v, 3) for v in a], "after", [round(v, 3) for v in b])
''',
    ),
    (
        'confidence','کاوش','اطمینان، برچسب و خطای مدل',
        'در گالری خطاها یک نمونه را انتخاب کنید. اگر فقط سه کلاس را از صفحه رونویسی می‌کنید، جرم باقی‌مانده را برای محاسبهٔ جمع وارد کنید. سپس رتبه و فاصلهٔ دو تصمیم برتر را بررسی کنید.',
        'اعداد آغازین آموزشی‌اند. کلاس ۳ امتیاز بیشتری دارد و برچسب نمونه ۸ است.',
        '''probabilities = {3: .86, 8: .11, 5: .02}
true_label = 8
other_classes = .01
assert abs(sum(probabilities.values()) + other_classes - 1) < 1e-8
ranked = sorted(probabilities, key=probabilities.get, reverse=True)
first, second = ranked[:2]
print("prediction:", first, "label:", true_label)
print("margin:", round(probabilities[first] - probabilities[second], 3))
print("correct:", first == true_label)
''',
    ),
    (
        'architecture','کاوش','شمارش پارامتر برای ابعاد جدید',
        'در اطلس، ورودی MNIST را با Optdigits عوض کنید. سپس تعداد وزن و بایاس را برای شبکهٔ انتخابی حساب کنید و بگویید کدام لایه فرق کرده است.',
        'با ورودی ۲۸×۲۸ تعداد کل ۵۲٬۶۵۰ است. با ورودی ۳۲×۳۲ مقدار ۶۸٬۰۱۰ می‌شود.',
        '''side = 28
sizes = [side*side, 64, 32, 10]
counts = [out*(inputs+1) for inputs, out in zip(sizes, sizes[1:])]
print("per layer:", counts)
print("total:", sum(counts))
''',
    ),
]

def build():
    cells = [{
        'cell_type':'markdown','id':'intro','metadata':{},
        'source':['# کلاس تصویری فصل اول\n', 'آکادمی رویش AI · XVARNA\n\n',
                  'ابتدا سه تمرین مقدماتی را اجرا کنید. سپس یک تمرین کاوش را انتخاب کنید و نتیجه، اختلاف با حدس و دلیل احتمالی را بنویسید. سلول‌ها با کتابخانهٔ استاندارد پایتون مستقل‌اند.\n'],
    }]
    for key, level, title, prompt, expected, code in LESSONS:
        cells.extend([{
            'cell_type':'markdown','id':key+'-prompt','metadata':{},
            'source':[f'## {level} · {title}\n', prompt+'\n\n', 'خروجی آغازین · '+expected+'\n'],
        },{
            'cell_type':'code','id':key,'metadata':{'title':title,'level':level,'prompt':prompt,'expected':expected},
            'execution_count':None,'outputs':[],'source':dedent(code).splitlines(keepends=True),
        }])
    cells.append({
        'cell_type':'markdown','id':'reflection','metadata':{},
        'source':['## ثبت مشاهده\n', '- حدس من قبل از اجرا:\n', '- مقدار یا شکل مشاهده‌شده:\n', '- توضیح یا پرسش بعدی:\n'],
    })
    return {'cells':cells,'metadata':{
        'language_info':{'name':'python'},
        'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},
    }, 'nbformat':4,'nbformat_minor':5}


if __name__ == '__main__':
    out = CHAPTER / 'chapter01_visual_classroom.ipynb'
    out.write_text(json.dumps(build(),ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
