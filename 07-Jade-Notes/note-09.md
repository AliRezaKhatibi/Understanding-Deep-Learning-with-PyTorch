# JADE NOTES 09 | Gradient descent

## Learning objectives

- Explain gradient descent using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

For L(w)=w², the gradient is 2w and the update is w_next=(1-2η)w. The magnitude decreases precisely when 0<η<1; η=0.5 reaches zero immediately.

$w_{t+1}=w_t-\eta\nabla L(w_t)$

## Application and interpretation

Stable step sizes depend on curvature.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

for lr in [.05,.4,1.1]:
    w=torch.tensor(4.,requires_grad=True); hist=[]
    for _ in range(20):
        loss=w.square(); hist.append(loss.item()); g=torch.autograd.grad(loss,w)[0]
        w=(w-lr*g).detach().requires_grad_()
    plt.plot(hist,label=str(lr))
plt.yscale('log'); plt.legend(); plt.show()
~~~

## Exercises and worked solution

**Core:** Explain η=1 and η=1.1.

**Solution:** At 1 the sign alternates without decay. At 1.1 the magnitude grows by a factor of 1.2.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/09-gradient-descent.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
