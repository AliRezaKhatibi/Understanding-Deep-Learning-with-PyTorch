"""Audit the submitted archives, train both networks and validate Chapter 01."""
from collections import Counter
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
CHAPTER = ROOT / "07-Jade-Notes/Interactive-HTML/chapter-01"
STUDIO = CHAPTER / "professional-studio"
WORK = Path("/tmp/chapter01-intake")
REPORT = WORK / "report.json"
ARCHIVES = {
    "Chapter01_Professional_Studio_Development.zip": "ba60cc6e9e34357298e2eab7f7222044e52999a8a0a4087f2c03d670446a507d",
    "mnist-master.zip": "6d2d83c962c8198baee0d2abb35cce1c35088c9ae4540e65fe5b682f69bfc129",
    "optical+recognition+of+handwritten+digits.zip": "0d7b054fea010270e9b3f06411c654c5e59547732ad626381980baffe0a23fb0",
}
DATA_FILES = {
    "mnist-master.zip": {
        "train-images-idx3-ubyte.gz", "train-labels-idx1-ubyte.gz",
        "t10k-images-idx3-ubyte.gz", "t10k-labels-idx1-ubyte.gz",
    },
    "optical+recognition+of+handwritten+digits.zip": {
        "optdigits-orig.tra.Z", "optdigits-orig.windep.Z",
    },
}
MARKER = re.compile(rb"\n/\* BEGIN CHAPTER 01 PROFESSIONAL STUDIO \*/[\s\S]*?/\* END CHAPTER 01 PROFESSIONAL STUDIO \*/\n")
GALLERY_BLOCKS = re.compile(
    rb"<!-- BEGIN CHAPTER 01 VISUAL GALLERY -->[\s\S]*?<!-- END CHAPTER 01 VISUAL GALLERY -->"
    rb"|/\* BEGIN CHAPTER 01 VISUAL GALLERY \*/[\s\S]*?/\* END CHAPTER 01 VISUAL GALLERY \*/"
)
report = {"stage": "intake", "archives": {}, "checks": []}


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def check(name, passed):
    report["checks"].append({"name": name, "pass": bool(passed)})
    if not passed:
        raise AssertionError(name)


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def python(*args):
    print("RUN", *args, flush=True)
    subprocess.run([sys.executable, *map(str, args)], cwd=ROOT, check=True)


def audit_archives(data):
    data.mkdir(exist_ok=True)
    for name, expected in ARCHIVES.items():
        path = ROOT / "temp" / name
        actual = sha256(path)
        check(f"{name} pinned SHA-256", actual == expected)
        with zipfile.ZipFile(path) as archive:
            members = archive.infolist()
            check(f"{name} safe unique members", len({m.filename for m in members}) == len(members) and all(
                not PurePosixPath(m.filename).is_absolute()
                and ".." not in PurePosixPath(m.filename).parts
                and "\\" not in m.filename
                and not stat.S_ISLNK(m.external_attr >> 16)
                for m in members
            ))
            check(f"{name} CRC", archive.testzip() is None)
            needed = DATA_FILES.get(name, set())
            selected = [m for m in members if PurePosixPath(m.filename).name in needed and not m.is_dir()]
            check(f"{name} expected inputs", Counter(PurePosixPath(m.filename).name for m in selected) == Counter(needed))
            for member in selected:
                with archive.open(member) as source, (data / PurePosixPath(member.filename).name).open("wb") as target:
                    shutil.copyfileobj(source, target)
            entry = {"sha256": actual, "bytes": path.stat().st_size, "members": archive.namelist()}
            report["archives"][name] = entry
    write_json(REPORT, report)


