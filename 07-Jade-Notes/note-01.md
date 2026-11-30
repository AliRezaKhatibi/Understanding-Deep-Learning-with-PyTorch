# JADE NOTES 01 | Tensors and shapes

## Learning objectives

- Explain tensors and shapes using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

An affine layer contracts the input feature dimension and broadcasts its bias across examples. With X of shape (4,3) and W of shape (3,2), XW+b has shape (4,2). Each element is a dot product plus a bias.

$Y=XW+b$

## Application and interpretation

PyTorch Linear stores weights as (out_features,in_features); this experiment uses the transpose convention.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

x=torch.arange(12,dtype=torch.float32).reshape(4,3)
w=torch.ones(3,2)
y=x@w+torch.tensor([1.,2.])
assert y.shape==(4,2)
print(x.shape,y)
~~~

## Exercises and worked solution

**Core:** Count the parameters of a 3-to-2 affine layer.

**Solution:** There are 3×2 weights and 2 biases, totaling 8.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/01-tensors.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
