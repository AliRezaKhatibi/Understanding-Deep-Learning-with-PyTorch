# Chapter 3: Shallow neural networks | Independent study guide

## Overview

A single hidden layer builds a dictionary of learned nonlinear basis functions. In one dimension, ReLU units introduce slope changes at learned breakpoints. Linear combinations of hinges form continuous piecewise-linear maps. Width controls the number of available features, while optimization determines which features are learned.

## Prerequisites

Affine maps, ReLU, and piecewise-linear functions.

## 1. Constructing a piecewise-linear ReLU spline

### Mathematical foundations

Each hinge is zero to the left of its breakpoint and grows linearly to the right. Therefore its coefficient changes the slope by c_j at t_j. This yields an exact representation of continuous one-dimensional piecewise-linear functions with specified knots.

$$ f(x)=a+bx+\sum_j c_j\max(0,x-t_j) $$

### Worked numerical example

Choose base slope -1, a=0, one knot at zero and coefficient 2. Then f(x)=-x+2 ReLU(x)=|x|.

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

x=torch.linspace(-3,3,300); knots=torch.tensor([-1.,0.,1.]); c=torch.tensor([1.5,-2.,1.]); h=torch.relu(x[:,None]-knots)
f=.4-.5*x+h@c
assert torch.allclose(-x+2*torch.relu(x),x.abs())
fig,ax=plt.subplots(); ax.plot(x,f,label='combined spline');
for t in knots: ax.axvline(float(t),color='#c49c41',alpha=.5,ls='--')
ax.legend(); ax.set(xlabel='x',ylabel='f(x)')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-constructing-a-piecewise-linear-relu-spline.png)

**Interpretation:** An approximation theorem concerns existence of parameters, not the ability of a particular optimizer or dataset to find them.

[Run notebook](01-constructing-a-piecewise-linear-relu-spline.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/03-shallow-neural-networks/01-constructing-a-piecewise-linear-relu-spline.ipynb)

### Practice

Represent max(0,x-2)-max(0,x-4) geometrically.

**Worked answer:** It is zero before 2, rises with unit slope from 2 to 4, and is constant at 2 afterward.

**Further investigation:** Construct a triangular tent function from three hinge functions and verify its slopes numerically.

---

## 2. Width and function approximation

### Mathematical foundations

A trainable hidden unit has a learned breakpoint and slope. Increasing width expands the function class, but does not guarantee that training converges to the best member. Use the same observations and optimizer budget to compare widths.

$$ f_\theta(x)=b_2+\sum_{j=1}^m v_j\operatorname{ReLU}(w_jx+b_j) $$

### Worked numerical example

For an input and output of width one, a hidden width m yields 3m+1 parameters: m input weights, m biases, m output weights, and one output bias.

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

x=torch.linspace(-2,2,100).unsqueeze(1); y=torch.sin(3*x)
grid=torch.linspace(-2,2,250).unsqueeze(1); fig,ax=plt.subplots(); ax.plot(grid[:,0],torch.sin(3*grid[:,0]),'k--',label='target')
for width in [4,16,64]:
    torch.manual_seed(42); m=nn.Sequential(nn.Linear(1,width),nn.ReLU(),nn.Linear(width,1)); opt=torch.optim.Adam(m.parameters(),lr=.02)
    for _ in range(220):
        opt.zero_grad(); loss=(m(x)-y).square().mean(); loss.backward(); opt.step()
    with torch.no_grad(): pred=m(grid)
    assert pred.shape==grid.shape
    ax.plot(grid[:,0],pred[:,0],label=f'width {width}, MSE {loss.item():.3f}')
ax.legend(fontsize=8); ax.set(xlabel='x',ylabel='prediction')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/02-width-and-function-approximation.png)

**Interpretation:** An approximation theorem concerns existence of parameters, not the ability of a particular optimizer or dataset to find them.

[Run notebook](02-width-and-function-approximation.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/03-shallow-neural-networks/02-width-and-function-approximation.ipynb)

### Practice

Does increasing width guarantee lower observed training loss after 220 steps?

**Worked answer:** No. The function class is nested in principle, but finite optimization, initialization and learning rates may produce different outcomes.

**Further investigation:** Repeat five seeds per width and report mean and sample standard deviation of held-out MSE.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
