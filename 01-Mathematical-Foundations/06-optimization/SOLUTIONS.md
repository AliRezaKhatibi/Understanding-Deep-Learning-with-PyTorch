# Optimization | Worked solutions

## 49. Convexity

**Question:** Is -x² convex?

**Answer:** No; it is concave.

**Reasoning:** A convex function lies below its chords. For f(x)=x², the chord gap is t(1-t)(x-y)²≥0 for t in [0,1].

## 50. Gradient descent convergence

**Question:** What happens at η=0.5?

**Answer:** One step reaches zero.

**Reasoning:** For x², the next iterate is (1-2η)x. Repeated multiplication converges to zero for 0<η<1.

## 51. Conditioning and curvature

**Question:** Find condition number of diag(2,20).

**Answer:** 10.

**Reasoning:** For a positive definite Hessian, the curvature condition number is its largest eigenvalue divided by the smallest. High curvature limits stable steps while low curvature can slow progress.

## 52. Stochastic gradients

**Question:** How does doubling independent batch size change variance?

**Answer:** It halves.

**Reasoning:** Uniform independent sampling makes a minibatch mean gradient unbiased for the full empirical gradient. Under finite variance, averaging B independent gradients divides variance by B.

## 53. Momentum

**Question:** What happens for β=0?

**Answer:** Ordinary gradient descent or SGD.

**Reasoning:** Unroll v_t=βv_(t-1)+g_t to obtain a geometrically weighted history of gradients. The update uses the accumulated direction.

## 54. Adam moments

**Question:** What is corrected second moment for constant gradient 2?

**Answer:** 4.

**Reasoning:** Starting from zero and using constant g, the exponential moving average m_t=(1-β₁^t)g. Divide by its bias factor to recover g.

## 55. Newton optimization

**Question:** Why is full Newton costly for deep models?

**Answer:** A dense Hessian and its linear solve require substantial memory and computation.

**Reasoning:** Minimize a local quadratic approximation by setting its gradient to zero. In one dimension the Newton update divides the first derivative by the second derivative.

## 56. Backtracking line search

**Question:** What if the trial step fails?

**Answer:** Multiply by a factor between zero and one and test again.

**Reasoning:** The Armijo inequality demands sufficient loss reduction relative to a first-order prediction. A sufficiently small descent step satisfies it under differentiability.

## 57. L2 regularization

**Question:** How does increasing λ affect magnitude?

**Answer:** It shrinks the magnitude toward zero in this example.

**Reasoning:** Differentiate (xw-y)²+λw² and set to zero, giving w=xy/(x²+λ) when the denominator is positive.

## 58. L1 regularization and proximal step

**Question:** Find the proximal value for z=-2,λ=0.5.

**Answer:** -1.5.

**Reasoning:** Minimize (w-z)²/2+λ|w| using subgradient conditions for positive, negative and zero w. The result is soft thresholding.

## 59. Projected gradient

**Question:** Minimize (x-3)² on [0,1].

**Answer:** x=1.

**Reasoning:** After a gradient step, project onto the feasible set. For a closed interval, Euclidean projection clips to the endpoints.

## 60. Learning-rate schedules

**Question:** Find the midpoint learning rate.

**Answer:** The arithmetic mean of the two endpoint rates.

**Reasoning:** A cosine schedule interpolates between its endpoints through a half cosine period. At halfway, the cosine is zero.
