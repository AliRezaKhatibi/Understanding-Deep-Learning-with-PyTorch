# Chapter 03 v1.1.0 — import and attribution report

## Integrity

- Source: `temp/XVARNA_Rooyesh_AI_UDL_Chapter03_v1.1.0.zip` at commit `2c121281a34eebfec032d93652a534a51e2dced0`.
- 35 safe, unique archive paths; all extracted sizes and CRC32 values matched.
- 34 unique manifest entries matched byte counts and SHA-256 hashes. The manifest itself is the 35th file.
- Original package bytes preserved. Existing chapter files remain unchanged. The intake archive is removed in the same atomic import commit.

## Data attribution

- Alpaydin, E. and Kaynak, C. (1998). Optical Recognition of Handwritten Digits. UCI Machine Learning Repository. https://doi.org/10.24432/C50P49 — UCI lists CC BY 4.0. The scikit-learn `load_digits` subset is used for teaching; data were split, standardized, modeled and visualized.
- Fisher, R. A. (1936). Iris. UCI Machine Learning Repository. https://archive.ics.uci.edu/dataset/53/iris — source attribution for scikit-learn `load_iris`; selected features, train/test splitting, scaling and derived visualizations are used.
- License: https://creativecommons.org/licenses/by/4.0/ . Original generated figures/GIFs are described in the supplied README; no publisher textbook redistribution is reported by the package author. External videos are linked rather than embedded as files. This is a provenance review, not a legal audit of every asset.

## Runtime evidence

The package reports 185/185 Chromium checks using an injected document, and CPU Python/PyTorch script execution. These tests and visual previews were not independently executed or inspected during this import. Actual URL/reload persistence, print and online Pyodide remain unverified. No math formatting changes were made.
