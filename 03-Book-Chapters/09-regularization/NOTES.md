# Chapter 9: Regularization | Independent study guide

## Overview

Regularization modifies training to favor solutions with desirable properties, such as small weights, smooth functions or robustness to noise. L2 penalties, dropout, data augmentation and early stopping are distinct mechanisms. Their effectiveness depends on data, architecture and optimization.

## Prerequisites

Optimization, probability, and generalization.

## 1. Ridge regression and effective complexity

### Mathematical foundations

Adding λ||w||² to squared residual loss shifts eigenvalues of XᵀX by λ. This reduces amplification of poorly constrained directions. Bias increases in general, but variance can decrease. The intercept is normally not penalized; this example omits it through a centered polynomial basis.

$$ \hat w_\lambda=(X^TX+\lambda I)^{-1}X^Ty $$

### Worked numerical example

For one feature x=2 and y=6, λ=2 gives w=12/6=2 rather than unregularized 3.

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

x=torch.linspace(-1,1,18,dtype=torch.float64); y=torch.sin(3*x)+.22*torch.randn_like(x); grid=torch.linspace(-1,1,200,dtype=torch.float64); basis=lambda z:torch.stack([z**k for k in range(1,13)],1); X=basis(x); G=basis(grid); fig,ax=plt.subplots(); ax.scatter(x,y,color='black',s=12); ax.plot(grid,torch.sin(3*grid),'k--',label='true')
for lam in [1e-8,.001,.1]:
    w=torch.linalg.solve(X.T@X+lam*torch.eye(12,dtype=X.dtype),X.T@y); assert torch.isfinite(w).all(); ax.plot(grid,G@w,label=f'lambda={lam:g}')
ax.legend(); ax.set(xlabel='x',ylabel='prediction',ylim=(-2,2))
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-ridge-regression-and-effective-complexity.png)

**Interpretation:** Never pick the strength of regularization using the final test set.

[Run notebook](01-ridge-regression-and-effective-complexity.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/09-regularization/01-ridge-regression-and-effective-complexity.ipynb)

### Practice

Why can large lambda cause underfitting?

**Worked answer:** It suppresses weight magnitudes even in directions needed for accurate predictions, introducing excessive bias.

**Further investigation:** Sweep lambda on an independent validation sample and plot train/validation errors and coefficient norms.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
