# JADE NOTES 14 | Regularization

## Learning objectives

- Explain regularization using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

L2 adds a squared-weight penalty. Inverted dropout uses a Bernoulli mask with keep probability q and output xm/q. Because E[m]=q, expected output equals x.

$L+\lambda\|w\|_2^2$

## Application and interpretation

Disable dropout for ordinary deterministic inference.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

m=nn.Dropout(.5); x=torch.ones(1000)
m.train(); y=m(x)
m.eval(); z=m(x)
print('train zero fraction', (y==0).float().mean().item()); assert torch.equal(z,x)
print('eval mean',z.mean().item())
~~~

## Exercises and worked solution

**Core:** Explain dropout at q=0.5 in train and eval modes.

**Solution:** Training survivors are doubled and roughly half are zero; eval is identity.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/14-regularization.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
