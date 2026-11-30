from pathlib import Path
import argparse
import nbformat
from nbclient import NotebookClient

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--track", default="all")
args = parser.parse_args()
math_root = root / "01-Mathematical-Foundations"
if args.track == "all":
    paths = list((root / "06-Jupyter-Notebooks").glob("*.ipynb")) + list(math_root.glob("*/*.ipynb"))
elif args.track == "core":
    paths = list((root / "06-Jupyter-Notebooks").glob("*.ipynb"))
else:
    paths = list((math_root / args.track).glob("*.ipynb"))
if not paths:
    raise SystemExit("No notebooks found")
for path in sorted(paths):
    print("Executing:", path.relative_to(root), flush=True)
    nb = nbformat.read(path, as_version=4)
    NotebookClient(nb, timeout=180, kernel_name="python3").execute()
print(f"Executed {len(paths)} notebooks successfully.")
