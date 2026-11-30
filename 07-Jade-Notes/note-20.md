# JADE NOTES 20 | Evaluation and reproducibility

## Learning objectives

- Explain evaluation and reproducibility using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A confusion matrix counts true and predicted classes. With TP=3, FP=1, FN=1, TN=2, precision and recall are both 0.75.

$\mathrm{Recall}=TP/(TP+FN)$

## Application and interpretation

Handle zero denominators explicitly and report independent test results.

## Worked computational example

~~~python
import torch
from torch import nn
import matplotlib.pyplot as plt
torch.manual_seed(42)

y=torch.tensor([0,0,0,1,1,1,1]); p=torch.tensor([0,1,0,1,0,1,1])
cm=torch.bincount(2*y+p,minlength=4).reshape(2,2)
tn,fp,fn,tp=cm.flatten().tolist()
print(cm,'precision',tp/(tp+fp),'recall',tp/(tp+fn))
plt.imshow(cm); plt.colorbar(); plt.show()
~~~

## Exercises and worked solution

**Core:** Compute F1, specificity and accuracy.

**Solution:** F1=0.75, specificity=2/3, accuracy=5/7.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

## Further reading

- [Executable notebook](../06-Jupyter-Notebooks/20-evaluation.ipynb)
- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)
- [PyTorch documentation](https://pytorch.org/docs/stable/)

Alireza Khatibi | Shahid Majid Tajan Jari Academy
