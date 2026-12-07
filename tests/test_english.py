from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
INTERACTIVE = Path("07-Jade-Notes/Interactive-HTML")
BRAND = "\u0622\u06a9\u0627\u062f\u0645\u06cc \u0631\u0648\u06cc\u0634 AI"
BRAND_FILES = {Path("README.md"), Path("temp/README.md")}
ARABIC_SCRIPT = re.compile(r"[\u0600-\u06ff]")
EXTENSIONS = {".md", ".ipynb", ".py", ".svg", ".html", ".toml", ".cff", ".json", ".yml", ".yaml", ".txt"}
IGNORED = {".git", ".venv", "__pycache__", ".pytest_cache", "node_modules"}


def violates_english_policy(path, content):
    # Localized interactive chapters (including their source and assets) are
    # intentionally Persian. Other course materials remain English.
    if path.is_relative_to(INTERACTIVE):
        return False
    if path in BRAND_FILES:
        content = content.replace(BRAND, "")
    return bool(ARABIC_SCRIPT.search(content))


def test_course_english_script():
    offenders = []
    for p in ROOT.rglob("*"):
        relative = p.relative_to(ROOT)
        if p.is_file() and not IGNORED.intersection(relative.parts) and p.suffix in EXTENSIONS:
            if violates_english_policy(relative, p.read_text(encoding="utf-8")):
                offenders.append(relative.as_posix())
    assert not offenders, "\n".join(sorted(offenders))


def test_language_policy_scopes():
    localized = "\u0641\u0627\u0631\u0633\u06cc"
    assert not violates_english_policy(INTERACTIVE / "chapter-02" / "chapter-02.html", localized)
    assert not violates_english_policy(INTERACTIVE / "chapter-02" / "build.py", localized)
    assert not violates_english_policy(Path("README.md"), BRAND)
    assert not violates_english_policy(Path("temp/README.md"), BRAND)
    assert violates_english_policy(Path("README.md"), BRAND + " " + localized)
    assert violates_english_policy(Path("03-Book-Chapters/02-supervised-learning/NOTES.md"), localized)
    assert violates_english_policy(Path("07-Jade-Notes/Interactive-HTML-other/file.md"), localized)
    assert not violates_english_policy(Path("06-Jupyter-Notebooks/01-tensors.ipynb"), "English content")
