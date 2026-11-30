# Chapter 6: Training models | Independent study guide

## Overview

Training minimizes empirical objectives using finite computation. Full-batch descent uses exact empirical gradients; minibatch descent estimates them, creating a noise-compute trade-off. Momentum and adaptive methods modify update dynamics. The objective, learning rate, schedule and stopping criterion must be recorded for reproducible comparisons.

## Prerequisites

Gradients, quadratic forms, and loss functions.

## 1. Gradient descent on anisotropic curvature

### Mathematical foundations

For a positive definite quadratic, diagonalize H in its orthonormal eigenbasis. Each coordinate is multiplied by 1-ηλ_i per step. Convergence requires every multiplier to have magnitude below one. Larger condition numbers create slower contraction in low-curvature directions.

$$ w_{t+1}=w_t-\eta Hw_t,\quad 0<\eta<2/\lambda_{\max}(H) $$

### Worked numerical example

For H=diag(1,20), η=0.05 gives multipliers 0.95 and 0; η=0.11 gives 0.89 and -1.2, so the second coordinate diverges.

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

H=torch.diag(torch.tensor([1.,20.])); fig,ax=plt.subplots()
for lr in [.015,.05,.11]:
    w=torch.tensor([2.,2.]); hist=[]
    for _ in range(40): hist.append((.5*w@H@w).item()); w=w-lr*(H@w)
    ax.semilogy(hist,label=f'lr={lr}')
ax.legend(); ax.set(xlabel='step',ylabel='quadratic loss'); assert hist[-1]>hist[0]
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-gradient-descent-on-anisotropic-curvature.png)

**Interpretation:** Compare methods using the same objective and initialization; do not interpret a toy quadratic as a universal optimizer benchmark.

[Run notebook](01-gradient-descent-on-anisotropic-curvature.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/06-training-models/01-gradient-descent-on-anisotropic-curvature.ipynb)

### Practice

What fixed learning rate minimizes the worst absolute eigenmode multiplier for eigenvalues in [1,20]?

**Worked answer:** Balance 1-η and -(1-20η), giving η=2/21. The worst multiplier is 19/21.

**Further investigation:** Compare this rate against momentum using identical initial points and record the full loss trajectory.

---

## 2. Minibatch gradient variance

### Mathematical foundations

If indices are sampled independently and uniformly with replacement, the mean of B individual gradients is unbiased for the empirical gradient. Its variance decreases as 1/B. Without replacement, a finite-population correction changes the expression.

$$ \operatorname{Var}(\bar g_B)=\operatorname{Var}(g)/B $$

### Worked numerical example

If individual gradient variance is 16, the variance of the mean of 4 independent draws is 4 and its standard deviation is 2.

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

x=torch.randn(400); y=2*x+.2*torch.randn_like(x); w=.5; g=2*x*(w*x-y); exact=g.mean(); sizes=[1,4,16,64]; empirical=[]
for b in sizes:
    idx=torch.randint(len(g),(5000,b)); estimates=g[idx].mean(1); empirical.append(estimates.var(unbiased=False).item()); assert abs(estimates.mean()-exact)<.25
fig,ax=plt.subplots(); ax.loglog(sizes,empirical,'o-',label='empirical'); ax.loglog(sizes,[g.var(unbiased=False).item()/b for b in sizes],'--',label='theoretical'); ax.legend(); ax.set(xlabel='batch size',ylabel='gradient variance')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/02-minibatch-gradient-variance.png)

**Interpretation:** Compare methods using the same objective and initialization; do not interpret a toy quadratic as a universal optimizer benchmark.

[Run notebook](02-minibatch-gradient-variance.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/06-training-models/02-minibatch-gradient-variance.ipynb)

### Practice

What happens if every index in a batch is identical?

**Worked answer:** The samples are perfectly dependent; averaging repeats does not reduce variance by 1/B.

**Further investigation:** Measure wall-clock cost and variance for different batch sizes; do not equate lower variance with better final generalization.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
