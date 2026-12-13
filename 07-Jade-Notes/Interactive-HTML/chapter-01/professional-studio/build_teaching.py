"""Add original lesson figures and lab extensions to the standalone Chapter 01 HTML."""
import argparse
import base64
import hashlib
from html import escape
import json
from pathlib import Path
import re
import struct
import zlib

HERE = Path(__file__).resolve().parent
CHAPTER = HERE.parent
MARKER = 'CHAPTER 01 TEACHING VISUALS'
HTML_START, HTML_END = (f'<!-- {verb} {MARKER} -->' for verb in ('BEGIN', 'END'))
CODE_START, CODE_END = (f'/* {verb} {MARKER} */' for verb in ('BEGIN', 'END'))
MARKED = re.compile(f'{HTML_START}.*?{HTML_END}|{re.escape(CODE_START)}.*?{re.escape(CODE_END)}', re.S)


def image_uri(data, mime):
    return f'data:{mime};base64,' + base64.b64encode(data).decode('ascii')


def digit_uri(sample, side):
    def chunk(tag, data):
        return struct.pack('>I', len(data)) + tag + data + struct.pack('>I', zlib.crc32(tag + data))

    pixels = bytes(sample['pixels'])
    rows = b''.join(b'\x00' + pixels[i:i + side] for i in range(0, len(pixels), side))
    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', struct.pack('>IIBBBBB', side, side, 8, 0, 0, 0, 0))
    png += chunk(b'IDAT', zlib.compress(rows))
    return image_uri(png + chunk(b'IEND', b''), 'image/png')


def media_card(url, name, pixel=False):
    style = ' class="pixel-sample"' if pixel else ''
    return (
        f'<figure><img{style} src="{escape(url, quote=True)}" alt="{escape(name, quote=True)}" loading="lazy" decoding="async">'
        f'<figcaption>{escape(name)}</figcaption></figure>'
    )


def model_figure(models):
    cards = []
    for key in ('mnist', 'optdigits'):
        model = models[key]
        sizes = model['architecture']
        counts = [sum(len(row) for row in layer['w']) + len(layer['b']) for layer in model['layers']]
        side = model['side']
        images = ''.join(
            media_card(digit_uri(sample, side), f'برچسب آزمون: {sample["label"]}', pixel=True)
            for sample in model['samples'][:3]
        )
        nodes = [f'<li><b>{sizes[0]:,}</b><small>پیکسل ورودی · {side}×{side}</small></li>']
        for index, (size, count) in enumerate(zip(sizes[1:], counts), 1):
            label = 'لاجیت خروجی' if index == len(counts) else f'واحد ReLU · لایهٔ {index}'
            nodes.append(f'<li><b>{size:,}</b><small>{label} · {count:,} پارامتر</small></li>')
        accuracy = model['test_accuracy']
        cards.append(
            f'<div class="lesson-model" aria-label="{key.upper()}">'
            f'<h4>{key.upper()} · {sum(counts):,} پارامتر</h4>'
            f'<ol class="lesson-flow" dir="ltr">{"".join(nodes)}</ol>'
            f'<p>دقت آزمون <bdi>{100 * accuracy:.2f}%</bdi> روی {model["test_count"]:,} نمونه</p>'
            f'<div class="lesson-media">{images}</div></div>'
        )
    return ''.join(cards)


def svg(inner, label):
    return (f'<div class="topic-stage"><svg class="lesson-plot" viewBox="0 0 460 202" role="img" '
            f'aria-label="{escape(label, quote=True)}" direction="ltr">{inner}</svg></div>')


def axes(xlabels, ylabels, xtitle, ytitle):
    def text(x, y, label, anchor='middle'):
        return f'<text class="topic-axis" x="{x}" y="{y}" text-anchor="{anchor}">{label}</text>'

    axis = text(49, 18, ytitle, 'start') + text(245, 196, xtitle)
    for x, label in xlabels:
        axis += f'<path class="topic-grid" d="M{x} 28 V156"/>' + text(x, 176, label)
    for y, label in ylabels:
        axis += f'<path class="topic-grid" d="M49 {y} H421"/>' + text(43, y + 4, label, 'end')
    return axis


