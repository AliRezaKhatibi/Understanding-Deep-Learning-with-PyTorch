# JADE NOTES 04 | Binary classification

## Learning objectives

- Explain binary classification using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A binary logit z maps to probability sigmoid(z). Bernoulli negative log likelihood has logit derivative sigmoid(z)-y. Use BCEWithLogitsLoss for stable training.

$p=\sigma(z)$

## Application and interpretation

Choose thresholds on validation data, not the test set.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

x=torch.randn(256,2)
y=(x[:,0]+x[:,1]>0).float().unsqueeze(1)
m=nn.Linear(2,1); opt=torch.optim.Adam(m.parameters(),lr=.05)
for _ in range(100):
    opt.zero_grad(); loss=nn.functional.binary_cross_entropy_with_logits(m(x),y); loss.backward(); opt.step()
with torch.no_grad():
    print('training accuracy:',((m(x)>0)==y.bool()).float().mean().item())
~~~

## Exercises and worked solution

**Core:** Find the logit threshold corresponding to probability 0.8.

**Solution:** log(0.8/0.2)=log(4), approximately 1.386.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/04-classification.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
