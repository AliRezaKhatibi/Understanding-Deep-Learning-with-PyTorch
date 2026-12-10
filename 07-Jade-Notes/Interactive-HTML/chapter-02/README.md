# آکادمی رویش AI — Chapter 02 | Supervised Learning
Instructor: Alireza Khatibi · XVARNA · v1.1.0

Open `chapter-02.html` directly in a modern browser. All 27 JavaScript labs, 3 original GIFs and data are embedded; no CDN is needed for those. Optional editable Python requires online Pyodide; PyTorch runs locally or in a notebook. 16 sections, 16 worked examples, 32 exercises, 15 quiz items. Original educational companion to Prince, Understanding Deep Learning, Chapter 2 (not a reproduction of the book). The official publisher table of contents and searchable chapter text were consulted; direct PDF access was unavailable.

## Rebuild
Python 3 with numpy, scikit-learn, scikit-image, Pillow, matplotlib, torch, nbformat; Chromium and playwright for browser checks. Run `python make_assets.py`, `python build.py`, `python chapter02_example.py`, `python chapter02_pytorch.py`, `python test_browser.py`. Source data: scikit-learn installed datasets Diabetes, Iris, Digits, and scikit-image astronaut (NASA). Original GIFs are computed from real dataset values and model outputs; changes in slope/noise are simulated. See references in HTML and dataset upstream terms. No publisher figures copied. No external video embedded. Public redistribution of data/media should be checked against upstream terms.

## Validation
Browser 80/80 defined checks passed in Chromium using set_content, including 27 lab initializations and a control endpoint + reset for each; mobile 390px no overflow; SVG export, step/play, quiz, theme, GIF and menu. No JS page errors. This is not exhaustive; actual reload persistence on a served origin, direct file URL behavior, print output and network-dependent Pyodide were not validated. Python and PyTorch scripts executed on CPU. Teacher/starter notebooks generated; notebook files themselves not separately executed. Original target units for project results; browser Diabetes target divided by 100. `real-data-report.json` and `python-results.json` distinguish units.

## Intake
Upload extracted chapter-02 folder to repo `temp/chapter-02/`; verify manifest before moving to `07-Jade-Notes/Interactive-HTML/chapter-02/` and updating publication links. Do not remove prior chapters. HTML remains independently usable.

## Scientific/editorial revision (in progress)
Additions are in `editorial-additions.json` and applied by `build.py`. See `CONTENT_COVERAGE.md`. Previous runtime reports remain historical.
