# آکادمی رویش AI — Chapter 02 | Supervised Learning
Instructor: Alireza Khatibi · XVARNA · Professional Studio edition

Open `chapter-02.html` directly in a modern browser. All 27 JavaScript labs, 3 original GIFs and data are embedded; no CDN is needed for those. Editable standard-library Python runs offline in the professional studio edition; PyTorch runs locally or in a notebook. 16 sections, 16 worked examples, 32 exercises, 15 quiz items. Original educational companion to Prince, Understanding Deep Learning, Chapter 2 (not a reproduction of the book). The official publisher table of contents and searchable chapter text were consulted; direct PDF access was unavailable.

## Rebuild
Python 3 with numpy, scikit-learn, scikit-image, Pillow, matplotlib, torch, nbformat; Chromium and playwright for browser checks. Run `python make_assets.py`, `python build.py`, `python chapter02_example.py`, `python chapter02_pytorch.py`, `python test_browser.py`. Source data: scikit-learn installed datasets Diabetes, Iris, Digits, and scikit-image astronaut (NASA). Original GIFs are computed from real dataset values and model outputs; changes in slope/noise are simulated. See references in HTML and dataset upstream terms. No publisher figures copied. No external video embedded. Public redistribution of data/media should be checked against upstream terms.

## Earlier baseline validation (v1.1.0)
Browser 80/80 defined checks passed in Chromium using set_content, including 27 lab initializations and a control endpoint + reset for each; mobile 390px no overflow; SVG export, step/play, quiz, theme, GIF and menu. No JS page errors. This is not exhaustive; actual reload persistence on a served origin, direct file URL behavior, print output and network-dependent Pyodide were not validated. Python and PyTorch scripts executed on CPU. Teacher/starter notebooks generated; notebook files themselves not separately executed. Original target units for project results; browser Diabetes target divided by 100. `real-data-report.json` and `python-results.json` distinguish units.

## Scientific/editorial revision (in progress)
Additions are in `editorial-additions.json` and applied by `build.py`. See `CONTENT_COVERAGE.md`. Previous runtime reports remain historical.

## Professional offline studio

Open the final `chapter-02.html` from a local file in Chromium. The standalone edition keeps the 27 previous JavaScript labs, published MathML, exercises and quiz. The two editable standard-library Python examples execute without the network. PyTorch still runs in a Python environment with PyTorch installed.

- The supervised regression studio fits on the training split only. It compares a mean baseline, an editable univariate model, closed-form least squares, gradient updates, and a ten-feature model. Test errors use original dataset target units. It includes residual plots, zoom, CSV and an unseen-problem checkpoint.
- The full MNIST, Optdigits, and Fashion-MNIST test sets are indexed as native 8-bit images in the HTML. The studio lets students inspect, edit, restore, and export individual pixels or recalculate the complete confusion table in a web worker. The digit networks are reused from Chapter 1. The Fashion-MNIST one-vs-rest logistic model trains on 54,000 images, monitors 6,000 separate validation images, and is evaluated on the independent 10,000-image test set. Preserved test pixels are never modified when a student edits the canvas.
- The original media are joined by eight credited photographs and two self-contained silent WebM clips with written explanations. The shared RGB and mask studios use native-resolution sources and provide local upload, pixel inspection, editing, and export.
- Browser/browser automation requires Chromium with Web Workers, WebAssembly, WebM and gzip decompression support. The raw browser gallery data uses direct indexing and the individual files are publicly attributed in the chapter. The bundled Fashion-MNIST notice is included with the gallery.

Rebuild the base with `python build.py` only if its source was edited. Then run `python professional-studio/build_studio.py` from this folder to generate the offline extension, manifest and measured results. The builder requires NumPy, scikit-learn, scikit-image, Matplotlib, Pillow and FFmpeg with VP9 support. It uses the repository's previously verified MNIST/Optdigits archives and downloads pinned Fashion-MNIST and Pyodide if absent from the cache.

Run `python professional-studio/test_studio.py --out /tmp/chapter02-browser` after installing Playwright Chromium. The check opens the actual file offline, exercises the prior labs and new studio controls, and verifies computed benchmark results against an independent Python evaluation.
