# Chapter 1: Worked solutions

## 1. Learning a rule from observations

**Core answer:** No. An affine predictor is structurally unable to reproduce a general quadratic relationship. Test the changed region separately.

**Reasoning:** An affine hypothesis has two degrees of freedom in one dimension. The objective compares predicted and observed outputs; the optimizer changes the parameters rather than modifying the labels. A held-out interval tests interpolation separately from extrapolation.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.

## 2. Rules versus learned decision boundaries

**Core answer:** No single half-space represents a bounded disk. Nonlinear features or a nonlinear network are needed.

**Reasoning:** A rule-based classifier can be constructed when the decision logic is known. A learned classifier estimates parameters using examples; a linear classifier can only express a half-space. Comparing the two under the same distribution isolates model mismatch.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
