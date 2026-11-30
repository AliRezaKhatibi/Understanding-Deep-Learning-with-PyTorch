# JADE NOTES 17 | Sequence models

## Learning objectives

- Explain sequence models using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A GRU updates a hidden state in temporal order. For input (8,12,3) and hidden size 16, a single unidirectional batch-first GRU returns (8,12,16) and final state (1,8,16).

$h_t=f(x_t,h_{t-1})$

## Application and interpretation

Split temporal data by sequence or time to prevent leakage.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

x=torch.randn(8,12,3); gru=nn.GRU(3,16,batch_first=True); out,h=gru(x)
assert out.shape==(8,12,16)
print(out.shape,h.shape)
~~~

## Exercises and worked solution

**Core:** Reverse the time axis and compare outputs.

**Solution:** Outputs usually change because the recurrence depends on order.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/17-sequences.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
