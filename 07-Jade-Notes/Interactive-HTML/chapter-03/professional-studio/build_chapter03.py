"""Assemble the standalone shallow-network studio without altering the base lesson."""
import argparse
import base64
import hashlib
import io
import json
import re
import subprocess
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from skimage import data

from chapter03_data import CHAPTER, CH1, CH2, HERE, train
import sys
sys.path.insert(0, str(CH1))
from offline_python import runtime_payload
from visual_gallery import PHOTOGRAPHS, photo_figure
from build_studio import json_text, payload_tags

HTML_START = "<!-- BEGIN CHAPTER 03 PROFESSIONAL STUDIO -->"
HTML_END = "<!-- END CHAPTER 03 PROFESSIONAL STUDIO -->"
CODE_START = "/* BEGIN CHAPTER 03 PROFESSIONAL STUDIO */"
CODE_END = "/* END CHAPTER 03 PROFESSIONAL STUDIO */"
BLOCKS = re.compile("|".join(re.escape(a)+r"[\s\S]*?"+re.escape(b) for a,b in (
    (HTML_START,HTML_END),(CODE_START,CODE_END)
)))


def text(path):
    return path.read_text(encoding="utf8")


def picture_arrays():
    images = {}
    for name, image in (("Coffee",data.coffee()),("Coins",data.coins())):
        dst = io.BytesIO()
        Image.fromarray(image).save(dst,"PNG",optimize=True)
        images[name] = "data:image/png;base64,"+base64.b64encode(dst.getvalue()).decode("ascii")
    return images


