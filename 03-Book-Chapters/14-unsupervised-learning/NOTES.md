# Chapter 14: Unsupervised learning | Independent study guide

## Overview

Unsupervised learning seeks structure without externally supplied task labels. Examples include clustering, dimensionality reduction and density estimation. Objectives are proxies for useful representations and can preserve nuisance variation instead of meaningful factors.

## Prerequisites

Probability, linear algebra, and optimization.

## 1. PCA as reconstruction and representation

### Mathematical foundations

Center observations, then choose orthonormal columns U spanning the directions of largest covariance eigenvalues. Expanding the squared reconstruction error shows that minimizing it is equivalent to maximizing retained variance. The SVD supplies the same directions.

$$ \min_{U^TU=I}\|X-XUU^T\|_F^2 $$

### Worked numerical example

If covariance eigenvalues are 9, 4 and 1, retaining two components explains (9+4)/14≈92.9% of total variance.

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

z=torch.randn(300,2); A=torch.tensor([[2.,0.,1.],[0.,1.,.5]]); X=z@A+.05*torch.randn(300,3); X=X-X.mean(0); _,s,Vh=torch.linalg.svd(X,full_matrices=False); U=Vh[:2].T; Z=X@U; rec=Z@U.T; mse=(X-rec).square().mean(); assert mse<.01
fig,axs=plt.subplots(1,2,figsize=(8,3.5)); axs[0].scatter(Z[:,0],Z[:,1],s=8); axs[0].set(xlabel='PC 1',ylabel='PC 2'); axs[1].bar([1,2,3],s.square()/s.square().sum()); axs[1].set(xlabel='component',ylabel='explained variance fraction')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-pca-as-reconstruction-and-representation.png)

**Interpretation:** An attractive visualization or low reconstruction error is not enough to establish downstream usefulness.

[Run notebook](01-pca-as-reconstruction-and-representation.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/14-unsupervised-learning/01-pca-as-reconstruction-and-representation.ipynb)

### Practice

Can the first principal component always identify the most semantically important feature?

**Worked answer:** No. PCA optimizes variance, not semantic relevance; nuisance variables can dominate variance.

**Further investigation:** Fit PCA on training observations and evaluate reconstruction and a downstream classifier on independent samples.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