def validate_models(models):
    import numpy as np

    settings = {"optdigits": (32, 1741, 193, 1797), "mnist": (28, 54000, 6000, 10000)}
    parity = {}
    for name, (side, train, validation, test) in settings.items():
        model = models[name]
        check(f"{name} input and network sizes", model["side"] == side and model["architecture"] == [side * side, 64, 32, 10])
        check(f"{name} official and validation split counts",
              (model["train_count"], model["validation_count"], model["test_count"]) == (train, validation, test))
        confusion = model["confusion"]
        correct = sum(row[i] for i, row in enumerate(confusion))
        check(f"{name} independent test confusion counts", sum(map(sum, confusion)) == test)
        check(f"{name} independent accuracy agrees with confusion matrix", abs(correct / test - model["test_accuracy"]) < 1e-6 and correct / test >= .80)
        check(f"{name} 15 epochs with finite recorded metrics", len(model["history"]) == 15 and
              all(0 <= h["val_accuracy"] <= 1 and 0 <= h["loss"] < float("inf") for h in model["history"]))
        samples = model["samples"]
        check(f"{name} native held-out examples", len({s["id"] for s in samples}) == 200 and
              Counter(s["label"] for s in samples) == Counter({i: 20 for i in range(10)}) and
              all(len(s["pixels"]) == side * side and len(s["logits"]) == 10 for s in samples))
        inputs = np.asarray([s["pixels"] for s in samples], dtype=np.float64) / 255
        actual = inputs
        for layer_number, layer in enumerate(model["layers"]):
            actual = actual @ np.asarray(layer["w"]).T + np.asarray(layer["b"])
            if layer_number < len(model["layers"]) - 1:
                actual = np.maximum(0, actual)
        logits = np.asarray([s["logits"] for s in samples])
        largest_error = float(np.max(np.abs(actual - logits)))
        check(f"{name} serialized weights reproduce all 200 PyTorch logits", largest_error < 0.0001)
        check(f"{name} serialized weights reproduce all 200 predicted classes",
              np.array_equal(actual.argmax(axis=1), logits.argmax(axis=1)))
        if name == "optdigits":
            blocks = inputs.reshape(-1, side // 4, 4, side // 4, 4)
            check("Optdigits bitmaps contain within-block variation", np.any(np.ptp(blocks, axis=(2, 4)) > 0))
        parity[name] = {"samples": len(samples), "max_logit_error": largest_error}
    report["serialized_weight_parity"] = parity
    report["models"] = {
        name: {key: value for key, value in model.items() if key not in {"layers", "samples"}}
        for name, model in models.items()
    }


def refresh_manifest():
    path = CHAPTER / "manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    entries = {item["path"]: item for item in manifest["files"]}
    files = [CHAPTER / name for name in (
        "chapter-01.html", "upgrade.py", "test_lab_enhancement.py", "README.md", "CONTENT_COVERAGE.md"
    )]
    files += sorted(p for p in STUDIO.iterdir() if p.is_file())
    for file in files:
        name = file.relative_to(CHAPTER).as_posix()
        entries[name] = {"path": name, "bytes": file.stat().st_size, "sha256": sha256(file)}
    manifest.update(version="1.3.0-rc1", files=list(entries.values()))
    write_json(path, manifest)


def main():
    WORK.mkdir(exist_ok=True)
    audit_archives(WORK / "data")
    models_path = STUDIO / "digit-models.json"
    html = CHAPTER / "chapter-01.html"
    baseline, count = MARKER.subn(b"", GALLERY_BLOCKS.sub(b"", html.read_bytes()))
    check("unambiguous existing professional extension", count in (0, 2))

    report["stage"] = "training"
    python(STUDIO / "train_digits.py", "--data", WORK / "data", "--epochs", "15", "--out", models_path)
    validate_models(json.loads(models_path.read_text(encoding="utf-8")))
    report["stage"] = "browser"
    cache = WORK / "pyodide"
    python(STUDIO / "build_studios.py", "--chapter", html, "--runtime-cache", cache, "--out", html)
    check("all prior chapter bytes preserved", MARKER.sub(b"", GALLERY_BLOCKS.sub(b"", html.read_bytes())) == baseline)
    check("23 original lab IDs", len(re.findall(rb'id="(?:lab|real)-[^"]+"', baseline)) == 23)

    rebuilt = WORK / "rebuilt.html"
    python(STUDIO / "build_studios.py", "--chapter", html, "--runtime-cache", cache, "--out", rebuilt)
    check("byte-for-byte deterministic rebuild", rebuilt.read_bytes() == html.read_bytes())
    evidence = CHAPTER / "validation-latest"
    python(STUDIO / "test_studios.py", html, "--out", evidence / "professional")
    python(CHAPTER / "test_lab_enhancement.py")
    report["browser"] = json.loads((evidence / "professional/browser-report.json").read_text())
    report["legacy"] = json.loads((evidence / "browser-report.json").read_text())
    report["html"] = {"bytes": html.stat().st_size, "sha256": sha256(html)}
    report["stage"] = "static verification"
    refresh_manifest()
    python("-m", "pytest", "-q", "tests/test_english.py", "tests/test_interactive_editorial_revision.py", "tests/test_interactive_integrity.py")
    report["stage"] = "validated"
    write_json(STUDIO / "intake-report.json", report)
    refresh_manifest()
    write_json(REPORT, report)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        report["error"] = str(error)
        write_json(REPORT, report)
        raise
