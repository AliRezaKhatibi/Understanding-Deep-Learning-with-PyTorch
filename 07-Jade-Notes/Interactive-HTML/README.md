# آکادمی رویش AI | Interactive Deep Learning Textbook

**Instructor:** Alireza Khatibi · **Development:** XVARNA

Persian, RTL, responsive, interactive course companion to Simon J. D. Prince's [Understanding Deep Learning](https://udlbook.github.io/udlbook/). Independent educational explanations, original simulations, real and synthetic data, and exercises; no publisher textbook redistribution.

## Chapter organization

Each chapter has a standalone HTML file and reproducible source under `chapter-01/`, `chapter-02/`, etc. The standalone HTML uses embedded CSS, JavaScript and MathML; simulations work without third-party CDNs. Optional browser Python requires an internet connection to load Pyodide; PyTorch is provided as local/Colab code.

## Chapter 01 — Introduction

**Session 01 — v1.2.0-rc1 lab extension (base v1.1.0).** The complete extracted package is available in [chapter-01/](chapter-01/).

[Standalone HTML](chapter-01/chapter-01.html) · [Session README](chapter-01/README.md) · [Student notebook](chapter-01/chapter01_starter.ipynb) · [Teacher notebook](chapter-01/chapter01_teacher.ipynb) · [Manifest](chapter-01/manifest.json) · [Included browser test report](chapter-01/test-results.json).

All 36 archive entries passed ZIP size and CRC32 integrity checks during import. Runtime tests were not rerun during the import.

## Chapter 02 — Supervised Learning

**Session 02 — v1.1.0.** The complete extracted package is available in [chapter-02/](chapter-02/). It contains 27 interactive computational labs, 16 lesson sections, 16 worked examples, 32 exercises, 15 quiz items, three original GIFs and two notebooks.

[Standalone HTML](chapter-02/chapter-02.html) · [Session README](chapter-02/README.md) · [Student notebook](chapter-02/chapter02_starter.ipynb) · [Teacher notebook](chapter-02/chapter02_teacher.ipynb) · [Manifest](chapter-02/manifest.json) · [Included browser test report](chapter-02/test-results.json) · [Import and data attribution report](chapter-02-import.md).

All 30 ZIP entries passed size and CRC32 checks; all 29 manifest-listed files passed SHA-256 validation before import. The included 80/80 browser checks were performed by the package author using an injected document, not independently rerun during import. For direct use, download the HTML and open it locally; GitHub's file viewer is not an interactive runtime.

## Chapter 03 — Shallow Neural Networks

**Session 03 — v1.1.0.** [Complete extracted package](chapter-03/) — 20 sections, 32 labs, 18 worked examples, 40 exercises, 20 quiz items, 22 flashcards and four original GIFs.

[Standalone HTML](chapter-03/chapter-03.html) · [Session README](chapter-03/README.md) · [Student notebook](chapter-03/chapter03_starter.ipynb) · [Teacher notebook](chapter-03/chapter03_teacher.ipynb) · [Manifest](chapter-03/manifest.json) · [Included browser test report](chapter-03/test-results.json) · [Import and attribution report](chapter-03-import.md).

All 35 ZIP entries passed CRC32 and size checks, and all 34 manifest-listed files passed SHA-256 verification. The supplied 185/185 browser checks were not independently rerun during import. Open the downloaded HTML locally.

## Chapter 04 — Deep Neural Networks

**Session 04 — v1.2.0 FINAL.** [Complete extracted package](chapter-04/) — 24 sections, 52 interactive labs, 26 worked examples, 52 exercises, 26 quiz items, 32 flashcards and eight original GIFs.

[Standalone HTML](chapter-04/chapter-04.html) · [Session README](chapter-04/README.md) · [Student notebook](chapter-04/chapter04_starter.ipynb) · [Teacher notebook](chapter-04/chapter04_teacher.ipynb) · [Manifest](chapter-04/manifest.json) · [Included browser test report](chapter-04/test-results.json) · [Import report](chapter-04-import.md).

All 52 archive entries passed size and CRC32 checks, and all 51 manifest-listed files passed SHA-256 verification during import. The supplied 450 browser checks used injected HTML and were not independently rerun during import. Download the standalone HTML and open it locally; see the chapter README for runtime limitations.

## Chapter 05 — Loss Functions

**Session 05 — v1.0.0 FINAL.** [Complete extracted package](chapter-05/) — 34 sections, 68 interactive labs, 34 worked examples, 72 exercises, 40 quiz items, 48 flashcards, ten original GIFs and 24 recorded CPU PyTorch runs on three datasets.

[Standalone HTML](chapter-05/chapter-05.html) · [Session README](chapter-05/README.md) · [Student notebook](chapter-05/chapter05_starter.ipynb) · [Teacher notebook](chapter-05/chapter05_teacher.ipynb) · [Manifest](chapter-05/manifest.json) · [Included browser test report](chapter-05/test-results.json) · [Import and attribution report](chapter-05-import.md).

All 61 ZIP entries passed CRC and size checks, all 60 manifest-listed files passed SHA-256 verification, and the proposed Git tree references all 61 expected blob identities. The supplied 710 browser checks used injected HTML and were not independently rerun during import. The standalone HTML is designed for local use; direct file opening and other browser limitations are documented in the chapter README.

### Acceptance checklist

- Preserve the original lesson and exercises; distinguish supplemental material.
- Include functioning interactive labs, worked examples, feedback, accessible controls, RTL and dark/light themes.
- Keep test results and reproducible source with each chapter.
- Verify scientific formulas, browser behavior and mobile layout; disclose external-runtime limitations.

Temporary intake: `temp/` on the main branch. Upload a complete session ZIP there; do not overwrite existing course materials. Verify the manifest and move them into the chapter directory before updating publication links.

## Scientific and editorial revision of chapters 01–05

The incremental narrative and derivation expansion is documented in [revision verification](SCIENTIFIC_EDITORIAL_REVISION_01_05.md). See the individual `CONTENT_COVERAGE.md` reports in chapters 01–05. The permanent [quality standard](QUALITY_STANDARD.md) applies to all later chapters. Scientific completeness and fresh browser validation remain separate release gates; earlier runtime reports are historical.


Chapter 01 lab extension: 23 mathematical investigation panels, 21 independent live numerical examples, editable 32×32 digit canvas with native 8×8 inference, real-image native-resolution mask studio. The [chapter README](chapter-01/README.md) records current checks and outstanding release gates.
