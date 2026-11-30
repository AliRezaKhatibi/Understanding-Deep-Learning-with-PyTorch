from pathlib import Path
import re
import nbformat

ROOT = Path(__file__).resolve().parents[1] / '03-Book-Chapters'

def test_chapter_inventory():
    chapters = sorted(p for p in ROOT.iterdir() if p.is_dir() and re.match(r'^\d{2}-', p.name))
    assert [int(p.name[:2]) for p in chapters] == list(range(1, 22))
    assert sum(len(list(p.glob('*.ipynb'))) for p in chapters) >= 28
    for p in chapters:
        assert all((p / name).is_file() for name in ('README.md', 'NOTES.md', 'EXERCISES.md', 'SOLUTIONS.md'))
        for nbpath in p.glob('*.ipynb'):
            nb = nbformat.read(nbpath, as_version=4)
            nbformat.validate(nb)
            for cell in nb.cells:
                if cell.cell_type == 'code':
                    compile(cell.source, str(nbpath), 'exec')
            assert (p / 'figures' / (nbpath.stem + '.png')).is_file()
