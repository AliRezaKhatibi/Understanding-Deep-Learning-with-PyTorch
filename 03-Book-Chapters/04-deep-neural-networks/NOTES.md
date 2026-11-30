# Chapter 4: Deep neural networks | Independent study guide

## Overview

Depth composes nonlinear transformations. Whereas affine transformations alone collapse to one affine map, nonlinear composition creates features at multiple levels. Compare expressivity, parameter budget and trainability; a larger number of layers is not inherently superior.

## Prerequisites

Shallow networks, matrix multiplication, and activation functions.

## 1. Affine collapse and nonlinear composition

### Mathematical foundations

Two affine maps compose into one affine map by distributivity. Inserting a nonlinear activation breaks this identity in general. A deep architecture without nonlinearities is still affine, although factorized parameters change optimization.

$$ A_2(A_1x+b_1)+b_2=(A_2A_1)x+A_2b_1+b_2 $$

### Worked numerical example

With scalar maps 2x+1 and 3h-4, composition gives 6x-1. Inserting ReLU after the first map creates a breakpoint at x=-1/2.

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

x=torch.linspace(-2,2,200); affine=3*(2*x+1)-4; collapsed=6*x-1; nonlinear=3*torch.relu(2*x+1)-4
assert torch.allclose(affine,collapsed,atol=1e-6)
fig,ax=plt.subplots(); ax.plot(x,affine,label='affine composition'); ax.plot(x,nonlinear,label='with ReLU'); ax.axvline(-.5,ls='--',color='gray'); ax.legend(); ax.set(xlabel='x',ylabel='output')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-affine-collapse-and-nonlinear-composition.png)

**Interpretation:** Avoid inferring a general depth advantage from a single dataset, fixed width or unmatched parameter budgets.

[Run notebook](01-affine-collapse-and-nonlinear-composition.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/04-deep-neural-networks/01-affine-collapse-and-nonlinear-composition.ipynb)

### Practice

Can arbitrarily many affine layers represent XOR using a linear decision head?

**Worked answer:** No. Their composition remains affine and cannot express the XOR decision boundary.

**Further investigation:** Derive the equivalent affine map for three layers of arbitrary compatible dimensions.

---

## 2. Depth through repeated tent maps

### Mathematical foundations

On [0,1], g maps the interval onto itself with two linear pieces, each covering the full output range. Composing with g splits each previous monotone piece into two, producing 2^L pieces under these exact weights. This is a constructed expressivity example, not a claim that all learned networks behave this way.

$$ g(x)=2[x]_+-4[x-1/2]_++2[x-1]_+,\quad f_L=g^{\circ L} $$

### Worked numerical example

At x=1/4, g(x)=1/2, g(g(x))=1, and g³(x)=0. Each composition uses the same three hinges.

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

x=torch.linspace(0,1,1001); g=lambda z:2*torch.relu(z)-4*torch.relu(z-.5)+2*torch.relu(z-1)
y=x; fig,ax=plt.subplots()
for depth in range(1,5):
    y=g(y); ax.plot(x,y,label=f'depth {depth}')
assert y.min()>=-1e-6 and y.max()<=1+1e-6
ax.legend(); ax.set(xlabel='x',ylabel='composed tent map')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/02-depth-through-repeated-tent-maps.png)

**Interpretation:** Avoid inferring a general depth advantage from a single dataset, fixed width or unmatched parameter budgets.

[Run notebook](02-depth-through-repeated-tent-maps.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/04-deep-neural-networks/02-depth-through-repeated-tent-maps.ipynb)

### Practice

How many monotone linear pieces arise after five compositions on [0,1]?

**Worked answer:** 32, because each composition doubles the previous number of pieces.

**Further investigation:** Compare a shallow ReLU spline with enough knots to represent the same fivefold map.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
