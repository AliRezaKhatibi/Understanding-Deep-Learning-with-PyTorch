# Chapter 5: Loss functions | Independent study guide

## Overview

Loss functions quantify errors and determine gradients. Negative log likelihood connects prediction to probabilistic models: Gaussian observation noise motivates squared loss and Bernoulli/categorical targets motivate cross-entropy. Robust alternatives change the influence of outliers.

## Prerequisites

Probability, logarithms, calculus, and supervised learning.

## 1. Gaussian likelihood and robust residuals

### Mathematical foundations

With fixed positive variance, minimizing Gaussian negative log likelihood is equivalent to minimizing squared error. Absolute loss instead corresponds to a Laplace location model with fixed scale. Huber loss is smooth at its transition and linear in large residuals.

$$ -\log p(y\mid\mu,\sigma)=\frac{(y-\mu)^2}{2\sigma^2}+\log\sigma+\frac12\log(2\pi) $$

### Worked numerical example

For residual 3, MSE is 9, MAE is 3 and Huber with delta 1 is 2.5. Their residual derivatives are 6, 1 and 1 respectively.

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

r=torch.linspace(-5,5,401,requires_grad=True); losses={'MSE':r*r,'MAE':r.abs(),'Huber':nn.functional.huber_loss(r,torch.zeros_like(r),reduction='none')}
fig,axs=plt.subplots(1,2,figsize=(9,3.5))
for name,l in losses.items():
    g=torch.autograd.grad(l.sum(),r,retain_graph=True)[0]; axs[0].plot(r.detach(),l.detach(),label=name); axs[1].plot(r.detach(),g,label=name)
for ax in axs: ax.legend(); ax.set_xlabel('residual')
axs[0].set_ylabel('loss'); axs[1].set_ylabel('gradient')
assert nn.functional.huber_loss(torch.tensor(3.),torch.tensor(0.))==2.5
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-gaussian-likelihood-and-robust-residuals.png)

**Interpretation:** Always distinguish logits, probabilities and target encodings; avoid taking logs of rounded probabilities.

[Run notebook](01-gaussian-likelihood-and-robust-residuals.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/05-loss-functions/01-gaussian-likelihood-and-robust-residuals.ipynb)

### Practice

Which loss yields the sample median for a constant prediction?

**Worked answer:** Sum of absolute deviations is minimized by a median; squared deviations are minimized by the mean.

**Further investigation:** Add a single extreme outlier and compare estimated constant predictions under MSE and MAE.

---

## 2. Stable categorical cross-entropy

### Mathematical foundations

Subtracting the maximum does not change softmax because a common factor cancels. The log-sum-exp form prevents overflow for large finite logits and yields gradient softmax(z)-one_hot(y).

$$ \ell(z,y)=m+\log\sum_j e^{z_j-m}-z_y,\quad m=\max_j z_j $$

### Worked numerical example

For logits (1000,1001,1002) and target class 2, the loss equals log(1+exp(-1)+exp(-2)), about 0.408.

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

z=torch.tensor([[1000.,1001.,1002.]],dtype=torch.float64,requires_grad=True); y=torch.tensor([2]); loss=nn.functional.cross_entropy(z,y); loss.backward(); p=z.detach().softmax(1); manual=p-torch.nn.functional.one_hot(y,3)
assert torch.allclose(z.grad,manual); assert torch.isfinite(loss)
fig,ax=plt.subplots(); ax.bar([0,1,2],p[0],color=['#155e4e','#155e4e','#c49c41']); ax.set(xlabel='class',ylabel='probability',title=f'Stable loss: {loss.item():.3f}')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/02-stable-categorical-cross-entropy.png)

**Interpretation:** Always distinguish logits, probabilities and target encodings; avoid taking logs of rounded probabilities.

[Run notebook](02-stable-categorical-cross-entropy.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/05-loss-functions/02-stable-categorical-cross-entropy.ipynb)

### Practice

If all logits receive an additional constant 500, what changes?

**Worked answer:** The probabilities, cross-entropy and its derivatives with respect to individual logits remain unchanged, apart from finite precision effects.

**Further investigation:** Compare naive exponentiation and torch.logsumexp across increasingly large logit offsets.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