def residual_figure():
    inner = axes([(49 + 93*i, i) for i in range(5)], [(156-32*i, 3*i) for i in range(5)],
                 'ورودی x', 'خروجی y')
    y = lambda n: 156 - n * 128 / 12
    inner += f'<path d="M49 {y(1)} L421 {y(7)}" fill="none" stroke="#65dcc0" stroke-width="3"/>'
    for x in range(1, 5):
        cx = 49 + 93*x
        observed, predicted = y(2*x+1), y(1.5*x+1)
        inner += f'<path d="M{cx} {observed} V{predicted}" stroke="#efa7cc" stroke-width="2" stroke-dasharray="4 3"/>'
        inner += f'<circle cx="{cx}" cy="{observed}" r="5" fill="#f4c572"/>'
    return svg(inner, 'نمونه‌های آموزشی طلایی و خط برازش سبز با فاصله‌های عمودی')


def iris_figure(html):
    match = re.search(r'window\.PRO_ASSETS=(.+?);\n', html)
    if not match:
        raise ValueError('Embedded Iris data are missing')
    rows = json.loads(match[1])['iris']
    inner = axes([(49+372*i/7,i) for i in range(1,8)], [(156-128*i/3,i) for i in range(4)],
                 'طول گلبرگ (cm)', 'عرض گلبرگ (cm)')
    colors = ('#65dcc0', '#f4c572', '#85b8ff')
    for index, (_, _, length, width) in enumerate(rows):
        inner += (f'<circle cx="{49+372*length/7:.1f}" cy="{156-128*width/3:.1f}" '
                  f'r="4" fill="{colors[index//50]}" opacity=".75"/>')
    legend = ''.join(f'<li><i style="background:{color}"></i>{label}</li>'
                     for color, label in zip(colors, ('Setosa', 'Versicolor', 'Virginica')))
    return svg(inner, 'نمودار پراکندگی واقعی طول و عرض گلبرگ در سه گونهٔ زنبق') + f'<ul class="topic-legend lesson-legend">{legend}</ul>'


def comparison(html, title):
    prefix = '<article class="vg-slab"><h4>' + escape(title) + '</h4>'
    match = re.search(re.escape(prefix) + r'.*?<div class="vg-comparison">(.*?)</div>',
                      html, re.S)
    if not match:
        raise ValueError(f'Gallery comparison missing: {title}')
    return '<div class="lesson-media">' + match[1] + '</div>'


def gallery_sources(html):
    photos = {}
    for key, tag in re.findall(r'<figure class="vg-photo" data-source="([^"]+)">(<img[^>]+>)', html):
        url = re.search(r'\bsrc="([^"]+)"', tag)
        label = re.search(r'\balt="([^"]+)"', tag)
        if url and label:
            photos[key] = (url[1], label[1])
    return photos


def caption(text):
    return re.sub(r'\[([^\]]+)\]\((#[a-z0-9-]+)\)', r'<a href="\2">\1</a>', escape(text))


def make_figure(record, html, photos, models):
    definition, explanation = record.split(' :: ', 1)
    kind, *items = definition.split(' | ')
    extra = ''
    if kind == '@ معماری':
        visual = model_figure(models)
        extra = ' <a href="#vg-digits">منبع داده و پیش‌بینی‌های بیشتر</a>'
    elif kind == '@ باقی‌مانده':
        visual = residual_figure()
    elif kind == '@ زنبق':
        visual = iris_figure(html)
        extra = ' <a href="#real-iris">داده و نمودار تعاملی</a>'
    elif kind == '@ مقایسه':
        visual = comparison(html, items[0])
        extra = ' <a href="#vg-outputs">منبع تصویر و روش محاسبه</a>'
    elif kind.startswith('@ '):
        if kind == '@ ترمیم':
            names = {'original': 'تصویر مرجع', 'masked': 'ناحیهٔ پوشانده‌شده', 'restored': 'ترمیم محاسبه‌شده'}
            cards = [media_card(image_uri((CHAPTER / 'assets' / f'{key}.jpg').read_bytes(), 'image/jpeg'), names[key])
                     for key in items]
            extra = ' <a href="#vg-outputs">منبع و روش ترمیم</a>'
        else:
            cards = [media_card(*photos[key]) for key in items]
            extra = ' <a href="#vg-photos">نام عکاس و حق استفاده</a>'
        visual = '<div class="lesson-media">' + ''.join(cards) + '</div>'
    else:
        visual = '<ol class="lesson-flow">' + ''.join(f'<li>{escape(item)}</li>' for item in [kind, *items]) + '</ol>'
    figure_id = ' id="teaching-trained-models"' if kind == '@ معماری' else ''
    return (f'{HTML_START}<figure class="lesson-figure"{figure_id}>{visual}'
            f'<figcaption>{caption(explanation)}{extra}</figcaption></figure>{HTML_END}')


