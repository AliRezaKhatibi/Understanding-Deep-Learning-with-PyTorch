# JADE NOTES 05 | Activation functions

## Learning objectives

- Explain activation functions using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Composing affine maps alone yields another affine map. ReLU, sigmoid, tanh and GELU introduce nonlinear representations. Sigmoid derivative p(1-p) is bounded by 1/4 and tends to zero in its tails.

$\mathrm{ReLU}(z)=\max(0,z)$

## Application and interpretation

ReLU is not differentiable at zero; software selects a convention.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

x=torch.linspace(-6,6,301,requires_grad=True)
for name,f in [('ReLU',torch.relu),('Sigmoid',torch.sigmoid),('Tanh',torch.tanh),('GELU',nn.functional.gelu)]:
    y=f(x); g=torch.autograd.grad(y.sum(),x)[0]; plt.plot(x.detach(),g.detach(),label=name)
plt.legend(); plt.show()
~~~

## Exercises and worked solution

**Core:** Compare ReLU and LeakyReLU derivatives for negative input.

**Solution:** ReLU has derivative zero; LeakyReLU has its specified positive slope, for example 0.1.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/05-activations.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
