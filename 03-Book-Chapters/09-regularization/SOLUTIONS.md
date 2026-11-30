# Chapter 9: Worked solutions

## 1. Ridge regression and effective complexity

**Core answer:** It suppresses weight magnitudes even in directions needed for accurate predictions, introducing excessive bias.

**Reasoning:** Adding λ||w||² to squared residual loss shifts eigenvalues of XᵀX by λ. This reduces amplification of poorly constrained directions. Bias increases in general, but variance can decrease. The intercept is normally not penalized; this example omits it through a centered polynomial basis.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
