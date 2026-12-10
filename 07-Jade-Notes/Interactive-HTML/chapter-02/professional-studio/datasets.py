"""Train the chapter's real-data examples and index sealed benchmark test sets."""
import base64
import gzip
import hashlib
import json
import struct
import subprocess
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

import numpy as np
from sklearn.datasets import load_diabetes
from sklearn.linear_model import SGDClassifier
from sklearn.metrics import confusion_matrix, log_loss
from sklearn.model_selection import train_test_split
from threadpoolctl import threadpool_limits

CHAPTER = Path(__file__).resolve().parents[1]
ROOT = CHAPTER.parents[2]
CH1 = CHAPTER.parent / "chapter-01" / "professional-studio"
FASHION_SOURCE = "https://raw.githubusercontent.com/zalandoresearch/fashion-mnist/b2617bb6d3ffa2e429640350f613e3291e10b141/"
FASHION = {
    "train-images-idx3-ubyte.gz": "3aede38d61863908ad78613f6a32ed271626dd12800ba2636569512369268a84",
    "train-labels-idx1-ubyte.gz": "a04f17134ac03560a47e3764e11b92fc97de4d1bfaf8ba1a3aa29af54cc90845",
    "t10k-images-idx3-ubyte.gz": "346e55b948d973a97e58d2351dde16a484bd415d4595297633bb08f03db6a073",
    "t10k-labels-idx1-ubyte.gz": "67da17c76eaffca5446c3361aaab5c3cd6d1c2608764d35dfb1850b086bf8dd5",
}
ARCHIVES = {
    "mnist-master.zip": "6d2d83c962c8198baee0d2abb35cce1c35088c9ae4540e65fe5b682f69bfc129",
    "optical+recognition+of+handwritten+digits.zip": "0d7b054fea010270e9b3f06411c654c5e59547732ad626381980baffe0a23fb0",
}
SEED = 42


def verify(raw, expected, name):
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f"SHA-256 mismatch: {name}")
    return raw


def archive_member(filename, member):
    archive = ROOT / "temp" / filename
    verify(archive.read_bytes(), ARCHIVES[filename], filename)
    with ZipFile(archive) as zipped:
        match, = (name for name in zipped.namelist() if name.split("/")[-1] == member)
        return zipped.read(match)


def fashion_file(cache, filename):
    path = cache / filename
    if path.exists():
        return verify(path.read_bytes(), FASHION[filename], filename)
    with urlopen(FASHION_SOURCE + "data/fashion/" + filename, timeout=60) as response:
        raw = verify(response.read(), FASHION[filename], filename)
    cache.mkdir(parents=True, exist_ok=True)
    path.write_bytes(raw)
    return raw


def idx(images, labels):
    images, labels = gzip.decompress(images), gzip.decompress(labels)
    magic, n, h, w = struct.unpack_from(">IIII", images)
    label_magic, label_count = struct.unpack_from(">II", labels)
    if (magic, label_magic, label_count, h, w) != (2051, 2049, n, 28, 28):
        raise ValueError("Invalid image or label header")
    return np.frombuffer(images[16:], dtype=np.uint8).reshape(n, h * w), np.frombuffer(labels[8:], dtype=np.uint8)


def mnist_test():
    first = "t10k-images-idx3-ubyte.gz"
    second = "t10k-labels-idx1-ubyte.gz"
    return idx(*(archive_member("mnist-master.zip", name) for name in (first, second)))


def optdigits_test():
    raw = archive_member("optical+recognition+of+handwritten+digits.zip", "optdigits-orig.windep.Z")
    lines = subprocess.run(["gzip", "-dc"], input=raw, check=True, capture_output=True).stdout.decode().splitlines()
    images, labels = [], []
    i = 0
    while i + 32 < len(lines):
        block = [line.strip() for line in lines[i:i+32]]
        answer = lines[i+32].strip()
        if all(len(line) == 32 and set(line) <= {"0", "1"} for line in block) and answer in set("0123456789"):
            images.append([255 * int(bit) for line in block for bit in line])
            labels.append(int(answer))
            i += 33
        else:
            i += 1
    if len(labels) != 1797:
        raise ValueError(f"Unexpected Optdigits test count: {len(labels)}")
    return np.asarray(images, np.uint8), np.asarray(labels, np.uint8)


def base64_pixels(arr):
    return base64.b64encode(arr.tobytes()).decode("ascii")


def evaluate(matrix, test, labels):
    activations = test.astype(np.float64) / 255
    for index, layer in enumerate(matrix):
        activations = activations @ np.asarray(layer["w"]).T + np.asarray(layer["b"])
        if index + 1 < len(matrix):
            activations = np.maximum(activations, 0)
    choices = np.argmax(activations, axis=1)
    confusion = confusion_matrix(labels, choices, labels=range(10))
    return choices, confusion


