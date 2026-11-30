# JADE NOTES 08 | Loss functions

## Learning objectives

- Explain loss functions using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

MSE penalizes residuals quadratically, while MAE penalizes them linearly. Categorical cross entropy equals logsumexp(logits) minus the target logit. Huber loss combines quadratic and linear regimes.

$-\log p_y$

## Application and interpretation

CrossEntropyLoss normally expects raw logits and class indices.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

y=torch.zeros(5); p=torch.tensor([.1,.2,.3,.4,10.])
print('MSE',nn.functional.mse_loss(p,y),'MAE',nn.functional.l1_loss(p,y))
logits=torch.tensor([[3.,1.,0.],[0.,1.,3.]])
print('CE',nn.functional.cross_entropy(logits,torch.tensor([0,2])))
~~~

## Exercises and worked solution

**Core:** Compare MSE and MAE for residuals 0.1,0.2,0.3,0.4,10.

**Solution:** MSE=20.06 and MAE=2.2; squared loss is more sensitive to the outlier.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/08-loss-functions.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
