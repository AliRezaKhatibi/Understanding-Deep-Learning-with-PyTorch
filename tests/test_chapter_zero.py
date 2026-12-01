from pathlib import Path
import nbformat
import pytest

ROOT = Path(__file__).resolve().parents[1]
WORKSHOP = ROOT / "00-Getting-Started" / "chapter-zero"
LABS = sorted((WORKSHOP / "labs").glob("*.ipynb"))

def test_workshop_inventory():
    assert len(LABS) == 10
    assert len(list((WORKSHOP / "practice").glob("*.md"))) == 11
    assert len(list((WORKSHOP / "figures").glob("*.svg"))) == 5

@pytest.mark.parametrize("path", LABS, ids=[p.stem for p in LABS])
def test_workshop_notebook(path):
    notebook = nbformat.read(path, as_version=4)
    nbformat.validate(notebook)
    namespace = {"__name__": "__main__"}
    for cell in notebook.cells:
        if cell.cell_type == "code":
            exec(compile(cell.source, str(path), "exec"), namespace)
