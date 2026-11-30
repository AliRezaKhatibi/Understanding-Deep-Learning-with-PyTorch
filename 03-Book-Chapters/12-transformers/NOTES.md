# Chapter 12: Transformers | Independent study guide

## Overview

Attention forms context-dependent combinations of value vectors. A transformer combines attention, position information, feed-forward layers, normalization and residual connections. Self-attention treats the sequence as a set unless position information or a position-dependent mask is supplied.

## Prerequisites

Matrix multiplication, softmax, embeddings, and sequences.

## 1. Scaled attention and causal masking

### Mathematical foundations

The query-key dot product scores relevance; scaling controls the typical logit variance for independent unit-variance coordinates. Softmax over keys yields weights summing to one. A causal mask prohibits attention to future positions.

$$ A=\operatorname{softmax}(QK^T/\sqrt{d_k}+M),\qquad O=AV $$

### Worked numerical example

For a query (1,0), keys (1,0) and (0,1), the scaled logits are 1/√2 and 0, giving weights about 0.67 and 0.33.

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

q=torch.randn(6,4); k=torch.randn(6,4); v=torch.randn(6,3); logits=q@k.T/math.sqrt(4); mask=torch.triu(torch.ones(6,6,dtype=torch.bool),diagonal=1); a=logits.softmax(-1); causal=logits.masked_fill(mask,float('-inf')).softmax(-1); out=causal@v
assert torch.allclose(causal.sum(1),torch.ones(6)) and (causal[mask]==0).all() and out.shape==(6,3)
fig,axs=plt.subplots(1,2,figsize=(8,3.5)); axs[0].imshow(a,cmap='viridis'); axs[0].set_title('Unmasked'); axs[1].imshow(causal,cmap='viridis'); axs[1].set_title('Causal'); [ax.set(xlabel='key',ylabel='query') for ax in axs]
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-scaled-attention-and-causal-masking.png)

**Interpretation:** Ensure mask semantics, dimensions and normalization axes are correct; fully masked rows may yield undefined probabilities.

[Run notebook](01-scaled-attention-and-causal-masking.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/12-transformers/01-scaled-attention-and-causal-masking.ipynb)

### Practice

Why is causal masking needed for autoregressive language modeling?

**Worked answer:** During training the full sequence is available, but each predicted token must only depend on preceding tokens; otherwise information from future targets leaks into the prediction.

**Further investigation:** Implement two attention heads by reshaping embeddings and concatenating their independent outputs.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
