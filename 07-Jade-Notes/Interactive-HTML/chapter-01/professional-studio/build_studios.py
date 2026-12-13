"""Produce the offline preview, or integrate into the existing course HTML (without deleting prior content)."""
from pathlib import Path
import argparse, base64, io, json, re, hashlib
from PIL import Image
from build_teaching import integrate_teaching
from offline_python import runtime_payload
from visual_gallery import integrate_gallery
from skimage import data
from sklearn.datasets import load_iris
P=Path(__file__).resolve().parent

def assets():
 images={}
 for name,array in [('Coffee',data.coffee()),('Coins',data.coins())]:
  b=io.BytesIO();Image.fromarray(array).save(b,format='PNG');images[name]='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
 return {'images':images,'iris':load_iris().data.tolist()}
def blocks(model, runtime_cache):
 models=json.loads(model.read_text()) if model.exists() else None
 runtime = ""
 if runtime_cache is not None:
  runtime = runtime_payload(runtime_cache) + (P / "offline-python.js").read_text(encoding="utf-8")
 return ('\n/* BEGIN CHAPTER 01 PROFESSIONAL STUDIO */\n'+(P/'studio.css').read_text()+'\n/* END CHAPTER 01 PROFESSIONAL STUDIO */\n','\n/* BEGIN CHAPTER 01 PROFESSIONAL STUDIO */\nwindow.PRO_ASSETS='+json.dumps(assets(),separators=(',',':'))+';\nwindow.PRO_MODELS='+json.dumps(models,separators=(',',':'))+';\n'+(P/'studio.js').read_text()+'\n'+runtime+'\n/* END CHAPTER 01 PROFESSIONAL STUDIO */\n')
def integrate(html, model, runtime_cache=None):
 css,js=blocks(model, runtime_cache);start='/* BEGIN CHAPTER 01 PROFESSIONAL STUDIO */';end='/* END CHAPTER 01 PROFESSIONAL STUDIO */';html=re.sub(r'\n'+re.escape(start)+r'[\s\S]*?'+re.escape(end)+r'\n','',html)
 if '</style>' not in html or '</script>' not in html:raise ValueError('Original chapter style/script anchors not found')
 result=html.replace('</style>',css+'</style>',1);pos=result.rfind('</script>');result=result[:pos]+js+result[pos:]
 assert result.replace(css,'',1).replace(js,'',1)==html
 return result
IDS=['lab-rule','lab-reg','lab-cls','lab-cluster','lab-mask','lab-gen','lab-inpaint','lab-latent','lab-rl','lab-shift','lab-neuron','lab-gd','lab-split','lab-overfit','lab-token','lab-network','lab-depth','real-iris','real-digits','real-pixel','real-coins','real-restore','real-light']
def preview():
 # This independent preview is not the original course chapter.
 sections=''.join(f'<article id="{i}" class="preview-lab"></article>' for i in ['real-digits','lab-mask','real-pixel']+[x for x in IDS if x not in ('real-digits','lab-mask','real-pixel')])
 return '''<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>آکادمی رویش AI | پیش‌نمایش استودیوها</title><style>body{background:#132720;color:#e9f0eb;font:16px Tahoma,Arial,sans-serif;margin:0;line-height:1.8}main{max-width:1250px;margin:auto;padding:16px}header{padding:24px;border:1px solid #c9a65b88;border-radius:20px;background:#1c352b}header h1{color:#8fd6bf;font-size:clamp(22px,4vw,34px)}a{color:#a0dfc8}button,select,input{color-scheme:dark}h3{color:#94d9c1}.preview-lab{scroll-margin-top:10px}</style></head><body><main><header><small>آکادمی رویش AI · XVARNA</small><h1>فصل ۰۱ | پیش‌نمایش استودیوهای حرفه‌ای</h1><p>بستهٔ مستقل برای بررسی رابط جدید؛ جایگزین جزوه کامل نیست. نمونه‌های واقعی تصاویر و Iris تعبیه شده‌اند. مدل ارقام فقط در صورت آموزش و وجود خروجی واقعی فعال می‌شود.</p><nav><a href="#real-digits">ارقام</a> · <a href="#lab-mask">قطعه‌بندی</a> · <a href="#real-pixel">تنسور RGB</a> · <a href="#lab-reg">معادلات تعاملی</a></nav></header>'''+sections+'''</main><script>/* offline */</script></body></html>'''
def main():
 ap = argparse.ArgumentParser()
 ap.add_argument('--chapter', type=Path)
 ap.add_argument('--models', type=Path, default=P / 'digit-models.json')
 ap.add_argument('--runtime-cache', type=Path, default=Path.home() / '.cache' / 'chapter01-pyodide')
 ap.add_argument('--out', type=Path, default=P / 'preview.html')
 ap.add_argument('--gallery-only', action='store_true', help='Add or refresh the gallery in a built chapter')
 a = ap.parse_args()
 base = a.chapter.read_text(encoding='utf-8') if a.chapter else preview()
 if a.gallery_only and not a.chapter:
  ap.error('--gallery-only requires --chapter')
 html = base if a.gallery_only else integrate(base, a.models, a.runtime_cache if a.chapter else None)
 if a.chapter:
  models = json.loads(a.models.read_text(encoding='utf-8')) if a.models.exists() else None
  html = integrate_gallery(html, models)
  if models:
   html = integrate_teaching(html, models)
 a.out.write_text(html, encoding='utf-8')
 print(a.out, len(html.encode()), hashlib.sha256(html.encode()).hexdigest())


if __name__ == '__main__':
 main()
