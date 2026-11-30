# JADE NOTES 11 | SGD, momentum and Adam

## Learning objectives

- Explain sgd, momentum and adam using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

SGD follows a gradient estimate; momentum accumulates direction; Adam rescales bias-corrected first moments with second moments. The Hessian of a²+20b² is diag(2,40), with condition number 20.

$L(a,b)=a^2+20b^2$

## Application and interpretation

Training convergence does not guarantee better generalization.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

for name,cls,kwargs in [('SGD',torch.optim.SGD,{'lr':.02}),('Momentum',torch.optim.SGD,{'lr':.02,'momentum':.9}),('Adam',torch.optim.Adam,{'lr':.05})]:
    p=nn.Parameter(torch.tensor([3.,3.])); opt=cls([p],**kwargs); hist=[]
    for _ in range(100):
        opt.zero_grad(); loss=p[0]**2+20*p[1]**2; loss.backward(); opt.step(); hist.append(loss.item())
    plt.plot(hist,label=name)
plt.yscale('log'); plt.legend(); plt.show()
~~~

## Exercises and worked solution

**Core:** Does a single optimizer comparison establish universal superiority?

**Solution:** No. Compare tuned methods across objectives, seeds and equal budgets.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/11-optimizers.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
