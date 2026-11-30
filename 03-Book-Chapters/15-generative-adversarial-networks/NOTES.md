# Chapter 15: Generative adversarial networks | Independent study guide

## Overview

GANs train a generator and discriminator through competing objectives. The discriminator learns to distinguish data from generated samples, while the generator learns to produce samples that receive favorable discriminator scores. The game can be unstable, and the non-saturating generator objective changes gradient behavior.

## Prerequisites

Probability, neural networks, and optimization.

## 1. Toy one-dimensional adversarial game

### Mathematical foundations

For fixed generator and ideal discriminator, maximizing the pointwise objective yields D*(x)=p_data(x)/(p_data(x)+p_g(x)) where the denominator is positive. In practice the discriminator uses logits and the non-saturating generator loss asks fake samples to receive positive labels.

$$ \min_G\max_D E_{x\sim p_{data}}\log D(x)+E_{z}\log(1-D(G(z))) $$

### Worked numerical example

If both densities agree, the optimal discriminator is 1/2 everywhere on their common support. This is an equilibrium property, not a proof that a finite training run has converged.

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

G=nn.Sequential(nn.Linear(1,16),nn.Tanh(),nn.Linear(16,1)); D=nn.Sequential(nn.Linear(1,32),nn.LeakyReLU(.1),nn.Linear(32,1)); og=torch.optim.Adam(G.parameters(),lr=.003); od=torch.optim.Adam(D.parameters(),lr=.003); bce=nn.BCEWithLogitsLoss(); histories=[]
for _ in range(500):
    real=1.5+.5*torch.randn(64,1); fake=G(torch.randn(64,1)); od.zero_grad(); dl=bce(D(real),torch.ones_like(real))+bce(D(fake.detach()),torch.zeros_like(real)); dl.backward(); od.step(); og.zero_grad(); generated=G(torch.randn(64,1)); gl=bce(D(generated),torch.ones_like(generated)); gl.backward(); og.step(); histories.append([dl.item(),gl.item()])
assert np.isfinite(histories).all()
with torch.no_grad(): fake=G(torch.randn(2000,1)).flatten().numpy()
fig,axs=plt.subplots(1,2,figsize=(8,3.5)); axs[0].hist((1.5+.5*torch.randn(2000)).numpy(),bins=30,density=True,alpha=.6,label='real'); axs[0].hist(fake,bins=30,density=True,alpha=.6,label='generated'); axs[0].legend(); axs[1].plot(histories); axs[1].legend(['D','G']); axs[1].set(xlabel='step',ylabel='loss')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-toy-one-dimensional-adversarial-game.png)

**Interpretation:** Discriminator loss alone cannot establish sample quality or distribution coverage; evaluate both fidelity and diversity.

[Run notebook](01-toy-one-dimensional-adversarial-game.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/15-generative-adversarial-networks/01-toy-one-dimensional-adversarial-game.ipynb)

### Practice

Why use fake.detach() in the discriminator step?

**Worked answer:** It blocks gradients into the generator while optimizing the discriminator, avoiding unnecessary generator gradient computation and accidental updates.

**Further investigation:** Change the target to a two-component mixture and quantify mode coverage across seeds rather than just plotting a histogram.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
