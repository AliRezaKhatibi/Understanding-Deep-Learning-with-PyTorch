# JADE NOTES 19 | Autoencoders

## Learning objectives

- Explain autoencoders using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

An encoder and decoder minimize reconstruction error through a latent representation. A linear 4→2→4 autoencoder can represent a rank-two linear subspace.

$L=\|x-g(f(x))\|^2$

## Application and interpretation

Low reconstruction error does not establish semantic usefulness.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

z=torch.randn(256,2); x=z@torch.randn(2,4)
m=nn.Sequential(nn.Linear(4,2),nn.Linear(2,4)); opt=torch.optim.Adam(m.parameters(),lr=.03)
for _ in range(150):
    opt.zero_grad(); loss=(m(x)-x).square().mean(); loss.backward(); opt.step()
print('reconstruction MSE',loss.item())
~~~

## Exercises and worked solution

**Core:** Reduce the bottleneck to one for truly rank-two data.

**Solution:** A rank-one linear representation cannot exactly reconstruct both independent directions.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/19-autoencoders.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
