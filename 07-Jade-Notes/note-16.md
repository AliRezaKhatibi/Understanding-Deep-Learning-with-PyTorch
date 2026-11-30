# JADE NOTES 16 | Residual networks

## Learning objectives

- Explain residual networks using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A residual block computes y=x+F(x). Differentiation gives J=I+J_F, exposing an identity gradient contribution even if the residual Jacobian is small.

$y=x+F(x)$

## Application and interpretation

Identity contributions can still cancel residual gradients.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

class Block(nn.Module):
    def __init__(self,d):
        super().__init__(); self.f=nn.Sequential(nn.Linear(d,d),nn.ReLU(),nn.Linear(d,d))
    def forward(self,x): return x+self.f(x)
x=torch.randn(8,16,requires_grad=True); y=Block(16)(x); y.sum().backward()
assert y.shape==x.shape
print(x.grad.norm())
~~~

## Exercises and worked solution

**Core:** What if channel dimensions differ?

**Solution:** Use a suitable projection or other alignment before addition.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/16-residual-networks.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
