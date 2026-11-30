# Chapter 2: Supervised learning | Independent study guide

## Overview

Supervised learning specifies inputs, targets, a prediction function, a loss, and a fitting procedure. Empirical risk approximates population risk under representative sampling. Distinguish regression, binary classification and multiclass classification by their output spaces and likelihood assumptions.

## Prerequisites

Vectors, matrix products, expectation, and derivatives.

## 1. Least squares from normal equations

### Mathematical foundations

The objective L(w)=||Xw-y||²/n is convex. Taking its gradient yields 2Xᵀ(Xw-y)/n. Setting the gradient to zero gives the normal equations; a unique solution requires full column rank. In practice least-squares solvers using QR or SVD avoid explicitly squaring the condition number.

$$ X^T(Xw-y)=0 $$

### Worked numerical example

For x=(0,1,2), y=(1,3,5), append a column of ones. The solution is intercept 1 and slope 2, giving zero residual.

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

x=torch.linspace(-2,2,100,dtype=torch.float64); y=1.5+2.2*x+.15*torch.randn_like(x)
X=torch.stack([torch.ones_like(x),x],1); w=torch.linalg.lstsq(X,y).solution
res=X@w-y; assert torch.allclose(X.T@res,torch.zeros(2,dtype=X.dtype),atol=1e-9)
fig,ax=plt.subplots(); ax.scatter(x,y,s=10); ax.plot(x,X@w,color='#c49c41',label=f'fit: {w[0]:.2f}+{w[1]:.2f}x'); ax.legend(); ax.set(xlabel='x',ylabel='y')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-least-squares-from-normal-equations.png)

**Interpretation:** Use separate splits, and fit any preprocessing transformations only on training data.

[Run notebook](01-least-squares-from-normal-equations.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/02-supervised-learning/01-least-squares-from-normal-equations.ipynb)

### Practice

What happens when a feature is duplicated in X?

**Worked answer:** The columns become dependent and coefficients are not unique. The fitted projection can still be unique; use a minimum-norm solution or regularization.

**Further investigation:** Compare the condition numbers of X and XᵀX as two features become nearly collinear.

---

## 2. Multiclass likelihood and validation

### Mathematical foundations

A categorical distribution assigns probability mass to mutually exclusive classes. Softmax is invariant to a common shift of logits. Minimizing negative log likelihood rewards probability assigned to the observed class. Its gradient with respect to each logit is p_k minus the corresponding one-hot target.

$$ p_k=\frac{e^{z_k}}{\sum_j e^{z_j}},\quad \ell=-\log p_y $$

### Worked numerical example

For logits (0,0,0), each class has probability 1/3 and cross-entropy is log(3). The target logit gradient is -2/3 and other gradients are 1/3.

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

centers=torch.tensor([[-2.,0.],[2.,0.],[0.,2.8]])
y=torch.arange(3).repeat_interleave(90); x=centers[y]+.7*torch.randn(270,2)
p=torch.randperm(len(y)); tr,va=p[:200],p[200:]
m=nn.Linear(2,3); opt=torch.optim.Adam(m.parameters(),lr=.05)
for _ in range(100):
    opt.zero_grad(); loss=nn.functional.cross_entropy(m(x[tr]),y[tr]); loss.backward(); opt.step()
with torch.no_grad(): probs=m(x[va]).softmax(-1); pred=probs.argmax(1)
assert torch.allclose(probs.sum(1),torch.ones(len(va)))
cm=torch.bincount(3*y[va]+pred,minlength=9).reshape(3,3)
fig,ax=plt.subplots(); im=ax.imshow(cm,cmap='Greens'); fig.colorbar(im,ax=ax); ax.set(xlabel='Predicted class',ylabel='True class',title='Validation confusion matrix')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/02-multiclass-likelihood-and-validation.png)

**Interpretation:** Use separate splits, and fit any preprocessing transformations only on training data.

[Run notebook](02-multiclass-likelihood-and-validation.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/02-supervised-learning/02-multiclass-likelihood-and-validation.ipynb)

### Practice

Why should cross_entropy receive logits rather than already normalized probabilities?

**Worked answer:** PyTorch computes log-softmax internally. Passing probabilities applies softmax again and changes the objective and gradients.

**Further investigation:** Compare classification accuracy and negative log likelihood after multiplying logits by a positive temperature scale.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
