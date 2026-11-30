from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

def test_course_english_script():
    extensions = {".md", ".ipynb", ".py", ".svg", ".html", ".toml", ".cff", ".json", ".yml", ".yaml", ".txt"}
    offenders = []
    for p in ROOT.rglob("*"):
        if p.is_file() and not any(x in p.parts for x in (".git", ".venv", "__pycache__", ".pytest_cache", "node_modules")) and p.suffix in extensions:
            if re.search(r"[\u0600-\u06ff]", p.read_text(encoding="utf-8")):
                offenders.append(str(p.relative_to(ROOT)))
    assert not offenders, offenders
