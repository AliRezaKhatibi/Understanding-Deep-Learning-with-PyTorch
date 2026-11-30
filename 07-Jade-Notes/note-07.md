# JADE NOTES 07 | Deep networks

## Learning objectives

- Explain deep networks using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A deep network composes multiple transformations. A dense layer from m to n has mn+n trainable parameters. Depth can produce hierarchical representations but does not ensure effective optimization.

$f(x)=f_L\circ\cdots\circ f_1(x)$

## Application and interpretation

Compare depth at matched parameter or compute budgets.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

for depth in [1,4,8]:
    layers=[nn.Linear(2,16),nn.ReLU()]
    for _ in range(depth-1): layers.extend([nn.Linear(16,16),nn.ReLU()])
    m=nn.Sequential(*layers,nn.Linear(16,1))
    print(depth,sum(p.numel() for p in m.parameters()),m(torch.randn(5,2)).shape)
~~~

## Exercises and worked solution

**Core:** Count parameters for widths 2,16,16,1.

**Solution:** 48+272+17=337 parameters.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/07-deep-networks.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
