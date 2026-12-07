# Chapter 03 v1.1.0 — Integration and attribution

Date: 2026-12-07. Intake: `temp/XVARNA_Rooyesh_AI_UDL_Chapter03_v1.1.0.zip`.

- Source ZIP: 2,379,157 bytes; SHA-256: `96418085af4c75e0e50c835407a088b5abea1f09db3ed0275021c626e427b00a`.
- 35 extracted files, 3,027,820 bytes; safe path names, byte length and CRC32 verified for every file. All 34 manifest-listed SHA-256 values and lengths matched; the manifest does not list itself.
- Original package retained; no chapter 01 or 02 files replaced. The localized academy branding and static internal anchor targets were checked; the dynamic JS template anchor was excluded.
- Included author reports: 185/185 defined Chromium checks (injected document), Python and CPU PyTorch scripts. These are upstream results, not independent runtime reruns. Actual file URL, reload persistence, print layout, online Pyodide and separate notebook execution are not newly validated. Student notebook intentionally contains TODOs.
- Download the standalone HTML and open locally; optional Pyodide and external references require internet access. GitHub's file viewer is not an interactive runtime.

## Data attribution and limitations

See the existing [Chapter 02 attribution review](chapter-02-import.md) for the same scikit-learn datasets and original dataset links:

- Iris: Fisher, R. A. (1936), [UCI Iris](https://archive.ics.uci.edu/dataset/53/iris), CC BY 4.0 as recorded in the chapter 02 review. Selected features, fitted model outputs and visualizations are adaptations.
- Digits: Alpaydin, E. and Kaynak, C. (1998), [UCI Optical Recognition of Handwritten Digits](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits), CC BY 4.0 as recorded in the chapter 02 review. Selected samples, fitted parameters, predictions and GIFs are adaptations.
- [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original GIFs and previews are educational visualizations; third-party videos are links only. The repository code license does not supersede dataset terms. No new legal certification or independent rights audit is claimed.
- The package reports a fixed stratified split with seed 42 and training-only scaling; scikit-learn Digits accuracy 442/450 (98.22%), two-feature Iris 28/38 (73.68%). These are package measurements, not independently replicated or evidence of general performance.

## Integrity regression

`tests/test_interactive_integrity.py` now validates the nested chapter 03 manifest and includes chapter 03 in the navigation checks. This is separate from runtime and scientific validation.
