# Chapter 01 — preliminary scientific and editorial audit

Baseline HTML SHA-256: 22ab875af5f4acf63d3b6af8b536c2045a945c032ab1c5dcb973cb3093af55fe. Reference: Prince (2023), MIT Press, chapter 1 official table of contents: https://mitpress.ublish.com/book/understanding-deep-learning and https://udlbook.github.io/udlbook/ . This audit compares section-level topics and current HTML; the complete reference text, every figure/equation and edition-specific notes have not yet been audited.

| Reference section | Existing location | Preliminary status / additions |
|---|---|---|
| 1.1 Supervised learning | units 01–04 | Present at topic level; worked squared-loss example, probability vs calibration, structured output example added. |
| 1.2 Unsupervised learning | units 02, 05–06 | Present at topic level; probability identity and transfer of learned representations added. |
| 1.3 Reinforcement learning | unit 07 | Present at topic level; original numerical discounted-return comparison added. |
| 1.4 Ethics | unit 08 | Present; accountability, resource costs and misuse added. |
| 1.5 Structure of book | unit 09 | Present at topic level; learning path expanded. |
| 1.6 Other books | units 09, 11 | Two linked supplementary references; exact edition coverage unverified. |
| 1.7 How to read this book | unit 09 | Study guidance added; exact edition coverage unverified. |

Nine independent narrative additions inserted at existing unit ends; original HTML reconstructs exactly after removing these nine strings. Embedded JS unchanged. All previous media, IDs and source files preserved. Native MathML used for new displayed equations. New worked examples: (1+4+1)/3=2; 0.4*0.5=0.2; 1+0.9*6=6.4. No formal-proof coverage claim; these are supplementary derivations or illustrations. Browser, notebook, rebuild and complete reference/notation audit still pending. Historical screenshots/test reports are not fresh evidence. Chapter remains under revision, not a final release.


## Laboratory extension (1.2.0-rc1)

All 23 existing laboratory IDs, the old scripts and media, and all nine earlier editorial additions remain byte-identical after removing the two marked appended extension blocks. The extension adds 23 native MathML explanation panels and 21 topic-specific numerical mini experiments; the other two laboratories have specialized editable canvases. Coverage: supervised decisions/regression/classification/segmentation, unsupervised clustering/generative sampling/inpainting/latent variables, reinforcement learning, distribution shift, optimization/network basics, split/generalization, token sampling, depth, real Iris and Digits, RGB, real image segmentation/restoration/lighting. Original image dimensions refer to the embedded or uploaded input file, not an uncropped upstream original. Original 8×8 Digits inputs and classifier weights are retained; editable 32×32 visualization uses block averaging for inference. Numerical micro-experiments are explicitly independent examples. Browser and full source-book coverage remain open release gates.

## Professional studio validation

The revision adds editable MathML and numerical sensitivity plots to all 23 existing labs.
It keeps the existing lesson bytes, classroom exercises, quiz, and original lab UI.
New browser acceptance covers native-resolution neural inference, segmentation and exports,
RGB/Y computations, responsive layouts, and standard-library Python with networking disabled.
Coverage against every equation in the source book has not been independently audited.

## Chapter 01 teaching visuals (1.4.0)

The progression follows the introduction in Prince: supervised tasks and structured outputs, unsupervised and generative learning, latent representations, reinforcement learning, and ethics, then the book roadmap and study guidance. The chapter figures are course-authored visuals or derived from the credited datasets and gallery photographs; publisher illustrations are not reproduced. The diagrams mark analytical, illustrative, classical, and trained-model outputs where that distinction matters. Existing source sections and laboratory identifiers remain auditable with the baseline fingerprint.

## Optional neural workshop (1.5.0)

The eight experiments extend the first-chapter overview with approachable forward computations, geometry, feature extraction and small-scale gradient tracing before the detailed treatment in later chapters. The digit intervention uses existing trained weights and held-out examples. Sample displays show the source and native resolution where relevant, and model diagrams identify measured configurations or explicitly simplified illustrations. The workshop is supplemental to Prince's introduction. The numbered core units, earlier mathematical labs and the established offline editor remain available.

## Visual classroom extension (1.6.0)

The extension gives each of the 19 original worked examples an adjacent interactive figure and links the 72 lesson figures to their sections and related demonstrations. The digit walkthrough and error gallery reuse actual held-out samples and existing model weights. Diagrams distinguish a trained model, published architectures, and a simplified U-Net configuration. The official book website and GitHub repository, the publisher, and the course repository are linked in the handout. The added lab exercises and notebook are supplemental to the numbered core units.
