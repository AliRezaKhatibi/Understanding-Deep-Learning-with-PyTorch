# JADE NOTES 03 | Linear regression

## Learning objectives

- Explain linear regression using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

For prediction wx+b, MSE is the average squared residual. Its weight derivative is 2 mean((wx+b-y)x), and its bias derivative is 2 mean(wx+b-y). The experiment uses slope 3 and intercept 1 plus noise.

$L=\frac{1}{n}\sum_i(\hat y_i-y_i)^2$

## Application and interpretation

Training loss is not an estimate of test performance.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

x=torch.linspace(-2,2,100).unsqueeze(1)
y=3*x+1+.1*torch.randn_like(x)
model=nn.Linear(1,1)
opt=torch.optim.SGD(model.parameters(),lr=.1)
losses=[]
for _ in range(100):
    opt.zero_grad(); loss=(model(x)-y).square().mean(); loss.backward(); opt.step(); losses.append(loss.item())
print(model.weight.item(),model.bias.item())
plt.plot(losses); plt.yscale('log'); plt.show()
~~~

## Exercises and worked solution

**Core:** What happens when noise increases?

**Solution:** The irreducible expected squared error increases if independent zero-mean noise variance increases.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/03-linear-regression.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
