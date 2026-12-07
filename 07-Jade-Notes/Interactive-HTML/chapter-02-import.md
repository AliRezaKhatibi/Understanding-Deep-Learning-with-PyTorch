# Chapter 02 v1.1.0 — Integration and attribution

Date: 2026-12-07. Source: `temp/XVARNA_Rooyesh_AI_UDL_Chapter02_v1.1.0.zip`.

- Source ZIP: 1,724,755 bytes; SHA-256: `aa31fa693c2f7ac27c31a766ef32640d2675f96631a3ba5869da2330e0b2a350`.
- 30 entries, 2,126,064 extracted bytes; CRC32 and length verified for every entry; 29/29 manifest SHA-256 and length values matched. The manifest does not list itself.
- Original archive files retained unchanged, including README, reports and manifests. The old intake wording in the archived README is historical; this report and the course index record the current integration status.
- Verified the academy branding in HTML and static anchor targets (excluding a dynamic JavaScript template expression). No existing chapter 01 files were replaced.
- Included validation reports: 80/80 defined Chromium checks (injected document), CPU Python and PyTorch scripts. These are upstream package results, not a new independent execution. Direct file URL behavior, served reload persistence, print layout, online Pyodide and separate notebook execution are not newly validated.
- The standalone HTML is designed to work locally with embedded labs; external reference links and optional Pyodide need network access.

## Data and media attribution

The following sources were reviewed for this integration. The repository code license does not replace dataset-specific terms.

- Iris: Fisher, R. A. (1936), [Iris, UCI](https://archive.ics.uci.edu/dataset/53/iris), CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Data obtained via scikit-learn; embedded in the lesson and used for educational visualizations.
- Digits: Alpaydin, E. and Kaynak, C. (1998), [Optical Recognition of Handwritten Digits, UCI](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits), CC BY 4.0. Data obtained via scikit-learn; selected samples, trained coefficients, predictions and original GIFs are adaptations.
- Diabetes: Efron, B., Hastie, T., Johnstone, I. and Tibshirani, R. (2004), Least Angle Regression, Annals of Statistics 32, 407–499. [scikit-learn dataset documentation](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_diabetes.html); [OpenML dataset 41519](https://www.openml.org/search?id=41519&type=data) lists CC0. The package uses the bundled scikit-learn version with scaled BMI and target and a fixed split; it was not independently compared row by row to the OpenML copy. No clinical use is intended.
- Astronaut image: NASA, via [scikit-image data.astronaut](https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.astronaut), described as public domain. Resized JPEG used for educational illustration; NASA [media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/) still apply, including no implied endorsement.
- GIFs and preview images: original package outputs; the underlying data and media attributions above continue to apply. No publisher figures or video files are redistributed.

This is a source review, not a legal certification. The original package cautions about redistribution are preserved.

## Integrity regression

`tests/test_interactive_integrity.py` checks the original chapter 02 manifest against the files on disk and validates the presence of the localized HTML and navigation links. It does not substitute for browser or scientific validation.
