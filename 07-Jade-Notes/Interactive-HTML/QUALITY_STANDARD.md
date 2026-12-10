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


## Scientific and editorial revision — mandatory for chapters 01–05 and every future chapter

- Keep the existing published chapter, all diagrams, images, GIFs, labs, quizzes, exercises, data, notebooks, controls and reproducible sources. Corrections of factual errors are allowed with a recorded rationale; never silently remove educational assets. Establish a pre-revision inventory and compare IDs, media hashes, and code before release.
- Use the edition of Simon J. D. Prince's Understanding Deep Learning referenced by the course. Record edition/date, source link and errata. Build a section-by-section coverage matrix: concept, equation or derivation identifier, current lesson location, status (covered/partial/missing/not applicable/unverified), required revision and evidence. Independently teach the mathematical ideas and derive important relations with original examples; do not reproduce the book's text, figures, problems or entire chapter as a substitute for the original.
- Introduce symbols, dimensions, assumptions, domains, intermediate algebra, interpretations and edge cases. Verify each mathematical claim, distinguish a proof from an illustration, and provide supplementary derivations only where mathematically justified. Do not label an unproved assertion as proved or invent equation numbers. The author's introductory chapter explicitly distinguishes the book from a formal proof-based treatment.
- Write continuous, idiomatic Persian, in the voice of an experienced teacher: motivate a concrete problem, introduce the concept, develop its mathematics, interpret the result, connect to an existing experiment, then transition to the next concept. Use paragraph-level transitions; avoid repetitive templates, generic summaries, literal translations, gratuitous English, and unexplained jargon. Keep mathematical terminology stable and preserve established RTL/LTR typography.
- Prefer teaching through a running example and meaningful questions instead of isolated definitions. Explain why each experiment is being performed, what to vary, what to observe and why. Add new examples and exercises as needed without a fixed page or byte limit.
- Audit source and generated HTML together. Preserve native offline MathML and original visual style (including light/dark, mobile, teaching, print and offline modes). Rebuild or deterministically patch the standalone output; update sources, version, manifest and reports consistently. Keep old test reports identifiable as historical; never count them as current runs.
- Release gate: review coverage matrix, verify derivations and numeric examples, compare assets and interactive IDs, rerun browser and notebook checks where applicable, inspect Persian reading flow and equation layout, report blocked checks explicitly, and merge only reviewed changes. A successful CI run alone is not evidence of full academic coverage. No chapter may be called scientifically final while material coverage or checks remain unverified.
- Complete the five-chapter revision before starting chapter 06. Track each chapter independently; do not conflate content inventory, editing, verification and merge.



## Enhanced laboratory standard — Chapter 01 and later revisions

- Every laboratory must have an explicit mathematical model, interpretation, meaningful user-controlled parameters, live numerical results or measurable visual output, a guided experiment and reset where applicable. Add comparison/export and accessible controls; preserve existing experiments.
- Prefer readable high-resolution interactive canvases; distinguish display enlargement from original sensor/dataset resolution. If a model requires lower-resolution input, specify and implement the preprocessing (e.g. 32×32 digit canvas to the native 8×8 model by block averaging).
- For image segmentation, where appropriate provide real rights-cleared imagery and optional local input, pointer-based pixel or brush selection, native-input-size binary mask, overlay and PNG download. Report IoU/Dice only against a clearly identified reference and handle undefined cases; distinguish thresholding and manual annotation from trained model output.
- Include test evidence for the original controls, new parameter extremes, mathematical calculations, native export dimensions, mobile/desktop layout, and offline behavior. A revision must keep the original lab IDs, dataset provenance, and reproduction chain; do not call historical results fresh.