def make_videos(folder):
    folder.mkdir(parents=True,exist_ok=True)
    video_paths = [folder/"hinge-shift.webm",folder/"sine-approximation.webm"]
    x = np.linspace(-4,6,500)
    for mode, path in enumerate(video_paths):
        fig, ax = plt.subplots(figsize=(10,5.6),dpi=100,facecolor="#102e26")
        fig.subplots_adjust(left=.11,right=.94,bottom=.16,top=.86)
        ax.set_facecolor("#153e32")
        ax.tick_params(colors="#e8f0eb")
        ax.grid(alpha=.23)
        for spine in ax.spines.values():
            spine.set_color("#86a293")
        ax.set_xlim(-4,6)
        ax.set_ylim((-1.25,1.25) if mode else (-2,7))
        ax.set_title(("Moving one ReLU knot" if not mode else "Sine approximation with piecewise linear functions"),
                     color="#f0dc9e",loc="left",fontsize=18)
        curve, = ax.plot(x,np.zeros_like(x),color="#63dbad",lw=3)
        mark = ax.axvline(0,color="#e9c678",ls=":",lw=2) if not mode else None
        if mode:
            ax.plot(x,np.sin(x),color="#e9c678",ls="--",lw=2,label="Target")
            ax.legend(loc="upper left",labelcolor="white",facecolor="#153e32",framealpha=1)
        label = fig.text(.12,.035,"",color="#e9c678",family="monospace",fontsize=13)

        command = ["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgba","-s","1000x560",
                   "-framerate","10","-i","-","-an","-c:v","libvpx-vp9","-crf","29","-b:v","0",
                   "-threads","2","-pix_fmt","yuv420p",str(path)]
        with subprocess.Popen(command,stdin=subprocess.PIPE) as encoder:
            for frame in range(70):
                if mode:
                    n = [1,2,4,8,16][min(4,frame//14)]
                    knots=np.linspace(-4,6,n+2)
                    predicted=np.interp(x,knots,np.sin(knots))
                    label.set_text(f"Hidden units: {n:2d} | Max error on grid: {np.max(np.abs(predicted-np.sin(x))):.3f}")
                else:
                    t=-2.5+5.5*frame/69
                    predicted=.4+1.25*np.maximum(0,x-t)-.9*np.maximum(0,x-4.2)
                    mark.set_xdata([t,t])
                    label.set_text(f"Knot t = {t:+.2f} | Unit active for x > t")
                curve.set_ydata(predicted)
                fig.canvas.draw()
                encoder.stdin.write(fig.canvas.buffer_rgba())
            encoder.stdin.close()
            if encoder.wait():
                raise RuntimeError("Video encoding failed")
        plt.close(fig)
    return video_paths


def gallery():
    chosen={"coffee","coins","cell","chelsea","brick","grass"}
    tiles="".join(photo_figure(*row) for row in PHOTOGRAPHS if row[0] in chosen)
    return f"""
<section class="intro vg" id="visual-gallery">
 <h2>گالری آموزشی فصل سوم</h2>
 <p>برای نمونه‌های پیکسلی واقعی، به <a href="#ch3-benchmark">گالری آزمون مدل</a> بروید. عکس‌های زیر برای تشخیص شکل ورودی و مقایسهٔ نمایش پیکسلی و ویژگی‌ها هستند.</p>
 <div class="pro-grid">
  <article class="ch2-video"><h4>جابه‌جایی نقطهٔ شکست</h4><p>خط طلایی آستانهٔ واحد متحرک را مشخص می‌کند. برای نقاط سمت راست آستانه، سهم آن واحد به خروجی اضافه می‌شود.</p><button type="button" data-ch3-video="ch2-video-fit">پخش ویدئو</button></article>
  <article class="ch2-video"><h4>تقریب سینوس</h4><p>منحنی طلایی هدف است. با افزایش گره‌ها، درون‌یاب قطعه‌ای در این مثال به هدف نزدیک‌تر می‌شود.</p><button type="button" data-ch3-video="ch2-video-evaluate">پخش ویدئو</button></article>
 </div>
 <div class="vg-grid">{tiles}</div>
 <details class="ch2-disclosure"><summary>مجوز Fashion-MNIST</summary><pre dir="ltr">{text(CH2/"FASHION-MNIST-LICENSE.txt")}</pre></details>
 <dialog class="vg-dialog" aria-label="بزرگ‌نمایی تصویر"><button type="button" class="vg-close" aria-label="بستن">×</button><img alt=""><p class="vg-dialog-caption"></p></dialog>
</section>"""


def python_scripts():
    base = text(CH1/"offline-python.js")
    new = base.replace("#runpy","#ch3-runpy").replace("#pyeditor","#ch3-pyeditor").replace("#pyout","#ch3-pyout")
    original = base.replace("#runpy","#runpython").replace("#pyeditor","#pycode")
    original = "\n".join('    button.textContent = "اجرای Python آفلاین";' if "note.textContent" in line else line
                         for line in original.splitlines() if "const note =" not in line)
    return new+"\n"+original+"\n"


def shared_javascript():
    shared1 = text(CH1/"studio.js")
    shared2 = text(CH2/"studio.js")
    first = shared1[:shared1.index("function init(){for(let [id,c]")]
    table = shared2[shared2.index("function tableOf("):shared2.index("function regressionStudio(")]
    benchmark = shared2[shared2.index("function classifyPixels("):shared2.index("function setupChapter02(")]
    start = benchmark.index("        const masses =")
    end = benchmark.index("        const prob", start)
    benchmark = (benchmark[:start] + "        const masses = scores.map(s=>Math.exp(s-peak));" + chr(10)
                 + benchmark[end:])
    return first+"\nconst ch2=window.CHAPTER02_DATA;\n"+table+benchmark+text(HERE/"studio.js")+"\n})();\n"


def assemble(raw, pyodide_cache, fashion_cache, video_dir):
    base=BLOCKS.sub("",raw)
    digit_models, metadata, binaries = train(fashion_cache)
    css="".join(text(p) for p in (CH1/"studio.css",CH1/"visual-gallery.css",CH2/"studio.css",HERE/"studio.css"))
    js=("window.PRO_ASSETS={images:"+json_text(picture_arrays())+"};\n"
        "window.PRO_MODELS="+json_text(digit_models)+";\n"
        "window.CHAPTER02_DATA="+json_text(metadata)+";\n"
        +runtime_payload(pyodide_cache)+python_scripts()+shared_javascript()+text(CH1/"visual-gallery.js"))
    nav=text(HERE/"chapter03.html")
    content=text(HERE/"extension.html")+gallery()
    html=base.replace("</style>",CODE_START+css+CODE_END+"</style>",1)
    html=html.replace('<section class="chapter" id="unit-01"',HTML_START+nav+HTML_END+'<section class="chapter" id="unit-01"',1)
    videos=make_videos(video_dir)
    html=html.replace("</script></body></html>",CODE_START+js+CODE_END+"</script>"+HTML_START+payload_tags(binaries,videos)+HTML_END+"</body></html>",1)
    html=html.replace("<footer style=",HTML_START+content+HTML_END+"<footer style=",1)
    if BLOCKS.sub("",html)!=base or any(f'id="{name}"' not in html for name in ("ch3-study","ch3-hinges","ch3-regions")):
        raise ValueError("An insertion marker changed or the baseline was modified")
    if not 30_000_000 < len(html.encode()) < 100_000_000:
        raise ValueError("Unexpected standalone HTML size")
    report={
        "iris":metadata["iris"]["scores"],"capacity":metadata["capacity"],
        "benchmarks":{key:{k:v for k,v in entry.items() if k in ("name","side","size","accuracy","confusion","history")}
                      for key,entry in metadata["results"].items()},
        "video_bytes":{p.name:p.stat().st_size for p in videos},
    }
    return html,report


def manifest():
    path=CHAPTER/"manifest.json"
    listing=json.loads(text(path))
    names={entry["path"] for entry in listing["files"]}
    names.update("professional-studio/"+p.name for p in HERE.iterdir() if p.is_file())
    listing["version"]="1.2.0"
    listing["files"]=[]
    for name in sorted(names):
        data=(CHAPTER/name).read_bytes()
        listing["files"].append({"path":name,"bytes":len(data),"sha256":hashlib.sha256(data).hexdigest()})
    path.write_text(json.dumps(listing,ensure_ascii=False,indent=2)+"\n",encoding="utf8")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pyodide-cache",type=Path,default=Path.home()/".cache"/"chapter01-pyodide")
    parser.add_argument("--fashion-cache",type=Path,default=Path.home()/".cache"/"chapter02-fashion")
    parser.add_argument("--video-dir",type=Path,default=Path.home()/".cache"/"chapter03-videos")
    args=parser.parse_args()
    path=CHAPTER/"chapter-03.html"
    html,report=assemble(text(path),args.pyodide_cache,args.fashion_cache,args.video_dir)
    path.write_text(html,encoding="utf8")
    report["html"]={"bytes":path.stat().st_size,"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
    (HERE/"results.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
    manifest()
    print(json.dumps(report["html"]))


if __name__=="__main__":
    main()
