# Chapter-track installment | Target release 0.3.0

This is an additive source overlay for the existing Understanding-Deep-Learning-with-PyTorch repository. It has not been uploaded to GitHub. The chapter directory README is intentionally replaced by the new chapter index. No existing mathematics or core notebooks are overwritten. No version bump or release is claimed.

## Contents

- 21 chapter directories following the official book's main chapter sequence.
- 28 independent notebooks with original theory, worked examples and exercises.
- 28 plots saved from actual CPU executions.
- 21 study guides, 21 exercise sets and 21 solution files.
- One SVG chapter roadmap, a separate GitHub Actions workflow, inventory tests and a kernel execution runner.

## Validation

See LOCAL_VALIDATION.json for the local results. Each notebook was schema validated and its two code cells were compiled and executed in an isolated namespace, using CPU PyTorch and the Agg plotting backend. This is distinct from executing a notebook through a Jupyter kernel. The separate chapter workflow runs the latter after integration. No remote CI claim is made.

## Integration

1. Ensure the working tree is clean and that the latest v0.2.1 main is checked out.
2. Copy the contents of this archive (including the hidden .github directory) into the repository root. Review the diff; the chapter index is the only pre-existing source path expected to change.
3. In the repository environment, run `python -m pip install -r requirements.txt numpy`, `python -m pytest -q`, and `python scripts/run_chapter_notebooks.py`.
4. Review the results before committing and pushing. Keep the existing Course CI workflow. The new Chapter Track CI tests only the chapter addition. Colab links require the notebooks to be published on the main branch.
5. Update the root README inventory after integration to 122 notebooks (94 previous + 28 new), and only bump the version once the complete target release is ready.

## Scope and remaining work

This installment is not the complete v0.3.0 release: the agreed target of more than 150 total notebooks requires at least another 29 notebooks. Several advanced topics have introductory demonstrations, rather than full trainable architectures; for example the diffusion lab omits reverse sampling and the reinforcement learning lab is tabular. Study guides are original Markdown documents, not final PDF handouts or substitutes for the book.

Official chapter reference: https://udlbook.github.io/udlbook/
