# Chapter 16: Normalizing flows | Independent study guide

## Overview

Normalizing flows construct flexible densities through invertible transformations of a tractable base distribution. Exact likelihood evaluation requires an inverse and a tractable Jacobian determinant. Composition adds log-determinants of individual transformations.

## Prerequisites

Change of variables, Jacobians, and probability densities.

## 1. Affine coupling and exact log density

### Mathematical foundations

An affine coupling layer leaves one coordinate unchanged and transforms another using scale and shift conditioned on the first. Its Jacobian is triangular, so the log determinant is the log scale of the transformed coordinate. The inverse subtracts the shift and divides by scale.

$$ \log p_X(x)=\log p_Z(f^{-1}(x))+\log|\det J_{f^{-1}}(x)| $$

### Worked numerical example

For x1=z1 and x2=2z2+z1, the determinant is 2, so log p_X(x)=log p_Z(z)-log 2.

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

z=torch.randn(1200,2); s=.4*torch.tanh(z[:,0]); t=.8*z[:,0]; x=torch.stack([z[:,0],z[:,1]*s.exp()+t],1); zi=torch.stack([x[:,0],(x[:,1]-.8*x[:,0])/s.exp()],1); assert torch.allclose(zi,z,atol=1e-6); logp=-.5*(z*z).sum(1)-math.log(2*math.pi)-s
assert torch.isfinite(logp).all()
fig,axs=plt.subplots(1,2,figsize=(8,3.5)); axs[0].scatter(z[:,0],z[:,1],s=4); axs[0].set_title('Base density'); axs[1].scatter(x[:,0],x[:,1],s=4,c=logp,cmap='viridis'); axs[1].set_title('Coupled density')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-affine-coupling-and-exact-log-density.png)

**Interpretation:** A map that collapses dimensions is not invertible and cannot be used directly as a standard full-dimensional flow.

[Run notebook](01-affine-coupling-and-exact-log-density.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/16-normalizing-flows/01-affine-coupling-and-exact-log-density.ipynb)

### Practice

Why alternate which coordinates are transformed between coupling layers?

**Worked answer:** A single coupling layer leaves part of the vector unchanged; alternating permits all dimensions to be transformed and increases expressivity.

**Further investigation:** Compose two coupling layers with a coordinate swap and verify the summed log determinant against autograd for a single sample.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
