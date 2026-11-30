"""Execute chapter notebooks through the Jupyter kernel, without rewriting sources."""
from pathlib import Path
import argparse
import nbformat
from nbclient import NotebookClient

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--chapter', type=int, choices=range(1, 22))
args = parser.parse_args()
base = root / '03-Book-Chapters'
pattern = f'{args.chapter:02d}-*/*.ipynb' if args.chapter else '*/*.ipynb'
paths = sorted(base.glob(pattern))
if not paths:
    raise SystemExit('No chapter notebooks found')
for path in paths:
    print(f'Executing {path.relative_to(root)}', flush=True)
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    NotebookClient(nb, timeout=180, kernel_name='python3').execute()
print(f'{len(paths)} notebooks passed')
