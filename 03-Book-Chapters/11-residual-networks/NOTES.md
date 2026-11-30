# Chapter 11: Residual networks | Independent study guide

## Overview

A residual block expresses a desired transformation as an identity or projection plus a learned correction. Identity shortcuts can make optimization easier by offering direct signal paths. Residual architectures require shape compatibility and do not eliminate all possible gradient pathologies.

## Prerequisites

Jacobians, deep networks, and gradient propagation.

## 1. Identity paths and gradient flow

### Mathematical foundations

For a chain of residual blocks, the total Jacobian is a product of identity-plus-residual terms. If each residual Jacobian is small, these factors can stay close to identity. Compare a linear plain chain with an identical small transformation used as a residual branch.

$$ \frac{\partial y}{\partial x}=I+J_F(x) $$

### Worked numerical example

If F(x)=0.05x, then 20 identical residual layers multiply gradients by 1.05^20≈2.65, while plain layers multiply by 0.05^20.

### Reproducible PyTorch experiment

```python
import math
import numpy as np
import torch
from torch import nn
import matplotlib.pyplot as plt

torch.manual_seed(42)
np.random.seed(42)
torch.set_num_threads(1)
plt.rcParams.update({"axes.facecolor": "#fff8e7", "axes.grid": True, "axes.prop_cycle": plt.cycler(color=["#155e4e", "#c49c41", "#437b9d", "#a65d65"])})

x=torch.ones(1,dtype=torch.float64,requires_grad=True); depths=list(range(1,31)); plain=[]; res=[]
for d in depths:
    p=x; r=x
    for _ in range(d): p=.05*p; r=r+.05*r
    plain.append(torch.autograd.grad(p.sum(),x)[0].item()); res.append(torch.autograd.grad(r.sum(),x)[0].item())
assert abs(res[19]-1.05**20)<1e-10
fig,ax=plt.subplots(); ax.semilogy(depths,plain,label='plain'); ax.semilogy(depths,res,label='residual'); ax.legend(); ax.set(xlabel='depth',ylabel='input gradient magnitude')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-identity-paths-and-gradient-flow.png)

**Interpretation:** Residual blocks do not guarantee gradients cannot vanish; the residual Jacobian may cancel the identity contribution.

[Run notebook](01-identity-paths-and-gradient-flow.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/11-residual-networks/01-identity-paths-and-gradient-flow.ipynb)

### Practice

Give an example where a residual shortcut still has zero derivative.

**Worked answer:** For F(x)=-x, y=x+F(x)=0, and the derivatives cancel exactly.

**Further investigation:** Replace the scalar transform with random matrices and measure singular values of composed Jacobians.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
