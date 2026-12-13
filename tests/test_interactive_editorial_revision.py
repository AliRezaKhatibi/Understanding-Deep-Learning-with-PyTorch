"""Static integrity gate for the first scientific/editorial revision.

This is not a browser or mathematical-completeness test. The pinned baseline
must be advanced deliberately if a later revision edits the underlying lesson.
"""
from pathlib import Path
import hashlib
import json
import re
import xml.etree.ElementTree as ET
import pytest

ROOT = Path(__file__).resolve().parents[1] / "07-Jade-Notes" / "Interactive-HTML"
BASELINES = {
    1: "22ab875af5f4acf63d3b6af8b536c2045a945c032ab1c5dcb973cb3093af55fe",
    2: "a7a2b16b957614e1f160b3393ff401a0220c73286ef4427c2a9190dd1135a867",
    3: "155facb730db0819966c30fa30ab8a79783577bae2f7c6947588610aaae61d82",
    4: "04235883e5c8e27484235db293b880beb973932bd588c0da806f78c808563925",
    5: "91d7cc014a4ac933a720f3a47edd211402f7a63731a93754547764ee6a29ad0c",
}
NS = "{http://www.w3.org/1998/Math/MathML}"
ARITY = {"mfrac": 2, "msub": 2, "msup": 2, "munderover": 3,
         "mover": 2, "munder": 2, "msubsup": 3}

def digest(data):
    return hashlib.sha256(data).hexdigest()

@pytest.mark.parametrize("chapter", range(1, 6))
def test_editorial_revision(chapter):
    name = f"chapter-{chapter:02d}"
    folder = ROOT / name
    filename = name + ".html"
    html = (folder / filename).read_bytes().decode("utf-8")
    additions = json.loads((folder / "editorial-additions.json").read_text(encoding="utf-8"))
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    entries = {item["path"]: item for item in manifest["files"]} if "files" in manifest else manifest
    builder = "upgrade.py" if chapter == 1 else "build.py"
    paths = [filename, "editorial-additions.json", "CONTENT_COVERAGE.md", "README.md", builder]
    if chapter == 4:
        paths.append("test_browser.py")
    for path in paths:
        raw = (folder / path).read_bytes()
        assert len(raw) == entries[path]["bytes"], path
        assert digest(raw) == entries[path]["sha256"], path
    compile((folder / builder).read_text(encoding="utf-8"), builder, "exec")
    restored = html
    unit_markup = html
    studio = f"CHAPTER {chapter:02} PROFESSIONAL STUDIO"
    if chapter in (2, 3) and f"BEGIN {studio}" in restored:
        for start, end, expected in (
            (f"<!-- BEGIN {studio} -->", f"<!-- END {studio} -->", 3),
            (f"/* BEGIN {studio} */", f"/* END {studio} */", 2),
        ):
            restored, count = re.subn(re.escape(start) + r"[\s\S]*?" + re.escape(end), "", restored)
            assert count == expected
        assert len(html.encode("utf-8")) > 30_000_000
    if chapter == 1:
        if manifest["version"] == "1.6.0":
            for pair, expected in ((("<!--", "-->"), 21), (("/*", "*/"), 2)):
                opening, closing = pair
                start = f"{opening} BEGIN CHAPTER 01 VISUAL CLASSROOM {closing}"
                end = f"{opening} END CHAPTER 01 VISUAL CLASSROOM {closing}"
                restored, count = re.subn(re.escape(start) + r"[\s\S]*?" + re.escape(end), "", restored)
                assert count == expected
            for path, entry in entries.items():
                if path.startswith("visual-classroom/") or path == "chapter01_visual_classroom.ipynb":
                    raw = (folder / path).read_bytes()
                    assert len(raw) == entry["bytes"] and digest(raw) == entry["sha256"], path
        if manifest["version"] in {"1.5.0", "1.6.0"}:
            for pair, expected in ((("<!--", "-->"), 3), (("/*", "*/"), 2)):
                opening, closing = pair
                start = f"{opening} BEGIN CHAPTER 01 NEURAL WORKSHOP {closing}"
                end = f"{opening} END CHAPTER 01 NEURAL WORKSHOP {closing}"
                restored, count = re.subn(re.escape(start) + r"[\s\S]*?" + re.escape(end), "", restored)
                assert count == expected
            for path, entry in entries.items():
                if path.startswith("neural-workshop/") or path == "chapter01_neural_workshop.ipynb":
                    raw = (folder / path).read_bytes()
                    assert len(raw) == entry["bytes"] and digest(raw) == entry["sha256"], path
        if manifest["version"] in {"1.4.0", "1.5.0", "1.6.0"}:
            for pair, expected in ((("<!--", "-->"), 72), (("/*", "*/"), 2)):
                opening, closing = pair
                start = f"{opening} BEGIN CHAPTER 01 TEACHING VISUALS {closing}"
                end = f"{opening} END CHAPTER 01 TEACHING VISUALS {closing}"
                restored, count = re.subn(re.escape(start) + r"[\s\S]*?" + re.escape(end), "", restored)
                assert count == expected
            unit_markup = restored
        gallery_markers = (
            (r"<!-- BEGIN CHAPTER 01 VISUAL GALLERY -->", r"<!-- END CHAPTER 01 VISUAL GALLERY -->"),
            (r"/\* BEGIN CHAPTER 01 VISUAL GALLERY \*/", r"/\* END CHAPTER 01 VISUAL GALLERY \*/"),
        )
        for (start, end), expected in zip(gallery_markers, (8, 2)):
            restored, count = re.subn(start + r"[\s\S]*?" + end, "", restored)
            assert count == expected
        restored, studio_blocks = re.subn(
            r"\n/\* BEGIN CHAPTER 01 PROFESSIONAL STUDIO \*/[\s\S]*?/\* END CHAPTER 01 PROFESSIONAL STUDIO \*/\n",
            "", restored,
        )
        assert studio_blocks == (2 if manifest["version"] in {"1.3.0-rc1", "1.4.0", "1.5.0", "1.6.0"} else 0)
        if studio_blocks:
            for path, entry in entries.items():
                if path.startswith("professional-studio/"):
                    raw = (folder / path).read_bytes()
                    assert len(raw) == entry["bytes"] and digest(raw) == entry["sha256"], path
        for suffix in ('css', 'js'):
            path = f'lab-enhancement.{suffix}'
            raw = (folder / path).read_bytes()
            assert len(raw) == entries[path]['bytes']
            assert digest(raw) == entries[path]['sha256']
            block = '\n/* BEGIN CHAPTER 01 LAB ENHANCEMENT */\n' + raw.decode('utf-8') + '\n/* END CHAPTER 01 LAB ENHANCEMENT */\n'
            assert restored.count(block) == 1
            restored = restored.replace(block, '', 1)
    for anchor, addition in additions.items():
        assert restored.count(addition) == 1, anchor
        pattern = r'(<section\b[^>]*id="' + re.escape(anchor) + r'"[^>]*>[\s\S]*?)(</section>)'
        match = re.search(pattern, unit_markup)
        assert match and addition in match.group(1), anchor
        restored = restored.replace(addition, "", 1)
        for math in re.findall(r"<math\b[^>]*>[\s\S]*?</math>", addition):
            node = ET.fromstring(math)
            assert node.tag == NS + "math"
            assert node.attrib.get("dir") == "ltr"
            for child in node.iter():
                local = child.tag.rsplit("}", 1)[-1]
                if local in ARITY:
                    assert len(child) == ARITY[local], (anchor, local)
    assert digest(restored.encode("utf-8")) == BASELINES[chapter]
