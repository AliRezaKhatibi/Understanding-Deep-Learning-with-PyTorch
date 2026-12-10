from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]
INTERACTIVE = ROOT / "07-Jade-Notes" / "Interactive-HTML"


def test_chapter02_archive_integrity():
    chapter = INTERACTIVE / "chapter-02"
    manifest = json.loads((chapter / "manifest.json").read_text(encoding="utf-8"))
    assert len(manifest) >= 32
    assert {"editorial-additions.json", "CONTENT_COVERAGE.md"} <= manifest.keys()
    assert "math-format.json" in manifest
    for name, metadata in manifest.items():
        path = chapter / name
        assert path.resolve().is_relative_to(chapter.resolve()), name
        data = path.read_bytes()
        assert len(data) == metadata["bytes"], name
        assert hashlib.sha256(data).hexdigest() == metadata["sha256"], name


def test_interactive_chapter_navigation():
    brand = "\u0622\u06a9\u0627\u062f\u0645\u06cc \u0631\u0648\u06cc\u0634 AI"
    index = (INTERACTIVE / "README.md").read_text(encoding="utf-8")
    main = (ROOT / "README.md").read_text(encoding="utf-8")
    for number in ("01", "02", "03", "04", "05"):
        folder = INTERACTIVE / f"chapter-{number}"
        page = folder / f"chapter-{number}.html"
        assert brand in page.read_text(encoding="utf-8")
        assert f"(chapter-{number}/chapter-{number}.html)" in index
        assert f"(07-Jade-Notes/Interactive-HTML/chapter-{number}/)" in main


def test_chapter03_archive_integrity():
    chapter = INTERACTIVE / "chapter-03"
    manifest = json.loads((chapter / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["chapter"] == 3
    assert manifest["version"] in ("1.1.0", "1.2.0")
    assert len(manifest["files"]) >= 37
    paths = {item["path"] for item in manifest["files"]}
    assert len(paths) == len(manifest["files"])
    assert {"editorial-additions.json", "CONTENT_COVERAGE.md"} <= paths
    assert "math-format.json" in paths
    for item in manifest["files"]:
        name = item["path"]
        path = chapter / name
        assert path.resolve().is_relative_to(chapter.resolve()), name
        data = path.read_bytes()
        assert len(data) == item["bytes"], name
        assert hashlib.sha256(data).hexdigest() == item["sha256"], name


def test_chapter04_archive_integrity():
    chapter = INTERACTIVE / "chapter-04"
    manifest = json.loads((chapter / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["version"] == "1.2.0"
    entries = manifest["files"]
    assert len(entries) == 53
    paths = {item["path"] for item in entries}
    assert len(paths) == len(entries)
    assert {"chapter-04.html", "editorial-additions.json", "CONTENT_COVERAGE.md"} <= paths
    for item in entries:
        name = item["path"]
        path = chapter / name
        assert path.resolve().is_relative_to(chapter.resolve()), name
        data = path.read_bytes()
        assert len(data) == item["bytes"], name
        assert hashlib.sha256(data).hexdigest() == item["sha256"], name


def test_chapter05_archive_integrity():
    chapter = INTERACTIVE / "chapter-05"
    manifest = json.loads((chapter / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["chapter"] == 5
    assert manifest["version"] == "1.0.0"
    entries = manifest["files"]
    assert len(entries) == 62
    paths = {item["path"] for item in entries}
    assert len(paths) == len(entries)
    assert {"chapter-05.html", "math-format.json", "test-results.json",
            "editorial-additions.json", "CONTENT_COVERAGE.md"} <= paths
    for item in entries:
        name = item["path"]
        path = chapter / name
        assert path.resolve().is_relative_to(chapter.resolve()), name
        data = path.read_bytes()
        assert len(data) == item["bytes"], name
        assert hashlib.sha256(data).hexdigest() == item["sha256"], name