def train_fashion(cache):
    data = lambda s: fashion_file(cache, s)
    train, target = idx(data("train-images-idx3-ubyte.gz"), data("train-labels-idx1-ubyte.gz"))
    test, truth = idx(data("t10k-images-idx3-ubyte.gz"), data("t10k-labels-idx1-ubyte.gz"))
    train_set, validation_set = train_test_split(np.arange(len(target)), test_size=6000, random_state=SEED, stratify=target)
    x = train.astype(np.float32) / 255
    model = SGDClassifier(loss="log_loss", alpha=0.0001, random_state=SEED, shuffle=False, learning_rate="optimal")
    history = []
    rng = np.random.default_rng(SEED)
    for epoch in range(1, 13):
        order = rng.permutation(train_set)
        model.partial_fit(x[order], target[order], classes=np.arange(10))
        history.append({
            "epoch": epoch,
            "accuracy": float(model.score(x[validation_set], target[validation_set])),
            "loss": float(log_loss(target[validation_set], model.predict_proba(x[validation_set]), labels=range(10))),
        })
    layers = [{"w": model.coef_.tolist(), "b": model.intercept_.tolist()}]
    return layers, (test, truth), history


def benchmark_sets(cache):
    digit_models = json.loads((CH1 / "digit-models.json").read_text(encoding="utf-8"))
    fashion_model, fashion_data, history = train_fashion(cache)
    meta = {
        "mnist": ("MNIST", 28, mnist_test(), digit_models["mnist"]["layers"], [str(i) for i in range(10)]),
        "optdigits": ("Optdigits", 32, optdigits_test(), digit_models["optdigits"]["layers"], [str(i) for i in range(10)]),
        "fashion": ("Fashion-MNIST", 28, fashion_data, fashion_model,
                    ["تی‌شرت", "شلوار", "پلیور", "پیراهن", "کت", "صندل", "بلوز", "کفش ورزشی", "کیف", "نیم‌بوت"]),
    }
    results, model_layers, binary = {}, {}, {}
    for key, (name, side, (images, labels), layers, names) in meta.items():
        predictions, confusion = evaluate(layers, images, labels)
        if key in digit_models and confusion.tolist() != digit_models[key]["confusion"]:
            raise ValueError(f"{key}: full test results differ from chapter 1")
        examples = [int(np.flatnonzero(labels == i)[0]) for i in range(10)]
        examples.extend(np.flatnonzero(predictions != labels)[:2].tolist())
        results[key] = {
            "name": name, "side": side, "size": len(labels), "classes": names,
            "gallery": examples, "accuracy": float(np.mean(predictions == labels)),
            "confusion": confusion.tolist(),
            "history": history if key == "fashion" else [],
            "training": {"fashion": 54000, "mnist": 54000, "optdigits": 1741}[key],
            "validation": {"fashion": 6000, "mnist": 6000, "optdigits": 193}[key],
        }
        model_layers[key] = layers
        binary[key] = {
            "pixels": base64_pixels(images), "labels": base64_pixels(labels),
            "prediction": base64_pixels(predictions.astype(np.uint8)),
        }
    return digit_models, results, model_layers, binary


def regression_sets():
    rows = load_diabetes(scaled=False)
    initial, test = train_test_split(np.arange(len(rows.target)), test_size=0.20, random_state=SEED)
    train, val = train_test_split(initial, test_size=0.25, random_state=SEED)
    split = np.zeros(len(rows.target), dtype=np.uint8)
    split[val], split[test] = 1, 2
    x, y = rows.data, rows.target
    norm_mean = x[train].mean(axis=0)
    norm_sd = x[train].std(axis=0)
    design = np.column_stack((np.ones(len(x)), (x - norm_mean) / norm_sd))
    coefficients = np.linalg.lstsq(design[train], y[train], rcond=None)[0]
    predictions = design @ coefficients
    baseline = np.full(len(y), y[train].mean())
    report = {}
    for key, idxs in zip(("train", "validation", "test"), (train, val, test)):
        report[key] = {
            "count": len(idxs),
            "model": float(np.mean((predictions[idxs] - y[idxs]) ** 2)),
            "baseline": float(np.mean((baseline[idxs] - y[idxs]) ** 2)),
        }
    return {
        "features": list(rows.feature_names),
        "x": x.tolist(), "y": y.tolist(), "split": split.tolist(),
        "multivariate": {"coefficients": coefficients.tolist(), "report": report,
                         "mean": norm_mean.tolist(), "scale": norm_sd.tolist()},
    }


def build_data(cache):
    with threadpool_limits(limits=1):
        return benchmark_sets(cache), regression_sets()
