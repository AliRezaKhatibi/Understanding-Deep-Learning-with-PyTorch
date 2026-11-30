# Chapter 17: Variational autoencoders | Independent study guide

## Overview

A VAE introduces a latent prior, probabilistic decoder and approximate posterior. The evidence lower bound trades reconstruction likelihood against divergence from the prior. Reparameterization expresses latent samples using differentiable parameters and independent noise.

## Prerequisites

Probability, KL divergence, and neural networks.

## 1. Gaussian latent VAE on synthetic clusters

### Mathematical foundations

Jensen’s inequality or the posterior KL identity gives the lower bound on log evidence. For a diagonal Gaussian posterior and standard normal prior, KL is one half the sum of μ²+σ²-1-log σ². The reparameterization z=μ+σϵ allows gradients through μ and σ.

$$ \mathcal L_{ELBO}=E_{q(z\mid x)}\log p(x\mid z)-D_{KL}(q(z\mid x)\|p(z)) $$

### Worked numerical example

For μ=1, σ=1 in one dimension, KL=0.5; for μ=0, σ=1 the divergence is zero.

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

x=torch.cat([torch.randn(180,2)*.3+torch.tensor([-1.,0.]),torch.randn(180,2)*.3+torch.tensor([1.,0.])]); enc=nn.Sequential(nn.Linear(2,24),nn.Tanh(),nn.Linear(24,4)); dec=nn.Sequential(nn.Linear(2,24),nn.Tanh(),nn.Linear(24,2)); opt=torch.optim.Adam(list(enc.parameters())+list(dec.parameters()),lr=.01); hist=[]
for _ in range(250):
    mu,lv=enc(x).chunk(2,1); lv=lv.clamp(-8,5); z=mu+torch.exp(.5*lv)*torch.randn_like(mu); recon=dec(z); nll=.5*(recon-x).square().sum(1)/.1; kl=.5*(mu.square()+lv.exp()-1-lv).sum(1); loss=(nll+kl).mean(); opt.zero_grad(); loss.backward(); opt.step(); hist.append(loss.item())
assert np.isfinite(hist).all()
with torch.no_grad(): mu,_=enc(x).chunk(2,1); samples=dec(torch.randn(400,2))
fig,axs=plt.subplots(1,2,figsize=(8,3.5)); axs[0].scatter(mu[:,0],mu[:,1],s=7); axs[0].set_title('Posterior means'); axs[1].scatter(samples[:,0],samples[:,1],s=7); axs[1].set_title('Prior samples decoded')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-gaussian-latent-vae-on-synthetic-clusters.png)

**Interpretation:** The reconstruction term must match the observation likelihood; a deterministic autoencoder is not automatically a VAE.

[Run notebook](01-gaussian-latent-vae-on-synthetic-clusters.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/17-variational-autoencoders/01-gaussian-latent-vae-on-synthetic-clusters.ipynb)

### Practice

What is posterior collapse?

**Worked answer:** The approximate posterior becomes close to the prior regardless of input, so the decoder uses little or no latent information. Low KL alone does not prove useful representation.

**Further investigation:** Vary the reconstruction variance or KL coefficient and compare reconstruction, KL and prior sample quality separately.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
