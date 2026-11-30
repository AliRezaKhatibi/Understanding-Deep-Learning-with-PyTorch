# Chapter 13: Graph neural networks | Independent study guide

## Overview

Graph models represent relationships through vertices and edges. Message-passing layers aggregate neighbor information and transform node features. A symmetric aggregation rule is permutation equivariant when adjacency and node features are permuted consistently.

## Prerequisites

Matrices, graphs, and neural network layers.

## 1. Normalized graph aggregation

### Mathematical foundations

Adding self-loops allows each node to retain its own information. Symmetric degree normalization scales an edge by the inverse square root of both endpoint degrees. Relabeling nodes permutes the output rather than changing the underlying computation.

$$ H^{\prime}=\sigma(\tilde D^{-1/2}\tilde A\tilde D^{-1/2}HW) $$

### Worked numerical example

In a two-node connected graph with self-loops, degrees are two, so every normalized adjacency entry is 1/2; each node receives the average of both features.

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

A=torch.tensor([[0.,1.,0.,1.],[1.,0.,1.,0.],[0.,1.,0.,1.],[1.,0.,1.,0.]]); A=A+torch.eye(4); d=A.sum(1).rsqrt(); S=d[:,None]*A*d[None,:]; H=torch.randn(4,3); W=torch.randn(3,2); Y=torch.relu(S@H@W); p=torch.tensor([2,0,3,1]); Yp=torch.relu(S[p][:,p]@H[p]@W); assert torch.allclose(Y[p],Yp,atol=1e-6)
fig,axs=plt.subplots(1,2,figsize=(7,3.5)); axs[0].imshow(S,cmap='Greens'); axs[0].set_title('Normalized adjacency'); axs[1].imshow(Y,cmap='viridis'); axs[1].set_title('Updated features')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-normalized-graph-aggregation.png)

**Interpretation:** Separate graphs or meaningful node splits when evaluating; repeated aggregation can oversmooth node representations.

[Run notebook](01-normalized-graph-aggregation.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/13-graph-neural-networks/01-normalized-graph-aggregation.ipynb)

### Practice

What happens when a node has no neighbors before adding self-loops?

**Worked answer:** Its self-loop gives degree one, preventing division by zero and allowing its own features to pass through the aggregation.

**Further investigation:** Compare repeated propagation with and without residual paths on a graph containing two communities.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
