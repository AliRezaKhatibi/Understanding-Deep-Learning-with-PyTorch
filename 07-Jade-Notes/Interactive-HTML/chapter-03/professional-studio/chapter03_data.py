"""Measure shallow network behaviour with isolated validation and test data."""
import json
import sys
from pathlib import Path

import numpy as np
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
CHAPTER = HERE.parent
INTERACTIVE = CHAPTER.parent
CH1 = INTERACTIVE / "chapter-01" / "professional-studio"
CH2 = INTERACTIVE / "chapter-02" / "professional-studio"
sys.path.insert(0, str(CH2))
from datasets import base64_pixels, evaluate, fashion_file, idx, mnist_test, optdigits_test

SEED = 42
CLASSES = np.arange(10)


def pack_layers(model):
    return [{"w": weights.T.tolist(), "b": bias.tolist()}
            for weights, bias in zip(model.coefs_, model.intercepts_)]


def fashion_models(cache):
    def fetch(stem):
        return idx(*(fashion_file(cache, stem+suffix) for suffix in ("-images-idx3-ubyte.gz", "-labels-idx1-ubyte.gz")))
    raw, labels = fetch("train")
    test = fetch("t10k")
    train_ids, validation_ids = train_test_split(
        np.arange(len(labels)), test_size=6000, random_state=SEED, stratify=labels
    )
    x = raw.astype(np.float32) / 255
    by_width = {}
    for width in (16, 64):
        model = MLPClassifier(
            hidden_layer_sizes=(width,), random_state=SEED, activation="relu",
            solver="adam", learning_rate_init=.001, batch_size=256, shuffle=False,
        )
        rng = np.random.default_rng(SEED)
        checkpoints = []
        for epoch in range(1, 11):
            order = rng.permutation(train_ids)
            model.partial_fit(x[order], labels[order], classes=CLASSES)
            row = {"epoch": epoch, "accuracy": float(model.score(x[validation_ids], labels[validation_ids])),
                   "loss": float(model.loss_)}
            checkpoints.append((row, pack_layers(model)))
        best, layers = max(checkpoints, key=lambda item: item[0]["accuracy"])
        by_width[width] = (best, layers, [row for row, _ in checkpoints])
    width = max(by_width, key=lambda n: (by_width[n][0]["accuracy"], -n))
    best, layers, history = by_width[width]
    validation = [{"width": n, "parameters": (784+1)*n+(n+1)*10,
                   "epoch": row["epoch"], "accuracy": row["accuracy"]}
                  for n, (row, _, _) in by_width.items()]
    return test, layers, history, {"width":width,"epoch":best["epoch"],"validation":validation}


def iris_experiment():
    iris = load_iris()
    original = iris.data[:, 2:4]
    labels = iris.target
    train, other = train_test_split(np.arange(len(labels)), test_size=60, random_state=SEED, stratify=labels)
    val, test = train_test_split(other, test_size=30, random_state=SEED, stratify=labels[other])
    mean, scale = original[train].mean(axis=0), original[train].std(axis=0)
    x = (original - mean) / scale
    flags = np.zeros(len(labels), dtype=int)
    flags[val], flags[test] = 1, 2
    linear = LogisticRegression(max_iter=1000).fit(x[train], labels[train])
    shallow = MLPClassifier(hidden_layer_sizes=(6,), random_state=SEED, solver="adam",
                            learning_rate_init=.018, shuffle=False)
    rng = np.random.default_rng(SEED)
    for _ in range(350):
        order = rng.permutation(train)
        shallow.partial_fit(x[order], labels[order], classes=np.arange(3))
    return {
        "coordinates": x.tolist(), "labels":labels.tolist(), "flags":flags.tolist(),
        "original":original.tolist(), "mean":mean.tolist(), "scale":scale.tolist(),
        "linear": [{"w":linear.coef_.tolist(),"b":linear.intercept_.tolist()}],
        "shallow": pack_layers(shallow),
        "scores": {
            name:[float(model.score(x[ids], labels[ids])) for ids in (train,val,test)]
            for name, model in (("linear",linear),("shallow",shallow))
        },
    }


def train(cache):
    with threadpool_limits(limits=1):
        digit_models = json.loads((CH1/"digit-models.json").read_text(encoding="utf-8"))
        fashion, fashion_layers, history, capacity = fashion_models(cache)
        iris = iris_experiment()
        source = {
            "mnist": ("MNIST", 28, mnist_test(), digit_models["mnist"]["layers"], 54000, 6000, [str(i) for i in range(10)]),
            "optdigits": ("Optdigits", 32, optdigits_test(), digit_models["optdigits"]["layers"], 1741, 193, [str(i) for i in range(10)]),
            "fashion": ("Fashion-MNIST", 28, fashion, fashion_layers, 54000, 6000,
                        ["تی‌شرت","شلوار","پلیور","پیراهن","کت","صندل","بلوز","کفش ورزشی","کیف","نیم‌بوت"]),
        }
        results, layers, binaries = {}, {}, {}
        for key,(name,side,(images,labels),network,ntrain,nval,names) in source.items():
            guesses, confusion = evaluate(network,images,labels)
            if key in digit_models and digit_models[key]["confusion"] != confusion.tolist():
                raise ValueError(f"Mismatched full benchmark matrix for {key}")
            gallery = [int(np.flatnonzero(labels == i)[0]) for i in CLASSES]
            gallery.extend(np.flatnonzero(guesses != labels)[:2].tolist())
            results[key] = {
                "name": name, "side":side, "size":len(labels), "classes":names, "gallery":gallery,
                "accuracy":float(np.mean(guesses == labels)), "confusion":confusion.tolist(),
                "training":ntrain, "validation":nval, "history":history if key == "fashion" else [],
            }
            layers[key] = network
            binaries[key] = {
                "pixels":base64_pixels(images), "labels":base64_pixels(labels),
                "prediction":base64_pixels(guesses.astype(np.uint8)),
            }
    return digit_models, {"iris":iris,"capacity":capacity,"results":results,"layers":layers}, binaries
