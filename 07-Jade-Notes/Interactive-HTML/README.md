# آکادمی رویش AI | Interactive Deep Learning Textbook

**Instructor:** Alireza Khatibi · **Development:** XVARNA

Persian, RTL, responsive, interactive course companion to Simon J. D. Prince's [Understanding Deep Learning](https://udlbook.github.io/udlbook/). Independent educational explanations, original simulations, real and synthetic data, and exercises; no publisher textbook redistribution.

## Chapter organization

Each chapter has a standalone HTML file and reproducible source under `chapter-01/`, `chapter-02/`, etc. The standalone HTML uses embedded CSS, JavaScript and MathML; simulations work without third-party CDNs. Optional browser Python requires an internet connection to load Pyodide; PyTorch is provided as local/Colab code.

## Chapter 01 — Introduction

**Session 01 — v1.1.0.** The complete extracted package is available in [chapter-01/](chapter-01/).

[Standalone HTML](chapter-01/chapter-01.html) · [Session README](chapter-01/README.md) · [Student notebook](chapter-01/chapter01_starter.ipynb) · [Teacher notebook](chapter-01/chapter01_teacher.ipynb) · [Manifest](chapter-01/manifest.json) · [Included browser test report](chapter-01/test-results.json).

All 36 archive entries passed ZIP size and CRC32 integrity checks during import. Runtime tests were not rerun during the import.

## Chapter 02 — Supervised Learning

**Session 02 — v1.1.0.** The complete extracted package is available in [chapter-02/](chapter-02/). It contains 27 interactive computational labs, 16 lesson sections, 16 worked examples, 32 exercises, 15 quiz items, three original GIFs and two notebooks.

[Standalone HTML](chapter-02/chapter-02.html) · [Session README](chapter-02/README.md) · [Student notebook](chapter-02/chapter02_starter.ipynb) · [Teacher notebook](chapter-02/chapter02_teacher.ipynb) · [Manifest](chapter-02/manifest.json) · [Included browser test report](chapter-02/test-results.json) · [Import and data attribution report](chapter-02-import.md).

All 30 ZIP entries passed size and CRC32 checks; all 29 manifest-listed files passed SHA-256 validation before import. The included 80/80 browser checks were performed by the package author using an injected document, not independently rerun during import. For direct use, download the HTML and open it locally; GitHub's file viewer is not an interactive runtime.

### Acceptance checklist

- Preserve the original lesson and exercises; distinguish supplemental material.
- Include functioning interactive labs, worked examples, feedback, accessible controls, RTL and dark/light themes.
- Keep test results and reproducible source with each chapter.
- Verify scientific formulas, browser behavior and mobile layout; disclose external-runtime limitations.

Temporary intake: `temp/` on the main branch. Upload a complete session ZIP there; do not overwrite existing course materials. Verify the manifest and move them into the chapter directory before updating publication links.
