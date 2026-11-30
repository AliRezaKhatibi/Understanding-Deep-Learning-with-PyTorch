# Chapter 7: Gradients and initialization | Independent study guide

## Overview

Backpropagation propagates vector-Jacobian products through compositions. Long products of Jacobians may amplify or attenuate gradients. Initialization schemes use assumptions about independence and activation distributions to maintain useful scales; residual paths and normalization can also affect dynamics.

## Prerequisites

Chain rule, Jacobians, variance, and matrix norms.

## 1. Manual backpropagation through two layers

### Mathematical foundations

For column-vector inputs, set a=W₁x+b₁, h=φ(a), z=W₂h+b₂. The gradient at the first preactivation equals W₂ᵀ times the output gradient, multiplied elementwise by the activation derivative. The outer product of that preactivation gradient and x gives the weight gradient.

$$ \nabla_W L=(\delta h^T),\quad \delta_h=W_2^T\delta_2\odot\phi\prime(a) $$

### Worked numerical example

If h=(2,3) and output residual is 1 under half squared loss, the output weight gradient is (2,3).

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

x=torch.tensor([1.,-2.],dtype=torch.float64); W1=torch.tensor([[.5,-.4],[.3,.7]],dtype=torch.float64,requires_grad=True); W2=torch.tensor([[.2,-.8]],dtype=torch.float64,requires_grad=True)
a=W1@x; h=torch.tanh(a); z=W2@h; target=torch.tensor([.6],dtype=torch.float64); loss=.5*(z-target).square().sum(); loss.backward()
d2=z.detach()-target; d1=(W2.detach().T@d2)*(1-h.detach()**2); g1=d1[:,None]*x[None,:]
assert torch.allclose(W1.grad,g1)
fig,ax=plt.subplots(); im=ax.imshow(g1,cmap='coolwarm'); fig.colorbar(im,ax=ax); ax.set(xlabel='input index',ylabel='hidden index',title='Manual first-layer gradient')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-manual-backpropagation-through-two-layers.png)

**Interpretation:** Gradient stability is not guaranteed by one initialization formula, and the behavior at non-differentiable points is convention-dependent.

[Run notebook](01-manual-backpropagation-through-two-layers.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/07-gradients-and-initialization/01-manual-backpropagation-through-two-layers.ipynb)

### Practice

Derive the bias gradient of the first layer.

**Worked answer:** Because a=W₁x+b₁, the derivative of a with respect to b₁ is identity; the bias gradient equals δ₁.

**Further investigation:** Replace tanh with sigmoid and derive its local derivative before verifying against autograd.

---

## 2. Activation and gradient scale across depth

### Mathematical foundations

For independent centered weights and activations, the preactivation second moment scales with fan-in times weight variance. Under approximate symmetry, ReLU retains half of that moment. He initialization compensates at the level of expected second moments, not necessarily every layer or sample.

$$ \operatorname{Var}(W_{ij})\approx2/n_{\mathrm{in}} $$

### Worked numerical example

For fan-in 64, the proposed variance is 2/64=0.03125 and the standard deviation is about 0.177.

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

fig,ax=plt.subplots(); x=torch.randn(128,64)
for scale in [.35,1.,1.8]:
    torch.manual_seed(42); layers=[]; h=x; stats=[]
    for _ in range(12):
        layer=nn.Linear(64,64,bias=False); nn.init.normal_(layer.weight,std=scale*math.sqrt(2/64)); layers.append(layer); h=torch.relu(layer(h)); stats.append(h.detach().square().mean().item())
    h.square().mean().backward(); norms=[l.weight.grad.norm().item() for l in layers]; assert all(math.isfinite(v) for v in norms)
    ax.semilogy(range(1,13),stats,'o-',label=f'scale {scale}')
ax.legend(); ax.set(xlabel='layer',ylabel='activation second moment')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/02-activation-and-gradient-scale-across-depth.png)

**Interpretation:** Gradient stability is not guaranteed by one initialization formula, and the behavior at non-differentiable points is convention-dependent.

[Run notebook](02-activation-and-gradient-scale-across-depth.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/07-gradients-and-initialization/02-activation-and-gradient-scale-across-depth.ipynb)

### Practice

Why should the mean squared activation rather than centered variance be used in this simple propagation argument?

**Worked answer:** ReLU outputs are nonnegative with nonzero mean. With centered independent next-layer weights, the input second moment enters the preactivation variance.

**Further investigation:** Plot gradient norms separately across layers and repeat multiple seeds to see variability.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
