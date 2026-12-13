"""Original course diagrams of explicit model configurations and illustrative blocks."""
from html import escape

MODELS = [
    ('MLP ارقام این جزوه','مدل آموزش‌دیده',
     [('Input','784 / 1024'),('Dense + ReLU','64'),('Dense + ReLU','32'),('Logits','10')],
     [],
     'مدل MNIST ورودی ۷۸۴ و مدل Optdigits ورودی ۱۰۲۴ پیکسل دارد. این دو مدل وزن‌های جداگانه دارند.',
     '#nw-inspection'),
    ('LeNet-5','معماری مقاله',
     [('Input','1×32×32'),('C1','6×28×28'),('S2','6×14×14'),('C3','16×10×10'),
      ('S4','16×5×5'),('C5','120'),('F6','84'),('Output','10')],
     [],
     'ابعاد از LeNet-5 تاریخی آمده‌اند. S2 و S4 لایهٔ زیرنمونه‌گیری هستند و خروجی نسخهٔ مقاله از واحدهای شعاعی استفاده می‌کند.',
     'https://yann.lecun.com/exdb/publis/pdf/lecun-01a.pdf'),
    ('ResNet-18','معماری مقاله',
     [('Stem','conv / pool'),('Stage 1','2 blocks'),('Stage 2','2 blocks'),('Stage 3','2 blocks'),
      ('Stage 4','2 blocks'),('Head','pool / FC')],
     [],
     'چهار مرحله هرکدام دو بلوک باقیمانده دارند. نمودار بعدی نشان می‌دهد جمع مسیر میان‌بر درون بلوک چطور انجام می‌شود.',
     'https://arxiv.org/abs/1512.03385'),
    ('بلوک باقیمانده','شماتیک آموزشی',
     [('Input','x'),('Conv','F₁(x)'),('Conv','F(x)'),('Add','F(x)+x')],
     [(0,3)],
     'در میان‌بر همانی شکل دو مسیر باید یکسان باشد. در بعضی بلوک‌ها مسیر میان‌بر به نگاشت ابعاد نیاز دارد.',
     'https://arxiv.org/abs/1512.03385'),
    ('U-Net','شماتیک ساده‌شدهٔ معماری',
     [('Encoder','high res'),('Encoder','low res'),('Bottleneck','features'),
      ('Decoder','low res'),('Decoder','high res'),('Pixel head','mask')],
     [(0,4),(1,3)],
     'جزئیات مکانی از مرحله‌های رمزگذار به مرحله‌های متناظر رمزگشا منتقل می‌شوند. شکل برای فهم روند کلی است و اندازهٔ نقشه‌های مقاله را نشان نمی‌دهد.',
     'https://arxiv.org/abs/1505.04597'),
    ('ViT-B/16','پیکربندی مقاله',
     [('RGB','224×224'),('Patchify','196 patches'),('Embed + CLS','197×768'),
      ('Encoder','12 blocks'),('Class head','CLS')],
     [],
     'تصویر ۲۲۴×۲۲۴ به patchهای ۱۶×۱۶ شکسته می‌شود. در پیکربندی پایه هر بردار ۷۶۸ مؤلفه دارد و ترنسفورمر ۱۲ بلوک دارد.',
     'https://arxiv.org/abs/2010.11929'),
    ('ترنسفورمر خودرگرسیو','شماتیک آموزشی',
     [('Tokens','IDs'),('Embedding','vectors'),('Causal attn.','past tokens'),
      ('Logits','vocabulary'),('Softmax','next token')],
     [],
     'ماسک علّی باعث می‌شود پیش‌بینی توکن بعد فقط به توکن‌های در دسترس تکیه کند. مسیر بلوک برای آموزش ساده شده است.',
     'https://arxiv.org/abs/1706.03762'),
    ('خودرمزگذار تصویر','شبکهٔ آموزشی فرضی',
     [('Image','28×28'),('Encoder','784 → 64'),('Code','8'),
      ('Decoder','8 → 64'),('Reconstruct','28×28')],
     [],
     'این نمونه وزن‌های آموزش‌دیده ندارد. مدلِ مفهومی تصویر را فشرده می‌کند و بازسازی با تصویر اصلی مقایسه می‌شود.',
     '#unit-06'),
]


def diagram(nodes, skips):
    width, height = 468, 150 if skips else 113
    col = 4 if len(nodes) > 5 else 3
    rows = (len(nodes)+col-1)//col
    h = max(height, (rows-1)*63+86)
    gap_x, step_y = (width-22)/col, 62
    box_width = gap_x-18

    def position(i):
        row, c = divmod(i,col)
        if row % 2:
            c = col-1-c
        return 12+gap_x*c, 12+step_y*row

    elements = []
    for i in range(len(nodes)-1):
        x1,y1 = position(i)
        x2,y2 = position(i+1)
        if y1 != y2:
            path = f'M{x1+box_width/2} {y1+36} V{y2-4}'
        elif x2>x1:
            path = f'M{x1+box_width} {y1+18} H{x2-4}'
        else:
            path = f'M{x1} {y1+18} H{x2+box_width+4}'
        elements.append(f'<path d="{path}" fill="none" stroke="var(--blue)" stroke-width="2.5"/>')
    for i, j in skips:
        x1,y1 = position(i)
        x2,y2 = position(j)
        direction = 1 if x1<=x2 else -1
        start = x1 + box_width/2
        end = x2 + box_width/2
        start_y, end_y = y1+36, y2+36
        path = f'M{start} {start_y} C{start+14*direction} {h-1} {end-14*direction} {h-1} {end} {end_y}'
        elements.append(f'<path d="{path}" fill="none" stroke="var(--accent)" stroke-width="2" stroke-dasharray="4 3"/>')
    for i,(name,dimensions) in enumerate(nodes):
        x,y = position(i)
        elements.append(
            f'<rect x="{x}" y="{y}" width="{box_width}" height="36" rx="6" fill="var(--soft)" stroke="var(--line)"/>'
            f'<text x="{x+box_width/2}" y="{y+14}" text-anchor="middle">{escape(name)}</text>'
            f'<text x="{x+box_width/2}" y="{y+29}" text-anchor="middle">{escape(dimensions)}</text>'
        )
    return f'<svg class="nw-chart" viewBox="0 0 {width} {h}" direction="ltr" role="img" aria-label="{"، ".join(n for n, _ in nodes)}">{"".join(elements)}</svg>'


def cards():
    return ''.join(
        f'<figure><h4>{escape(title)}</h4><small>{escape(kind)}</small>'
        f'{diagram(nodes,skips)}<figcaption>{escape(note)} '
        f'<a href="{source}">{"آزمایشگاه یا بخش مرتبط" if source.startswith("#") else "مقالهٔ مرجع"}</a></figcaption></figure>'
        for title,kind,nodes,skips,note,source in MODELS
    )
