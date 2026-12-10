"""Gated intake of user-uploaded archives; train on official splits; publish only after validation."""
from pathlib import Path
import base64, hashlib, json, os, re, shutil, subprocess, sys, tempfile, zipfile

ROOT = Path(__file__).resolve().parents[1]
TEMP = ROOT / "temp"
OUT = Path("/tmp/chapter01-intake")
OUT.mkdir(exist_ok=True)
REPORT = OUT / "report.json"
report = {"stage": "intake", "archives": {}, "checks": []}

def persist():
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

def check(name, value):
    report["checks"].append({"name": name, "pass": bool(value)})
    persist()
    if not value:
        raise AssertionError(name)

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def run(*args, cwd=ROOT):
    print("RUN", *map(str, args), flush=True)
    subprocess.run(list(map(str, args)), cwd=cwd, check=True)

def archive(path, target):
    check("archive exists: " + path.name, path.is_file())
    with zipfile.ZipFile(path) as z:
        check("CRC verified: " + path.name, z.testzip() is None)
        names = z.namelist()
        check("safe paths: " + path.name, all(not Path(n).is_absolute() and ".." not in Path(n).parts for n in names))
        check("archive expansion bounded: " + path.name, sum(i.file_size for i in z.infolist()) < 200_000_000)
        z.extractall(target)
    report["archives"][path.name] = {"bytes": path.stat().st_size, "sha256": digest(path), "members": names}
    persist()

def copy_one(root, name, dst):
    matches = [p for p in root.rglob(name) if p.is_file()]
    check("unique required file: " + name, len(matches)==1)
    shutil.copyfile(matches[0], dst / name)

def refresh_manifest(base):
    manifest = base / "manifest.json"
    m = json.loads(manifest.read_text())
    by = {v["path"]: v for v in m["files"]}
    files = [base/"README.md", base/"CONTENT_COVERAGE.md", base/"test_lab_enhancement.py"]
    files += [p for p in (base/"professional-studio").iterdir() if p.is_file()]
    for p in files:
        name = p.relative_to(base).as_posix()
        by[name] = {"path":name,"bytes":p.stat().st_size,"sha256":digest(p)}
    m["files"] = list(by.values())
    manifest.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    for p in [base/"chapter-01.html", base/"upgrade.py", *files]:
        item = by[p.relative_to(base).as_posix()]
        check("manifest: "+item["path"], item["bytes"]==p.stat().st_size and item["sha256"]==digest(p))

