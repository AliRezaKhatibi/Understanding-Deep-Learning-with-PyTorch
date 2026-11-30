# Chapter 18: Diffusion models | Independent study guide

## Overview

Diffusion models progressively corrupt data and learn a reverse generative process. In a discrete Gaussian forward process, the cumulative product of per-step signal-retention factors yields a closed-form noisy sample at any timestep. Noise prediction can be trained with a squared-error objective; reverse sampling requires a correctly specified update rule.

## Prerequisites

Gaussian distributions, conditional expectation, and neural networks.

## 1. Forward diffusion and noise prediction

### Mathematical foundations

Independent Gaussian perturbations compose to Gaussian noise. Recursively substituting x_t=√α_t x_(t-1)+√(1-α_t)ϵ_t gives the cumulative signal factor √ᾱ_t. A noise-prediction network learns the conditional mean of ϵ under MSE, given the noisy observation and timestep.

$$ x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\,\epsilon $$

### Worked numerical example

If ᾱ_t=0.25, signal coefficient is 0.5 and noise coefficient √0.75≈0.866. A clean value 2 with noise 0 gives noisy value 1.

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

T=50; beta=torch.linspace(.005,.09,T); abar=(1-beta).cumprod(0); model=nn.Sequential(nn.Linear(2,48),nn.SiLU(),nn.Linear(48,48),nn.SiLU(),nn.Linear(48,1)); opt=torch.optim.Adam(model.parameters(),lr=.003); hist=[]
for _ in range(400):
    clean=(torch.randint(0,2,(128,1)).float()*2-1)*1.5+.15*torch.randn(128,1); t=torch.randint(T,(128,)); a=abar[t,None]; eps=torch.randn_like(clean); noisy=a.sqrt()*clean+(1-a).sqrt()*eps; pred=model(torch.cat([noisy,t[:,None]/(T-1)],1)); loss=(pred-eps).square().mean(); opt.zero_grad(); loss.backward(); opt.step(); hist.append(loss.item())
assert np.isfinite(hist).all()
fig,axs=plt.subplots(1,2,figsize=(8,3.5)); clean=torch.cat([torch.randn(500)*.15-1.5,torch.randn(500)*.15+1.5]);
for t in [0,15,49]: axs[0].hist(abar[t].sqrt()*clean+(1-abar[t]).sqrt()*torch.randn_like(clean),bins=45,density=True,histtype='step',label=f't={t}')
axs[0].legend(); axs[0].set_title('Forward marginals'); axs[1].plot(hist,alpha=.65); axs[1].set(xlabel='step',ylabel='noise MSE')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-forward-diffusion-and-noise-prediction.png)

**Interpretation:** A forward-noising demonstration or denoising loss alone does not establish a working generative sampler.

[Run notebook](01-forward-diffusion-and-noise-prediction.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/18-diffusion-models/01-forward-diffusion-and-noise-prediction.ipynb)

### Practice

Can this notebook be called a complete diffusion generator?

**Worked answer:** No. It demonstrates the forward process and noise-prediction training, but does not implement or validate reverse sampling.

**Further investigation:** Derive a reverse update for a specified DDPM schedule and compare generated and target distributions on independent samples.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
