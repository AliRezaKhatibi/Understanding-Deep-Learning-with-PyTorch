# Multivariable Calculus | Worked solutions

## 23. Partial derivatives

**Question:** Find the y partial derivative.

**Answer:** x².

**Reasoning:** Hold other coordinates fixed while differentiating one coordinate. For f=x²y, the gradient is (2xy,x²).

## 24. Gradient and steepest ascent

**Question:** Find the unit steepest descent direction for gradient (3,4).

**Answer:** (-3/5,-4/5).

**Reasoning:** The directional derivative along a unit vector u is ∇f·u. Cauchy-Schwarz bounds it by the gradient norm, attained in the gradient direction.

## 25. Jacobian

**Question:** Find the Jacobian of (x+y,x-y).

**Answer:** [[1,1],[1,-1]].

**Reasoning:** The Jacobian stacks output derivatives with respect to input coordinates. It maps small input perturbations to first-order output changes.

## 26. Hessian

**Question:** Find the Hessian of x²+y².

**Answer:** 2I.

**Reasoning:** The Hessian contains second partial derivatives; equality of mixed partials holds under continuous second derivatives. Its spectrum determines local quadratic curvature.

## 27. Multivariate chain rule

**Question:** For f(z)=sum(z) and z=Ax, find the input gradient.

**Answer:** Aᵀ1.

**Reasoning:** Compose linear approximations of differentiable vector functions to obtain J_f J_g. Dimensions must match the intermediate representation.

## 28. Quadratic forms

**Question:** Simplify the gradient for symmetric A.

**Answer:** 2Ax.

**Reasoning:** Differentiate xᵀAx componentwise. Each coordinate contributes through both occurrences of x, giving (A+Aᵀ)x.

## 29. Lagrange multipliers

**Question:** Maximize x+y on the unit circle.

**Answer:** √2 at (1/√2,1/√2).

**Reasoning:** At a constrained local extremum with nonzero constraint gradient, feasible tangent directions have zero first-order objective change. Thus gradients are parallel.

## 30. Second-order local geometry

**Question:** Classify a stationary point with indefinite Hessian.

**Answer:** A saddle point.

**Reasoning:** Apply scalar Taylor expansion to t↦f(x+td); the first and second derivatives are gᵀd and dᵀHd. Opposite curvature signs indicate a saddle at a stationary point.
