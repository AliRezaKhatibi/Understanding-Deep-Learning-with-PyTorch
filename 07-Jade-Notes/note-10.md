# JADE NOTES 10 | Backpropagation

## Learning objectives

- Explain backpropagation using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Backpropagation reuses intermediate derivatives. For y=wx and L=(y-t)², the chain rule gives dL/dw=2(y-t)x. With w=2,x=3,t=1 the gradient is 30.

$\frac{dL}{dw}=\frac{dL}{dy}\frac{dy}{dw}$

## Application and interpretation

Detaching an intermediate can break gradient propagation.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

w=torch.tensor(2.,requires_grad=True); x=torch.tensor(3.); target=torch.tensor(1.)
y=w*x; loss=(y-target)**2; loss.backward()
manual=2*(y.detach()-target)*x
assert torch.allclose(w.grad,manual)
print(w.grad,manual)
~~~

## Exercises and worked solution

**Core:** Add a bias initialized to zero and find its derivative.

**Solution:** The bias derivative is 2(y-t)=10; the weight derivative remains 30.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/10-backpropagation.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
