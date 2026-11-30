# JADE NOTES 15 | Convolutions

## Learning objectives

- Explain convolutions using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Spatial filters share weights across positions. PyTorch Conv2d implements cross-correlation; a vertical step activates a horizontal-difference kernel near the edge.

$y_{ij}=\sum_{uv}K_{uv}x_{i+u,j+v}$

## Application and interpretation

Zero padding can cause boundary responses.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

x=torch.zeros(1,1,32,32); x[:,:,:,16:]=1
k=torch.tensor([[-1.,0.,1.],[-2.,0.,2.],[-1.,0.,1.]]).reshape(1,1,3,3)
y=nn.functional.conv2d(x,k,padding=1)
plt.imshow(y[0,0],cmap='coolwarm'); plt.colorbar(); plt.show()
~~~

## Exercises and worked solution

**Core:** Transpose the edge filter and predict the interior response.

**Solution:** The transposed filter detects horizontal transitions, so the vertical step has near-zero interior response.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/15-convolutions.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
