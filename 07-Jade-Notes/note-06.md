# JADE NOTES 06 | Shallow neural networks

## Learning objectives

- Explain shallow neural networks using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A hidden nonlinear layer combines learned features. XOR labels opposite corners alike; no single affine decision boundary separates the two classes. Nonlinear hidden units can form multiple regions.

$h=\mathrm{ReLU}(Wx+b)$

## Application and interpretation

Four training samples illustrate capacity, not generalization.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

x=torch.tensor([[0.,0.],[0.,1.],[1.,0.],[1.,1.]])
y=torch.tensor([[0.],[1.],[1.],[0.]])
m=nn.Sequential(nn.Linear(2,16),nn.Tanh(),nn.Linear(16,1)); opt=torch.optim.Adam(m.parameters(),lr=.03)
for _ in range(300):
    opt.zero_grad(); loss=nn.functional.binary_cross_entropy_with_logits(m(x),y); loss.backward(); opt.step()
print(torch.sigmoid(m(x)).detach().flatten())
~~~

## Exercises and worked solution

**Core:** Remove the hidden layer in the XOR experiment.

**Solution:** The affine classifier cannot correctly classify all four corners simultaneously.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/06-shallow-networks.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
