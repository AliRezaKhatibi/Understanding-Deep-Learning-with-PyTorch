# Chapter 1: Introduction | Independent study guide

## Overview

A learned model is a parameterized mapping selected through data and an objective, not a hand-written list of every possible behavior. Distinguish supervised prediction, unsupervised representation, and sequential decision-making. Training, inference, and evaluation answer different questions. This chapter introduces these distinctions with controlled experiments rather than claiming that a toy problem represents real-world intelligence.

## Prerequisites

Basic Python, functions, and vectors.

## 1. Learning a rule from observations

### Mathematical foundations

An affine hypothesis has two degrees of freedom in one dimension. The objective compares predicted and observed outputs; the optimizer changes the parameters rather than modifying the labels. A held-out interval tests interpolation separately from extrapolation.

$$ \hat y=wx+b,\quad L=\frac1n\sum_i(\hat y_i-y_i)^2 $$

### Worked numerical example

For w=2 and b=1, x=3 predicts 7. If the target is 8, the residual is -1 and squared loss is 1. Differentiating the residual squared gives gradients -6 and -2 for w and b.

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

x=torch.linspace(-1,1,80).unsqueeze(1)
y=2*x+1+0.08*torch.randn_like(x)
model=nn.Linear(1,1); opt=torch.optim.SGD(model.parameters(),lr=.15)
losses=[]
for step in range(120):
    opt.zero_grad(); loss=(model(x)-y).square().mean(); loss.backward(); opt.step(); losses.append(loss.item())
grid=torch.linspace(-2,2,100).unsqueeze(1)
with torch.no_grad(): pred=model(grid)
assert losses[-1]<losses[0]
fig,ax=plt.subplots(); ax.scatter(x[:,0],y[:,0],s=10,label='training'); ax.plot(grid[:,0],pred[:,0],label='learned rule'); ax.plot(grid[:,0],2*grid[:,0]+1,'--',label='true rule'); ax.legend(); ax.set(xlabel='x',ylabel='y')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-learning-a-rule-from-observations.png)

**Interpretation:** Do not confuse a good fit on observed examples with reliable behavior under distribution shift.

[Run notebook](01-learning-a-rule-from-observations.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/01-introduction/01-learning-a-rule-from-observations.ipynb)

### Practice

If the true relationship outside the training interval becomes quadratic, does the experiment establish extrapolation accuracy?

**Worked answer:** No. An affine predictor is structurally unable to reproduce a general quadratic relationship. Test the changed region separately.

**Further investigation:** Fit a quadratic model to the same noisy observations and compare both models on an independently generated test interval.

---

## 2. Rules versus learned decision boundaries

### Mathematical foundations

A rule-based classifier can be constructed when the decision logic is known. A learned classifier estimates parameters using examples; a linear classifier can only express a half-space. Comparing the two under the same distribution isolates model mismatch.

$$ \hat y=\mathbf 1[\sigma(w^Tx+b)>1/2] $$

### Worked numerical example

With w=(1,1), b=0, x=(2,-1), the score is 1, probability about 0.731, and predicted class is 1.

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

x=torch.randn(320,2); y=(x[:,0]+x[:,1]>0).float().unsqueeze(1)
m=nn.Linear(2,1); opt=torch.optim.Adam(m.parameters(),lr=.08)
for _ in range(100):
    opt.zero_grad(); loss=nn.functional.binary_cross_entropy_with_logits(m(x),y); loss.backward(); opt.step()
xt=torch.randn(180,2); yt=(xt.sum(1)>0)
with torch.no_grad(): p=m(xt).flatten()>0
acc=(p==yt).float().mean(); assert acc>.9
fig,ax=plt.subplots(); ax.scatter(xt[:,0],xt[:,1],c=p.int(),cmap='viridis',s=15); t=torch.linspace(-3,3,50); ax.plot(t,-t,color='black',label='true boundary'); ax.legend(); ax.set(xlabel='feature 1',ylabel='feature 2',title=f'Held-out accuracy: {acc:.3f}')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/02-rules-versus-learned-decision-boundaries.png)

**Interpretation:** Do not confuse a good fit on observed examples with reliable behavior under distribution shift.

[Run notebook](02-rules-versus-learned-decision-boundaries.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/01-introduction/02-rules-versus-learned-decision-boundaries.ipynb)

### Practice

Can the linear classifier represent a circular positive region surrounded by negatives?

**Worked answer:** No single half-space represents a bounded disk. Nonlinear features or a nonlinear network are needed.

**Further investigation:** Change the labeling rule to a disk and compare the affine classifier with a small multilayer network.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
