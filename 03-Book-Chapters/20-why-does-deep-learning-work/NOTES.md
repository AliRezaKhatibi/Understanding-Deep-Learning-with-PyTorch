# Chapter 20: Why does deep learning work? | Independent study guide

## Overview

Deep learning success involves interacting factors: data structure, architecture, optimization, inductive bias, parameterization and implicit regularization. Large networks may fit training samples and still generalize, but this is not a universal guarantee. Controlled experiments can illustrate specific mechanisms without proving a complete theory.

## Prerequisites

Generalization, expressivity, optimization, and statistics.

## 1. Implicit bias of gradient descent in an underdetermined linear system

### Mathematical foundations

With zero initialization, every gradient lies in the row space of X. Hence every iterate stays in that space. If gradient descent converges to an interpolating solution, it is the minimum Euclidean-norm interpolator because null-space components only add norm. This is a linear illustration of implicit bias, not a theorem for arbitrary networks.

$$ w_{t+1}=w_t-\eta X^T(Xw_t-y) $$

### Worked numerical example

For X=[1,1] and y=2, all interpolators satisfy w1+w2=2. The minimum norm solution is (1,1), while (2,0) fits equally well with larger norm.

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

X=torch.tensor([[1.,1.,0.],[0.,1.,1.]],dtype=torch.float64); y=torch.tensor([2.,1.],dtype=torch.float64); w=torch.zeros(3,dtype=X.dtype); hist=[]
for _ in range(150): w=w-.15*(X.T@(X@w-y)); hist.append(w.clone())
ref=torch.linalg.pinv(X)@y; assert torch.allclose(w,ref,atol=1e-8)
null=torch.tensor([1.,-1.,1.],dtype=X.dtype); assert torch.allclose(X@(w+null),y,atol=1e-8) and (w+null).norm()>w.norm()
fig,ax=plt.subplots(); ax.plot(torch.stack(hist)); ax.legend(['w1','w2','w3']); ax.set(xlabel='iteration',ylabel='weight',title='Zero-initialized GD selects row-space solution')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-implicit-bias-of-gradient-descent-in-an-underdetermined-linear-system.png)

**Interpretation:** Avoid interpreting one synthetic demonstration as a general explanation of deep learning.

[Run notebook](01-implicit-bias-of-gradient-descent-in-an-underdetermined-linear-system.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/20-why-does-deep-learning-work/01-implicit-bias-of-gradient-descent-in-an-underdetermined-linear-system.ipynb)

### Practice

What changes with nonzero null-space initialization?

**Worked answer:** Gradient updates have no null-space component, so the initial null-space component is preserved, and the final solution need not be minimum norm.

**Further investigation:** Initialize with different null-space components and compare identical training residuals but different predictions on new feature directions.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
