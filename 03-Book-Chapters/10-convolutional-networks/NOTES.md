# Chapter 10: Convolutional networks | Independent study guide

## Overview

Convolutional layers exploit spatial structure through local receptive fields and parameter sharing. Stride, padding and dilation determine spatial output dimensions. Stacks of layers expand receptive fields, while pooling and striding alter spatial resolution.

## Prerequisites

Tensors, linear algebra, and neural network layers.

## 1. Spatial convolution and receptive fields

### Mathematical foundations

A spatial output element combines a kernel-sized neighborhood. Sharing one kernel across locations reduces parameters relative to fully connected maps. Padding adds boundary values, stride selects sampling locations, and dilation spaces kernel taps.

$$ H_{out}=\left\lfloor\frac{H+2P-D(K-1)-1}{S}+1\right\rfloor $$

### Worked numerical example

With H=32, K=3, P=1, D=1 and S=2, H_out=16. A single 3×3 kernel mapping one channel to two has 18 weights plus two biases.

### Reproducible PyTorch experiment

```python
import math
import numpy as np
import torch
from torch import nn
import matplotlib.pyplot as plt

torch.manual_seed(42)
np.random.seed(42)
torch.set_num_threads(1)
plt.rcParams.update({"axes.facecolor": "#fff8e7", "axes.grid": True, "axes.prop_cycle": plt.cycler(color=["#155e4e", "#c49c41", "#437b9d", "#a65d65"])})

x=torch.zeros(1,1,32,32); x[:,:,8:24,8:24]=1; k=torch.tensor([[-1.,0.,1.],[-2.,0.,2.],[-1.,0.,1.]]).reshape(1,1,3,3); kernels=torch.cat([k,k.transpose(-1,-2)],0); y=nn.functional.conv2d(x,kernels,padding=1,stride=2); assert y.shape==(1,2,16,16)
fig,axs=plt.subplots(1,3,figsize=(9,3)); axs[0].imshow(x[0,0],cmap='gray'); axs[0].set_title('Input'); axs[1].imshow(y[0,0],cmap='coolwarm'); axs[1].set_title('Vertical edges'); axs[2].imshow(y[0,1],cmap='coolwarm'); axs[2].set_title('Horizontal edges'); [ax.axis('off') for ax in axs]
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-spatial-convolution-and-receptive-fields.png)

**Interpretation:** PyTorch convolution operators use cross-correlation; distinguish translation equivariance from invariance.

[Run notebook](01-spatial-convolution-and-receptive-fields.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/10-convolutional-networks/01-spatial-convolution-and-receptive-fields.ipynb)

### Practice

What is the receptive field size of three stride-one 3×3 layers without dilation?

**Worked answer:** Starting at one pixel, each layer adds two to the receptive field: 1+3×2=7 in each spatial dimension.

**Further investigation:** Compare the output after shifting the input by one pixel at stride one and stride two, excluding boundary effects.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
