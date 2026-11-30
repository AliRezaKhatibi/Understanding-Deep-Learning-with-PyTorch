from pathlib import Path
import csv
import importlib.util
import nbformat
import torch

ROOT = Path(__file__).resolve().parents[1]

def test_notebook_count_and_schema():
    paths = sorted((ROOT / "06-Jupyter-Notebooks").glob("*.ipynb"))
    assert len(paths) == 20
    for p in paths:
        nb = nbformat.read(p, as_version=4)
        nbformat.validate(nb)
        for cell in nb.cells:
            if cell.cell_type == "code":
                compile(cell.source, str(p), "exec")

def test_autograd():
    x = torch.tensor(2., requires_grad=True)
    (x**3 + 2*x).backward()
    assert x.grad.item() == 14

def test_data_generator(tmp_path):
    spec = importlib.util.spec_from_file_location("generator", ROOT / "11-Synthetic-Datasets/generate.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.generate(tmp_path, seed=42, n=10)
    for name in ("linear", "sine", "binary"):
        with (tmp_path / f"{name}.csv").open() as handle:
            assert len(list(csv.DictReader(handle))) == 10
