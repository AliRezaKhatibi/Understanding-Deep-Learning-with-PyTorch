# Chapter 14: Worked solutions

## 1. PCA as reconstruction and representation

**Core answer:** No. PCA optimizes variance, not semantic relevance; nuisance variables can dominate variance.

**Reasoning:** Center observations, then choose orthonormal columns U spanning the directions of largest covariance eigenvalues. Expanding the squared reconstruction error shows that minimizing it is equivalent to maximizing retained variance. The SVD supplies the same directions.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
