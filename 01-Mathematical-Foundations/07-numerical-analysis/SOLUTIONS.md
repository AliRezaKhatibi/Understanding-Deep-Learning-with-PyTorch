# Numerical Analysis | Worked solutions

## 61. Floating-point precision

**Question:** Does float32 preserve 1+10⁻⁹?

**Answer:** No, it rounds to 1.

**Reasoning:** Machine epsilon is the gap between 1 and the next representable floating-point value in a specified format. Rounding can erase small increments.

## 62. Cancellation

**Question:** Find a stable form of 1-cos(x).

**Answer:** 2sin²(x/2).

**Reasoning:** Subtracting nearly equal numbers loses significant digits. Rationalize sqrt(1+x)-1 to avoid that subtraction.

## 63. Finite differences

**Question:** Why can tiny h worsen accuracy?

**Answer:** Roundoff is amplified by division by h.

**Reasoning:** Subtract Taylor expansions at x±h. Even powers cancel; the centered derivative approximation has truncation error O(h²) for sufficiently smooth f.

## 64. Bisection

**Question:** Find width after ten steps from width one.

**Answer:** 1/1024.

**Reasoning:** For continuous f with opposite signs at the bracket endpoints, choose the sign-changing half repeatedly. The width halves at each step.

## 65. Polynomial interpolation

**Question:** How many distinct nodes determine a polynomial of degree at most three?

**Answer:** Four.

**Reasoning:** Lagrange basis polynomials equal one at their own distinct node and zero at all other nodes. Their weighted sum matches given samples.

## 66. Ill-conditioned systems

**Question:** Find condition number of diag(1,.001).

**Answer:** 1000.

**Reasoning:** A small singular value amplifies perturbations along its corresponding direction when solving a system. Spectral condition number is σ_max/σ_min.

## 67. Stable softmax

**Question:** What is the sum of softmax probabilities?

**Answer:** One, for a well-defined finite input.

**Reasoning:** Subtracting a common scalar from logits multiplies numerator and denominator by the same factor. Subtract the maximum to avoid large positive exponentials.

## 68. Numerical quadrature

**Question:** What happens to leading error when h halves?

**Answer:** It decreases by about a factor of four in the asymptotic regime.

**Reasoning:** Composite trapezoidal quadrature sums trapezoids across a grid. It is exact for affine functions; under sufficient smoothness its global error is O(h²).
