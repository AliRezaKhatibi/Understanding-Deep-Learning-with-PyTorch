# Chapter 01 Professional Studio

The chapter HTML bundles 23 editable MathML studios, the earlier interactive labs, native-resolution sample images, trained digit models and a standard-library Python runtime. Open `../chapter-01.html` in Chromium directly, including with networking disabled. The Python editor executes editable standard-library Python. The downloadable PyTorch example runs in a local Python environment with PyTorch installed.

## Using the charts and pixel editor

Sensitivity plots, intensity distributions and training history have resizable axes, line, point and area views, up to 8× horizontal zoom with panning, symmetric logarithmic vertical scale, and a reset button. Inspect values with the pointer, tap, or the left and right arrow keys on the chart. The intensity histogram also has bar and cumulative views and independent R, G, B and Y visibility switches. The training history can show loss or validation accuracy on its own scale.

In either RGB image studio, pick a pixel on the image, the zoomed grid or a channel matrix. Enter three integers from 0 to 255 or choose a color and select Apply RGB. Values are applied before the brightness and offset controls. The matrices, grayscale value, intensity histogram and PNG/CSV exports reflect the result. Restore the selected source pixel or undo the latest edit. Loading another image starts a new edit history. The segmentation studios retain their separate mask controls.

## Visual gallery

The gallery contains 15 attributed photographs from the scikit-image sample collection, 24 native Optdigits and MNIST test bitmaps with the exported models' actual predictions, 15 comparison panels, and 11 original flow diagrams. Image credits and any preview resizing are listed with the figures. Derived examples include Otsu thresholding, biharmonic reconstruction, seeded K-means color grouping, and a gamma transformation. The book provides the topic sequence, and the diagrams were drawn for this course.

To update only the gallery in the built HTML while keeping the rest of the file byte for byte:

```sh
python build_studios.py --chapter ../chapter-01.html --gallery-only --out ../chapter-01.html
```

## Data and evaluation

- **Optdigits**, Er. Alpaydin and C. Kaynak, UCI, [DOI 10.24432/C50P49](https://doi.org/10.24432/C50P49). The original 32×32 binary bitmap training file has 1,934 records. The package holds out 193 of them for validation and keeps the separate 1,797-image writer-independent file for final testing. The archive's separate `cv` and `wdep` files are unused in this experiment. UCI lists CC BY 4.0.
- **MNIST**, Yann LeCun, Corinna Cortes and Christopher J. C. Burges, [original page and downloads](https://yann.lecun.com/exdb/mnist/), [CVDF mirror](https://github.com/cvdfoundation/mnist), [UCI record](https://doi.org/10.24432/C53K8Q). Uses 54,000 training and 6,000 validation images from the training IDX files and all 10,000 official test images at 28×28. The four compressed IDX inputs are verified against pinned SHA-256 digests. MNIST example images are distributed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) as documented by [Keras](https://keras.io/api/datasets/mnist/).
- The standalone HTML contains 200 unchanged test images per dataset, 20 per class. Test runs use the complete holdout sets. The browser's two MLPs perform inference from exported trained weights. They use 1,024 or 784 inputs, two ReLU layers of 64 and 32 units, and 10 output logits. Training uses Adam at 0.001, a batch size of 128, seed 42, and 15 epochs. The first epoch with the top validation accuracy provides the final checkpoint.
- Coffee and Coins are from scikit-image. Coffee is by Rachel Michetti (CC0). Coins is from the Brooklyn Museum Collection (no known restrictions). Masks are manual or intensity-threshold exercises. Pyodide 0.27.7 is bundled with its upstream license text embedded in the HTML.

## Reproduce

From the repository root, install CPU PyTorch, NumPy, Pillow, scikit-image, scikit-learn, Playwright, pytest and Beautiful Soup. Install Chromium with `python -m playwright install --with-deps chromium` or set `CHROMIUM_PATH` to an installed Chromium executable. Run:

```sh
python scripts/chapter01_professional_intake.py
```

This checks all three submitted ZIPs and trains from the two dataset archives. The development ZIP is the preserved original handoff. The revised sources in this directory implement the integrated version. The build downloads and verifies pinned Pyodide assets on cache misses. The resulting HTML opens without a network or server. `intake-report.json` contains archive and source hashes, train histories, aggregate holdout results, browser acceptance, previous-lab regression, and output hash.
