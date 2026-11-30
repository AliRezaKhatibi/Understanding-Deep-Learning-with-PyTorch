# Chapter 16: Worked solutions

## 1. Affine coupling and exact log density

**Core answer:** A single coupling layer leaves part of the vector unchanged; alternating permits all dimensions to be transformed and increases expressivity.

**Reasoning:** An affine coupling layer leaves one coordinate unchanged and transforms another using scale and shift conditioned on the first. Its Jacobian is triangular, so the log determinant is the log scale of the transformed coordinate. The inverse subtracts the shift and divides by scale.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
