import argparse
import csv
import random
from pathlib import Path
import math

def generate(output, seed=42, n=200):
    rng = random.Random(seed)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    for name in ("linear", "sine", "binary"):
        with (output / f"{name}.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["x1", "x2", "target"])
            for _ in range(n):
                x1, x2 = rng.uniform(-2, 2), rng.uniform(-2, 2)
                y = {"linear": lambda: 3*x1-2*x2+rng.gauss(0,.1),
                     "sine": lambda: math.sin(x1)+rng.gauss(0,.1),
                     "binary": lambda: int(x1*x2>0)}[name]()
                writer.writerow([x1, x2, y])

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default="data/synthetic")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--n", type=int, default=200)
    args = parser.parse_args()
    if args.n < 1:
        parser.error("--n must be positive")
    generate(args.output, args.seed, args.n)