def main():
    archive(TEMP/"Chapter01_Professional_Studio_Development.zip", OUT/"package")
    archive(TEMP/"mnist-master.zip", OUT/"mnist")
    archive(TEMP/"optical+recognition+of+handwritten+digits.zip", OUT/"optdigits")
    work=OUT/"work"
    shutil.copytree(OUT/"package"/"chapter01_pro",work,dirs_exist_ok=True)
    data=work/"data"
    data.mkdir(exist_ok=True)
    for name in ("optdigits-orig.tra.Z","optdigits-orig.windep.Z"):
        copy_one(OUT/"optdigits",name,data)
    for name in ("train-images-idx3-ubyte.gz","train-labels-idx1-ubyte.gz","t10k-images-idx3-ubyte.gz","t10k-labels-idx1-ubyte.gz"):
        copy_one(OUT/"mnist",name,data)
    report["stage"]="training";persist()
    run(sys.executable,work/"train_digits.py","--data",data,"--epochs","15","--out",work/"digit-models.json")
    models=json.loads((work/"digit-models.json").read_text())
    for key,side in (("optdigits",32),("mnist",28)):
        m=models[key]
        check(key+" native dimensions",m["side"]==side and m["architecture"]==[side*side,64,32,10])
        check(key+" trained history",len(m["history"])==15 and all(0<=x["val_accuracy"]<=1 and x["loss"]>=0 for x in m["history"]))
        check(key+" independent test counts",sum(map(sum,m["confusion"]))==m["test_count"])
        check(key+" test accuracy matches confusion",abs(sum(m["confusion"][i][i] for i in range(10))/m["test_count"]-m["test_accuracy"])<1e-6)
        check(key+" model has nontrivial accuracy",m["test_accuracy"]>=.80)
        check(key+" 200 held-out original bitmaps",len(m["samples"])==200 and all(len(s["pixels"])==side*side and len(s["logits"])==10 for s in m["samples"]))
        check(key+" not enlarged 8x8",any(any(len(set(s["pixels"][(y+j)*side+x+k] for j in range(4) for k in range(4)))>1 for y in range(0,side-3,4) for x in range(0,side-3,4)) for s in m["samples"]))
    report["models"]={k:{x:m[x] for x in ("side","architecture","train_count","validation_count","test_count","test_accuracy","source_hashes","torch_version","history","confusion")} for k,m in models.items()}
    report["stage"]="browser";persist()
    # Use Playwright's installed Chromium, not a distro-specific executable path.
    test=work/"test_studios.py"
    source=test.read_text()
    source=source.replace("executable_path='/usr/bin/chromium',","")
    source=source.replace("page.set_content((P/'preview.html').read_text(encoding='utf-8'))","page.goto((P/'preview.html').as_uri())")
    source=source.replace("'scope':'offline independent preview; no trained model payload present; original chapter integration not tested'","'scope':'offline trained-model studio browser validation'")
    # Add actual inference parity checks and data switching on real DOM; compare rounded UI to PyTorch logits.
    anchor=" page.set_viewport_size("
    additional="""
 digit=page.locator('#real-digits [data-studio=digits]')
 check('trained model studio active',digit.locator('.pro-warning').count()==0)
 for key,side in [('optdigits',32),('mnist',28)]:
  digit.locator('select').first.select_option(key)
  c=digit.locator('canvas').first
  check(key+' native input canvas',c.evaluate('(e)=>[e.width,e.height]')==[side,side])
  for sample in [0,19,40,120,199]:
   digit.locator('input[type=range]').first.evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input"))}',sample)
   expected=page.evaluate('([k,j])=>{let s=window.PRO_MODELS[k].samples[j];return {pixels:s.pixels,cls:s.logits.indexOf(Math.max(...s.logits)),p:100/ s.logits.reduce((a,v)=>a+Math.exp(v-Math.max(...s.logits)),0)}}',[key,sample])
   check(key+' actual original pixel values',c.evaluate('(e)=>{let a=e.getContext("2d").getImageData(0,0,e.width,e.height).data;return Array.from(a).filter((_,j)=>j%4===0)}')==expected['pixels'])
   result=digit.locator('.pro-metrics').first.locator('div').all()
   check(key+' PyTorch / JS argmax parity',int(result[2].locator('strong').inner_text())==expected['cls'])
   check(key+' PyTorch / JS softmax parity',abs(float(result[3].locator('strong').inner_text().rstrip('%'))-expected['p'])<0.01)
  digit.get_by_role('button',name='بوم خالی',exact=True).click()
  check(key+' blank edit',c.evaluate('(e)=>Array.from(e.getContext("2d").getImageData(0,0,e.width,e.height).data).every((v,j)=>j%4===3||v===0)'))
  digit.get_by_role('button',name='نمونه اصلی',exact=True).click()
  with page.expect_download() as downloaded:digit.get_by_role('button',name='PNG واقعی',exact=True).click()
  check(key+' native PNG export',struct.unpack('>II',Path(downloaded.value.path()).read_bytes()[16:24])==(side,side))
"""
    assert anchor in source
    source=source.replace(anchor,additional+anchor,1)
    test.write_text(source,encoding="utf-8")
    # Ensure full source can rebuild the HTML before integration.
    run(sys.executable,work/"build_studios.py")
    run(sys.executable,test)
    preview_evidence=json.loads((work/"validation.json").read_text())
    check("trained standalone preview passed",all(x["passed"] for x in preview_evidence["checks"]) and not preview_evidence["errors"])
    report["preview_browser_checks"]=len(preview_evidence["checks"]);persist()
    base=ROOT/"07-Jade-Notes/Interactive-HTML/chapter-01"
    old=(base/"chapter-01.html").read_bytes()
    report["stage"]="integration";persist()
    run(sys.executable,work/"apply_to_repo.py",ROOT)
    dst=base/"professional-studio"
    integrated=(base/"chapter-01.html").read_bytes()
    stripped=re.sub(rb'\n/\* BEGIN CHAPTER 01 PROFESSIONAL STUDIO \*/[\s\S]*?/\* END CHAPTER 01 PROFESSIONAL STUDIO \*/\n',b'',integrated)
    check("exact prior chapter retained",stripped==old)
    check("all original lab IDs retained",len(re.findall(rb'id="(?:lab|real)-[^"]+"',old))==23 and len(re.findall(rb'id="(?:lab|real)-[^"]+"',integrated))==23)
    # Test the actual integrated HTML, not only the independent preview.
    shutil.copyfile(base/"chapter-01.html",work/"preview.html")
    run(sys.executable,test)
    fresh=json.loads((work/"validation.json").read_text())
    check("integrated browser passed",all(x["passed"] for x in fresh["checks"]) and not fresh["errors"])
    report["integrated_browser_checks"]=len(fresh["checks"])
    shutil.copyfile(work/"validation.json",dst/"validation-integrated.json")
    # Old controls are intentionally collapsed by the new runtime; expand them only in regression test.
    legacy=base/"test_lab_enhancement.py"
    txt=legacy.read_text()
    # Match the actual test statement by line rather than relying on formatting.
    lines=txt.splitlines(keepends=True)
    matches=[i for i,line in enumerate(lines) if "page.wait_for_function" in line and "lx-panel" in line]
    check("legacy regression anchor",len(matches)==1)
    i=matches[0];indent=lines[i][:len(lines[i])-len(lines[i].lstrip())]
    lines.insert(i+1,indent+"page.evaluate(\"document.querySelectorAll('.pro-old').forEach(e=>e.open=true)\")\n")
    legacy.write_text("".join(lines),encoding="utf-8")
    run(sys.executable,legacy)
    legacy_report=json.loads((base/"validation-latest/browser-report.json").read_text())
    check("legacy browser regression",all(x["pass"] for x in legacy_report["checks"]) and not legacy_report["errors"])
    report["legacy_browser_checks"]=len(legacy_report["checks"])
    shutil.copyfile(base/"validation-latest/browser-report.json",dst/"validation-legacy.json")
    # Verify existing rebuild adapter generates the identical integrated artifact from the preserved baseline.
    (work/"baseline.html").write_bytes(old)
    run(sys.executable,dst/"build_studios.py","--chapter",work/"baseline.html","--out",work/"rebuilt.html")
    check("deterministic professional extension rebuild",(work/"rebuilt.html").read_bytes()==integrated)
    doc=base/"README.md"
    summary="\n\n## Professional Studio — v1.3.0-rc1\n\n"
    summary+="Native 32×32 UCI Optdigits and native 28×28 MNIST, independently trained MLPs with 15 epochs and validation-only checkpoint selection. Actual held-out evaluation:\n\n"
    summary+="| Model | Train | Validation | Test | Test accuracy |\n|---|---:|---:|---:|---:|\n"
    for k,m in models.items():
        summary+=f"| {k} | {m['train_count']} | {m['validation_count']} | {m['test_count']} | {m['test_accuracy']:.4%} |\n"
    summary+=f"\nIntegrated browser: {report['integrated_browser_checks']} checks; legacy browser: {report['legacy_browser_checks']} checks. All old content remains embedded; legacy controls are expandable. 23 formula studios include direct parameter editing and live sensitivity plots, independent of legacy controls. Native image selection, RGB/Y matrices and mask PNG operate offline. Full source-book equation coverage remains unverified; no Stable claim. Source, weights and reports in professional-studio/.\n"
    doc.write_text(doc.read_text()+summary,encoding="utf-8")
    coverage=base/"CONTENT_COVERAGE.md"
    coverage.write_text(coverage.read_text()+"\n\n## Professional Studio revision\n\n"+summary,encoding="utf-8")
    for path in [ROOT/"README.md",base.parent/"README.md"]:
        text=path.read_text()
        text=text.replace("Session 01 / Chapter 01 (v1.2.0-rc1)","Session 01 / Chapter 01 (v1.3.0-rc1)").replace("**Session 01 — v1.2.0-rc1 lab extension (base v1.1.0).**","**Session 01 — v1.3.0-rc1 professional studios.**")
        path.write_text(text,encoding="utf-8")
    quality=base.parent/"QUALITY_STANDARD.md"
    quality.write_text(quality.read_text()+"\n\n## Professional studio standard\n\nUse native dataset resolution rather than enlarged low-resolution samples; report distinct train/validation/test counts, actual trained weights, inference parity, and attribution. Place new primary image/equation controls first; retain legacy functionality. Editable MathML parameters must change numerical results and sensitivity plots. Provide local pixel matrices and complete channel CSV, full native mask PNG, and explicit distinction between manually selected/threshold masks and trained output.\n",encoding="utf-8")
    studio_readme=dst/"README.md"
    studio_readme.write_text(studio_readme.read_text()+summary,encoding="utf-8")
    report["stage"]="static verification";persist()
    shutil.copyfile(REPORT,dst/"intake-report.json")
    refresh_manifest(base)
    run(sys.executable,"-m","pytest","-q","tests/test_interactive_editorial_revision.py","tests/test_interactive_integrity.py")
    report["stage"]="validated";persist()
    shutil.copyfile(REPORT,dst/"intake-report.json")
    refresh_manifest(base)
    # refresh_manifest logs extra checks into report outside repo; the published report remains immutable.
    print(json.dumps({"stage":report["stage"],"models":{k:v["test_accuracy"] for k,v in models.items()},"integrated_browser_checks":report["integrated_browser_checks"],"legacy_browser_checks":report["legacy_browser_checks"]},ensure_ascii=False))

if __name__=="__main__":
    try: main()
    except Exception as e:
        report["error"]=str(e);persist();raise
