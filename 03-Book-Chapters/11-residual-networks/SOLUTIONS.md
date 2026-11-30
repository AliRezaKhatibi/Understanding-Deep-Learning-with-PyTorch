# Chapter 11: Worked solutions

## 1. Identity paths and gradient flow

**Core answer:** For F(x)=-x, y=x+F(x)=0, and the derivatives cancel exactly.

**Reasoning:** For a chain of residual blocks, the total Jacobian is a product of identity-plus-residual terms. If each residual Jacobian is small, these factors can stay close to identity. Compare a linear plain chain with an identical small transformation used as a residual branch.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
