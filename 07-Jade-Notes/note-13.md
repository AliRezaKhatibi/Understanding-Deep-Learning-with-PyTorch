# JADE NOTES 13 | Generalization and learning curves

## Learning objectives

- Explain generalization and learning curves using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Training curves describe fitted data; validation curves describe held-out observations. A large gap may indicate overfitting, noise mismatch or distribution shift.

$L_{val}-L_{train}$

## Application and interpretation

The toy training targets are noisy while validation targets are noiseless.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

x=torch.linspace(-1,1,24).unsqueeze(1); y=torch.sin(5*x)+.2*torch.randn_like(x)
xv=torch.linspace(-1,1,100).unsqueeze(1); yv=torch.sin(5*xv)
m=nn.Sequential(nn.Linear(1,64),nn.Tanh(),nn.Linear(64,64),nn.Tanh(),nn.Linear(64,1)); opt=torch.optim.Adam(m.parameters(),lr=.01)
tr=[]; va=[]
for _ in range(200):
    opt.zero_grad(); loss=(m(x)-y).square().mean(); loss.backward(); opt.step(); tr.append(loss.item())
    with torch.no_grad(): va.append((m(xv)-yv).square().mean().item())
plt.plot(tr,label='train'); plt.plot(va,label='validation'); plt.legend(); plt.show()
~~~

## Exercises and worked solution

**Core:** Why must the final test set remain untouched?

**Solution:** Using it for model selection adapts the model to test observations and biases the performance estimate.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/13-generalization.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
