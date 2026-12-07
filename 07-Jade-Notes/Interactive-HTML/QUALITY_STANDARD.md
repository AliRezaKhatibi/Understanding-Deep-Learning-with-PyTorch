# آکادمی رویش AI — Interactive chapter quality standard

Instructor: Alireza Khatibi · Development: XVARNA.

## Student-facing publication
- Do not mention conversion from a submitted PDF/LaTeX, initial handouts, file processing, or editorial workflow in the student-facing lesson. Keep proper scientific citations and media attribution in the references and relevant captions.
- Preserve the scientific content of the previous edition; expand independently authored explanations, worked examples and exercises as needed. Use natural Persian RTL, LTR math/code, jade/gold/cream palette, mobile-first responsive layout, light/dark and teaching modes.
- Use real datasets, documented photographs, appropriate real examples, original GIFs of real computation, and optionally rights-cleared videos or links where pedagogically relevant. Do not present synthetic manipulations as captured real-world conditions or illustrative outputs as trained models. Document provenance and redistribution permissions; do not redistribute publisher assets without permission.
- Each interactive chart should have clear axes/units, legends, meaningful controls, reset where applicable, immediate feedback and an educational task. Offer large view and downloadable charts/media when supported. Distinguish model training, inference, and illustrative computation; use fixed seeds and independent evaluation splits where relevant.
- Keep standalone offline HTML plus reproducible source, asset generation scripts, notebook examples, README, test report and SHA-256 manifest. Optional external runtimes must be clearly disclosed.
- Test all existing features for regressions and new controls; inspect desktop/mobile previews. Report what is not tested, without claiming release or publication before verification.

## Chapter 01 v1.1.0
Prepared local upgrade: 23 labs (17 preserved + 6 real-data/image labs); real Digits classifier, Iris exploration, RGB inspection, coins thresholding, biharmonic inpainting, light variation; two original GIFs. Student-facing conversion commentary removed; citations preserved. Package imported into [chapter-01/](chapter-01/). Browser tests were not rerun during import.

## Chapter 02 v1.1.0

Complete package imported into [chapter-02/](chapter-02/). See [import report](chapter-02-import.md) for integrity, attribution and runtime limitations. Preserve the archive manifest and keep future runtime evidence distinct from the original reports.

## Chapter 03 v1.1.0

Complete package imported into [chapter-03/](chapter-03/). See [import report](chapter-03-import.md) for verified archive integrity, data attribution and runtime limitations. Original files preserved; math presentation revision is a separate task.

## Mathematical typesetting (required for all future chapters)

- Use structured native MathML (offline) or locally bundled TeX rendering with semantic fractions, indices, powers, roots, derivatives, limits, sums, matrices and piecewise functions. Preserve right-to-left Persian prose and isolate mathematics left-to-right. Use the book's notation and do not alter scientific meaning during formatting.
- Format displayed equations, inline mathematics and mathematical labels in interactive labs. Do not change numerical computations, data, diagrams or controls solely to improve equation typography. Verify HTML structure, preserved existing MathML, mobile layout and offline rendering; update reproducible source and integrity manifests when applicable.
