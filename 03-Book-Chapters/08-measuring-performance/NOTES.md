# Chapter 8: Measuring performance | Independent study guide

## Overview

Model evaluation estimates the behavior of a fitted predictor on observations not used for optimization. Classification accuracy can hide asymmetric errors and imbalance. Threshold selection, calibration and uncertainty estimation answer different questions. A final test set is useful only if it is kept independent of model development.

## Prerequisites

Probability, statistics, and supervised learning.

## 1. Thresholds, precision, recall and ROC

### Mathematical foundations

A probability threshold determines a binary decision. Lowering it increases the predicted-positive set, so recall and false-positive rate cannot decrease, although precision need not move monotonically. A ROC curve compares these two rates over thresholds.

$$ \mathrm{TPR}=TP/(TP+FN),\quad\mathrm{FPR}=FP/(FP+TN) $$

### Worked numerical example

For TP=30, FP=10, FN=20, TN=40, recall=0.6, precision=0.75 and FPR=0.2.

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

y=torch.cat([torch.zeros(160),torch.ones(40)]).bool(); scores=torch.cat([torch.randn(160),torch.randn(40)+1.5]).sigmoid(); thresholds=torch.cat([torch.tensor([1.01]),torch.linspace(1,0,101),torch.tensor([-.01])]); tpr=[]; fpr=[]; prec=[]
for t in thresholds:
    p=scores>=t; tp=(p&y).sum().item(); fp=(p&~y).sum().item(); tpr.append(tp/y.sum().item()); fpr.append(fp/(~y).sum().item()); prec.append(tp/max(tp+fp,1))
assert tpr[0]==fpr[0]==0 and tpr[-1]==fpr[-1]==1
auc=np.sum((np.asarray(tpr[1:])+np.asarray(tpr[:-1]))*np.diff(fpr)/2); fig,axs=plt.subplots(1,2,figsize=(9,3.5)); axs[0].plot(fpr,tpr,label=f'AUC {auc:.3f}'); axs[0].plot([0,1],[0,1],'--'); axs[0].legend(); axs[0].set(xlabel='FPR',ylabel='TPR'); axs[1].plot(tpr,prec); axs[1].set(xlabel='Recall',ylabel='Precision')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-thresholds-precision-recall-and-roc.png)

**Interpretation:** Do not tune thresholds on the final test set; distinguish calibration from ranking ability.

[Run notebook](01-thresholds-precision-recall-and-roc.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/08-measuring-performance/01-thresholds-precision-recall-and-roc.ipynb)

### Practice

If the positive prevalence changes but both conditional score distributions remain fixed, which curve is more sensitive to prevalence?

**Worked answer:** Precision-recall depends directly on prevalence through precision. ROC rates are conditional on class and remain unchanged under this assumption.

**Further investigation:** Choose a threshold on a validation set with a prescribed minimum recall and evaluate it on separate simulated data.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
