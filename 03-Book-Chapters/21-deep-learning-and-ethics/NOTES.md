# Chapter 21: Deep learning and ethics | Independent study guide

## Overview

Responsible model development requires examining who is affected, how data were collected, whether metrics reflect deployment harms, and which safeguards are needed. Group-wise evaluation can expose performance disparities but does not by itself identify causality or establish fairness. Privacy, transparency and oversight are context-dependent obligations.

## Prerequisites

Classification, evaluation, and probability.

## 1. Group-wise evaluation and threshold trade-offs

### Mathematical foundations

A global threshold can yield different conditional error rates across groups when score distributions differ. Equal opportunity compares true-positive rates; equalized odds compares both true-positive and false-positive rates. These metrics can conflict with other criteria, including calibration, when prevalence differs.

$$ \mathrm{TPR}_g=P(\hat Y=1\mid Y=1,G=g),\quad\mathrm{FPR}_g=P(\hat Y=1\mid Y=0,G=g) $$

### Worked numerical example

For group A, TP=40 and FN=10 give TPR=0.8; group B with TP=30 and FN=20 gives TPR=0.6. The gap is 0.2, or 20 percentage points.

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

g=torch.arange(2).repeat_interleave(400); y=(torch.rand(800)<.35).bool(); logits=torch.randn(800)+y.float()*(1.8-.8*g.float()); scores=logits.sigmoid(); thresholds=torch.linspace(.1,.9,41); metrics=[]
for k in [0,1]:
    sel=g==k; yy=y[sel]; ss=scores[sel]; assert yy.any() and (~yy).any(); tpr=[]; fpr=[]
    for t in thresholds:
        pred=ss>=t; tpr.append((pred&yy).sum().item()/yy.sum().item()); fpr.append((pred&~yy).sum().item()/(~yy).sum().item())
    metrics.append((tpr,fpr))
fig,axs=plt.subplots(1,2,figsize=(8,3.5));
for k,(tpr,fpr) in enumerate(metrics): axs[0].plot(thresholds,tpr,label=f'Group {k}'); axs[1].plot(thresholds,fpr,label=f'Group {k}')
for ax,title in zip(axs,['True-positive rate','False-positive rate']): ax.set(xlabel='threshold',ylabel=title); ax.legend()
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-group-wise-evaluation-and-threshold-trade-offs.png)

**Interpretation:** Toy group metrics are not a justification for using protected attributes or making high-stakes decisions; real deployment requires domain expertise and appropriate governance.

[Run notebook](01-group-wise-evaluation-and-threshold-trade-offs.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/21-deep-learning-and-ethics/01-group-wise-evaluation-and-threshold-trade-offs.ipynb)

### Practice

Does equalizing one metric guarantee a fair system?

**Worked answer:** No. Metrics capture only particular statistical properties. Consider measurement quality, affected stakeholders, error costs, deployment context, privacy and legal constraints.

**Further investigation:** Write a model card for the synthetic experiment describing intended use, excluded uses, data generation, metrics, limitations and necessary human oversight.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
