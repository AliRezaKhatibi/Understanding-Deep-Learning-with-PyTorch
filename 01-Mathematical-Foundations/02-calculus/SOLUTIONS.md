# Calculus | Worked solutions

## 13. Limits

**Question:** Find lim (1-cos h)/h as h→0.

**Answer:** Zero, using the conjugate and the sine limit.

**Reasoning:** For small positive h, sin(h)≤h≤tan(h) implies cos(h)≤sin(h)/h≤1. The squeeze theorem and symmetry give the two-sided limit 1.

## 14. Derivative from first principles

**Question:** Differentiate x³ from the definition.

**Answer:** Expansion gives 3x²+3xh+h² before taking the limit, hence 3x².

**Reasoning:** Expand (x+h)²-x²=2xh+h². Divide by h and take h→0 to obtain 2x.

## 15. Product rule

**Question:** Differentiate x exp(x).

**Answer:** (1+x)exp(x).

**Reasoning:** Add and subtract u(x+h)v(x) in the difference quotient of uv. Separate the two terms and use differentiability and continuity.

## 16. Chain rule

**Question:** Differentiate sin(x²).

**Answer:** 2x cos(x²).

**Reasoning:** Compose the first-order local approximations of two differentiable functions. The derivative of the outer function at the inner output multiplies the inner derivative.

## 17. Exponential and logarithm

**Question:** Differentiate log(2x) for x>0.

**Answer:** 1/x.

**Reasoning:** The derivative of exp(x) equals itself. Differentiating the inverse relation exp(log x)=x gives the derivative 1/x for positive x.

## 18. Higher derivatives

**Question:** Find the third derivative of x³.

**Answer:** 6.

**Reasoning:** The second derivative measures change of slope and describes local curvature; differentiate x³ twice to get 6x.

## 19. Taylor approximations

**Question:** Find the second-order Taylor polynomial of cos x at zero.

**Answer:** 1-x²/2.

**Reasoning:** Match derivatives at the expansion point to obtain polynomial coefficients. For exp(x) at zero, coefficients are 1/k!. The remainder controls approximation error.

## 20. Critical points

**Question:** Classify critical points of x⁴-2x².

**Answer:** ±1 are minima; zero is a local maximum.

**Reasoning:** An interior differentiable local extremum must have derivative zero, but that alone is insufficient. Examine signs or higher derivatives.

## 21. Definite integrals

**Question:** Integrate x³ on [0,2].

**Answer:** [x⁴/4] gives 4.

**Reasoning:** The fundamental theorem relates a definite integral of a continuous function to an antiderivative. Integrating x² on [0,1] gives 1/3.

## 22. Sigmoid and saturation

**Question:** What is the largest sigmoid derivative?

**Answer:** 1/4 at x=0.

**Reasoning:** Differentiate (1+exp(-x))⁻¹ to obtain sigmoid(x)(1-sigmoid(x)). This approaches zero in both tails.