def lesson_records():
    groups = {}
    for line in (HERE / 'teaching-lessons.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('['):
            groups[line[1:-1]] = []
        elif line:
            groups[next(reversed(groups))].append(line)
    return groups


def markers(content):
    return CODE_START + '\n' + content + CODE_END


def integrate_teaching(html, models):
    base = MARKED.sub('', html)
    css = markers((HERE / 'teaching.css').read_text(encoding='utf-8'))
    specs = json.dumps(json.loads((HERE / 'teaching-labs.json').read_text(encoding='utf-8')), ensure_ascii=False)
    js = markers('window.CHAPTER01_TEACHING = {labs: ' + specs + '};\n' +
                 (HERE / 'teaching.js').read_text(encoding='utf-8'))
    photos = gallery_sources(base)
    # Scope the prose injection to numbered lesson units. Existing markup and media are preserved.
    groups = lesson_records()
    heading = re.compile(r'<h[23]\b[^>]*>.*?</h[23]>', re.S)
    opening = re.compile(r'<section\b[^>]*\bid="unit-(\d{2})"[^>]*>')
    end_of_main = base.index('</main>')
    starts = list(opening.finditer(base, 0, end_of_main))
    if {m[1] for m in starts} != groups.keys():
        raise ValueError('Lesson unit IDs do not match the figure source')
    chunks = [base[:starts[0].start()]]
    for index, start in enumerate(starts):
        end = starts[index+1].start() if index + 1 < len(starts) else base.index('</section>', start.end()) + len('</section>')
        unit = base[start.start():end]
        records = groups[start[1]]
        headings = list(heading.finditer(unit))
        if len(headings) != len(records):
            raise ValueError(f'Unit {start[1]} has {len(headings)} headings and {len(records)} figure records')
        for match, record in reversed(list(zip(headings, records))):
            unit = unit[:match.end()] + make_figure(record, base, photos, models) + unit[match.end():]
        chunks.append(unit)
    chunks.append(base[end:])
    html = ''.join(chunks).replace('</style>', css + '</style>', 1)
    pos = html.rindex('</script>')
    html = html[:pos] + js + html[pos:]
    assert MARKED.sub('', html) == base
    return html


NEW_FILES = (
    'professional-studio/build_teaching.py', 'professional-studio/teaching.css',
    'professional-studio/teaching.js', 'professional-studio/teaching-labs.json',
    'professional-studio/teaching-lessons.txt',
)


def update_manifest():
    path = CHAPTER / 'manifest.json'
    manifest = json.loads(path.read_text(encoding='utf-8'))
    manifest['version'] = '1.4.0'
    files = {item['path']: item for item in manifest['files']}
    for new_path in NEW_FILES:
        files.setdefault(new_path, {'path': new_path})
    for name, item in files.items():
        data = (CHAPTER / name).read_bytes()
        item.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
    manifest['files'] = list(files.values())
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh-manifest', action='store_true')
    args = parser.parse_args()
    html = CHAPTER / 'chapter-01.html'
    text = html.read_text(encoding='utf-8')
    models = json.loads((HERE / 'digit-models.json').read_text(encoding='utf-8'))
    # Refresh the existing studio code in place without rebuilding trained weights or media.
    studio_end = '/* END CHAPTER 01 PROFESSIONAL STUDIO */'
    match = re.search(r'/\* آکادمی رویش AI · XVARNA — native-resolution chapter 01 studios \*/.*?\n\}\)\(\);\n', text, re.S)
    if not match or text.find(studio_end, match.end()) == -1:
        raise ValueError('Existing Chapter 01 studio script not found')
    text = text[:match.start()] + (HERE / 'studio.js').read_text(encoding='utf-8') + text[match.end():]
    html.write_text(integrate_teaching(text, models), encoding='utf-8')
    if args.refresh_manifest:
        update_manifest()


if __name__ == '__main__':
    main()
