# JADE NOTES 12 | Initialization and gradient flow

## Learning objectives

- Explain initialization and gradient flow using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Under independent zero-mean assumptions, fan-in scaling controls the second moment of preactivations. ReLU retains approximately half the second moment of symmetric inputs; variance near 2/fan_in compensates for this.

$\mathrm{Var}(w)\approx2/n_{in}$

## Application and interpretation

The assumptions are approximations, not guarantees.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

for scale in [.1,1.,2.]:
    m=nn.Sequential(*[v for _ in range(6) for v in (nn.Linear(32,32,bias=False),nn.ReLU())])
    for layer in m:
        if isinstance(layer,nn.Linear): nn.init.normal_(layer.weight,std=scale/(32**.5))
    m(torch.randn(16,32)).square().mean().backward()
    print(scale,[round(p.grad.norm().item(),6) for p in m.parameters()])
~~~

## Exercises and worked solution

**Core:** Compare Kaiming initialization with excessively small weights.

**Solution:** Kaiming scaling can improve signal propagation; individual norms still vary.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/12-initialization.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
