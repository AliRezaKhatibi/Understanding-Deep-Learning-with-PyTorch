"""Build credited image samples and lab patches without training new models."""
import base64
import gzip
import hashlib
from io import BytesIO
from pathlib import Path
import struct
from urllib.request import urlopen

from PIL import Image, ImageOps
from skimage import data
from sklearn.datasets import load_digits

FASHION_URL = 'https://raw.githubusercontent.com/zalandoresearch/fashion-mnist/master/data/fashion/'
FASHION_FILES = {
    't10k-images-idx3-ubyte.gz': '346e55b948d973a97e58d2351dde16a484bd415d4595297633bb08f03db6a073',
    't10k-labels-idx1-ubyte.gz': '67da17c76eaffca5446c3361aaab5c3cd6d1c2608764d35dfb1850b086bf8dd5',
}
FASHION_LABELS = ['تی‌شرت','شلوار','پلیور','پیراهن','کت','صندل','بلوز','کفش ورزشی','کیف','نیم‌بوت']
DATA_DOC = 'https://scikit-image.org/docs/stable/api/skimage.data.html'
UCI = 'https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits'
FASHION_SOURCE = 'https://github.com/zalandoresearch/fashion-mnist'
MNIST_SOURCE = 'https://yann.lecun.com/exdb/mnist/'
PHOTOS = [
    ('coffee','عکس رنگی از فنجان قهوه','Rachel Michetti · CC0'),
    ('camera','تصویر خاکستری دوربین و لبه‌ها','Lav Varshney · CC0'),
    ('coins','سکه‌ها و بافت پس‌زمینه','Brooklyn Museum Collection · no known restrictions'),
    ('chelsea','گربهٔ چلسی و بافت مو','Stefan van der Walt · CC0'),
    ('rocket','تصویر پرتاب و تغییر مقیاس','SpaceX Photos · public domain'),
    ('astronaut','آیلین کالینز در فضای RGB','NASA · image use guidelines'),
    ('retina','تصویر شبکیه و ساختار رگ‌ها','Mikael Häggström · CC0'),
    ('cell','تصویر فازی یک سلول','Müller et al. · CC0'),
    ('microaneurysms','برش کوچک از کانال سبز شبکیه','Andreas Maier / HRF database · CC0'),
    ('immunohistochemistry','ریزنگاره رنگ‌آمیزی بافت','CMMI · no known copyright restrictions'),
    ('grass','الگوهای بافت چمن','linolafett · CC0'),
    ('gravel','الگوهای بافت سنگ‌ریزه','CC0Textures · CC0'),
    ('brick','لبه‌ها و تکرار در بافت آجر','CC0Textures · CC0'),
    ('clock','تاری حرکت در ثبت ساعت','Stefan van der Walt · public domain'),
    ('text','نوشتهٔ تصویری برای تشخیص کاراکتر','Wikimedia Commons (Corner.png) · public domain'),
    ('horse','سیلوئت دودویی اسب','Andreas Preuss (marauder) / Openclipart · CC0'),
]


def read_fashion(cache):
    cache.mkdir(parents=True, exist_ok=True)
    unpacked = []
    for name, digest in FASHION_FILES.items():
        path = cache / name
        if not path.exists():
            with urlopen(FASHION_URL + name, timeout=60) as response:
                raw = response.read()
            if hashlib.sha256(raw).hexdigest() != digest:
                raise ValueError(f'Unexpected downloaded checksum: {path}')
            path.write_bytes(raw)
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError(f'Unexpected cached checksum: {path}')
        unpacked.append(gzip.decompress(raw))
    images, labels = unpacked
    if struct.unpack('>4I', images[:16]) != (2051, 10000, 28, 28):
        raise ValueError('Unexpected Fashion-MNIST image headers')
    if struct.unpack('>2I', labels[:8]) != (2049, 10000):
        raise ValueError('Unexpected Fashion-MNIST label headers')
    return [(i, label, images[16+784*i:16+784*(i+1)]) for i, label in enumerate(labels[8:])]


def encode(image, fmt='PNG'):
    stream = BytesIO()
    image.save(stream, format=fmt, **({'quality': 88, 'method': 5} if fmt == 'WEBP' else {}))
    return 'data:image/' + fmt.lower() + ';base64,' + base64.b64encode(stream.getvalue()).decode('ascii')


def make_asset(group, name, image, source, credit, *, index=None, pixel=False):
    return {'group':group, 'name':name, 'url':encode(image, 'PNG' if pixel else 'WEBP'),
            'source':source, 'credit':credit, 'index':index, 'pixel':pixel,
            'width':image.width, 'height':image.height}


def by_class(items, count):
    selected = []
    for label in range(10):
        selected.extend([item for item in items if item[1] == label][:count])
    return selected


def make_patches(photos, fashion, models):
    patch_list = []
    for name, key in [('قهوه · نمای ثابت','coffee'),('سکه‌ها · نمای ثابت','coins'),('سلول · نمای ثابت','cell')]:
        patch_list.append((name, ImageOps.fit(photos[key].convert('L'), (28,28), Image.Resampling.BOX)))
    fashion_item = next(item for item in fashion if item[1] == 9)
    patch_list.append(('Fashion-MNIST · نیم‌بوت', Image.frombytes('L',(28,28),fashion_item[2])))
    model = models['mnist']
    example = next(item for item in model['samples'] if item['label'] == 7)
    patch_list.append(('MNIST · رقم ۷', Image.frombytes('L',(28,28),bytes(example['pixels']))))
    return [{'name': name, 'side': img.width, 'pixels': list(img.getdata())} for name, img in patch_list]


def build_assets(cache, models):
    items, images = [], {}
    for key, title, credit in PHOTOS:
        img = Image.fromarray(getattr(data,key)())
        if img.mode == '1':
            img = img.convert('L')
        images[key] = img
        preview = img.copy()
        preview.thumbnail((820,820), Image.Resampling.LANCZOS)
        items.append(make_asset('photo',title,preview,DATA_DOC+'#skimage.data.'+key,credit))
    fashion = read_fashion(cache)
    for i, label, raw in by_class(fashion,6):
        img = Image.frombytes('L',(28,28),raw)
        items.append(make_asset('fashion',FASHION_LABELS[label],img,FASHION_SOURCE,
                                'Zalando Research · MIT',index=i,pixel=True))
    digits = load_digits()
    rows = (digits.data / 16 * 255).round().astype('uint8')
    data_items = [(i, int(label), row.tobytes()) for i,(label,row) in enumerate(zip(digits.target,rows))]
    for i, label, raw in by_class(data_items,3):
        img = Image.frombytes('L',(8,8),raw)
        items.append(make_asset('digits8',f'رقم {label}',img,UCI,
                                'UCI Optdigits / scikit-learn · 8×8',index=i,pixel=True))
    for key, source, credit in [('mnist',MNIST_SOURCE,'LeCun et al. · MNIST'),
                                ('optdigits',UCI,'UCI Optdigits · original 32×32')]:
        model = models[key]
        samples = [(item['id'],item['label'],bytes(item['pixels'])) for item in model['samples']]
        for i,label,raw in by_class(samples,2):
            img = Image.frombytes('L',(model['side'],model['side']),raw)
            items.append(make_asset(key,f'رقم {label}',img,source,credit,index=i,pixel=True))
    return items, make_patches(images,fashion,models)
