from pathlib import Path
import nbformat

ROOT = Path(__file__).resolve().parents[1] / "01-Mathematical-Foundations"
COUNTS = {"01-linear-algebra":12,"02-calculus":10,"03-multivariable":8,"04-probability":10,"05-statistics":8,"06-optimization":12,"07-numerical-analysis":8,"08-information-theory":6}

def test_math_inventory_and_schema():
    assert sum(COUNTS.values()) == 74
    for track, expected in COUNTS.items():
        paths = sorted((ROOT / track).glob("*.ipynb"))
        assert len(paths) == expected
        for path in paths:
            nb = nbformat.read(path, as_version=4)
            nbformat.validate(nb)
            assert len([c for c in nb.cells if c.cell_type == "code"]) == 3
            for cell in nb.cells:
                if cell.cell_type == "code":
                    compile(cell.source, str(path), "exec")
