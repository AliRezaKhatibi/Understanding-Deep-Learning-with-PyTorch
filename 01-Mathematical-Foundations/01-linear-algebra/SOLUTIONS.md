# Linear Algebra | Worked solutions

## 01. Vectors and linear combinations

**Question:** Compute 3a+2b.

**Answer:** (9,4).

**Reasoning:** A linear combination αa+βb is formed componentwise. Distributivity proves linearity in the coefficients. For a=(1,2), b=(3,-1), 2a-b=(-1,5).

## 02. Dot product and angles

**Question:** Find the angle between (1,2) and (2,-1).

**Answer:** The dot product is zero; the angle is 90 degrees.

**Reasoning:** The Euclidean inner product equals the product of norms times the cosine of the angle, by expanding squared distance and applying the cosine rule.

## 03. Vector norms

**Question:** Find these three norms of (-2,2,1).

**Answer:** 5, 3 and 2.

**Reasoning:** The p-norm summarizes magnitude for p≥1; p=1 sums absolute values, p=2 is Euclidean length, and infinity norm is the maximum absolute entry.

## 04. Matrix multiplication

**Question:** Multiply [[1,2],[0,1]] by [[2,0],[1,3]].

**Answer:** [[4,6],[1,3]].

**Reasoning:** The (i,j) entry of AB is the dot product of row i of A and column j of B. The contracted dimensions must agree; multiplication is generally noncommutative.

## 05. Linear transformations

**Question:** Is f(x)=Ax+b linear if b≠0?

**Answer:** No, f(0)=b rather than zero.

**Reasoning:** Matrix maps preserve linear combinations by distributivity. An affine map with nonzero bias does not preserve the origin.

## 06. Rank and null spaces

**Question:** Find nullity for a 2×3 rank-one matrix.

**Answer:** 3-1=2.

**Reasoning:** Extend a basis of the kernel to a basis of the domain. Images of the added basis vectors form a basis of the image; rank plus nullity equals domain dimension.

## 07. Linear systems

**Question:** Solve 2x+y=5 and x-y=1.

**Answer:** Adding equations yields x=2 and y=1.

**Reasoning:** An invertible square matrix yields a unique solution to Ax=b. Direct numerical solvers avoid explicitly constructing the inverse.

## 08. Eigenvalues and eigenvectors

**Question:** Find the eigenvalues of [[4,1],[1,4]].

**Answer:** 3 and 5, with eigenvectors (1,-1) and (1,1).

**Reasoning:** A nonzero eigenvector satisfies Av=λv. Thus A-λI is singular; for symmetric matrices eigenvectors can form an orthonormal basis.

## 09. Orthogonality and projections

**Question:** Project (3,4) onto the horizontal axis.

**Answer:** (3,0).

**Reasoning:** Set p=cu and require (x-p)·u=0. Solving gives c=(x·u)/(u·u) for nonzero u.

## 10. Singular value decomposition

**Question:** How do you construct a rank-one approximation?

**Answer:** Keep the largest singular value and its associated left and right singular vectors.

**Reasoning:** AᵀA is positive semidefinite; its orthonormal eigenvectors are right singular vectors and square roots of eigenvalues are singular values. SVD reconstructs A from orthogonal factors.

## 11. Least squares

**Question:** Why avoid explicitly solving normal equations for ill-conditioned matrices?

**Answer:** Their spectral condition number is squared when A has full column rank.

**Reasoning:** Differentiate squared residual norm to obtain 2Aᵀ(Ax-b). The normal equations characterize minimizers; QR and SVD avoid squaring the condition number.

## 12. Principal component analysis

**Question:** Why center data before PCA?

**Answer:** The covariance then measures variation around the mean rather than the origin.

**Reasoning:** Maximize vᵀCv subject to unit norm. Lagrange multipliers give Cv=λv; the largest eigenvalue maximizes explained variance.
