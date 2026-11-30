# Chapter 6: Worked solutions

## 1. Gradient descent on anisotropic curvature

**Core answer:** Balance 1-η and -(1-20η), giving η=2/21. The worst multiplier is 19/21.

**Reasoning:** For a positive definite quadratic, diagonalize H in its orthonormal eigenbasis. Each coordinate is multiplied by 1-ηλ_i per step. Convergence requires every multiplier to have magnitude below one. Larger condition numbers create slower contraction in low-curvature directions.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.

## 2. Minibatch gradient variance

**Core answer:** The samples are perfectly dependent; averaging repeats does not reduce variance by 1/B.

**Reasoning:** If indices are sampled independently and uniformly with replacement, the mean of B individual gradients is unbiased for the empirical gradient. Its variance decreases as 1/B. Without replacement, a finite-population correction changes the expression.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
