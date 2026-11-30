# Statistics | Study guide

## 41. Sample mean and variance

## Learning objectives

- Explain sample mean and variance using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

The sample mean is unbiased for iid observations with finite mean. The expected sum of squared deviations about that estimated mean is (n-1)σ².

$$s^2=\frac{\sum_i(x_i-\bar x)^2}{n-1}$$

## Application and interpretation

Reporting repeated experiments.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=T([1,2,3,4,5]); assert x.mean()==3; assert x.var()==2.5
series={'sample':x,'centered':x-x.mean()}
for label, values in series.items():
    print(label, torch.as_tensor(values).detach().flatten()[:12])

fig, ax = plt.subplots(figsize=(7, 3.5))
for i, (label, values) in enumerate(series.items()):
    v = torch.as_tensor(values).detach().cpu().flatten()
    color = ['#155e4e','#c29a3d','#477eaa','#963f50'][i % 4]
    if len(v) == 1:
        ax.scatter([0], v.numpy(), label=label, color=color, s=55)
    else:
        ax.plot(range(len(v)), v.numpy(), marker='o' if len(v)<12 else None, label=label, color=color)
ax.set(xlabel='Sample or component index', ylabel='Value', title="Sample mean and variance")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find sample variance of (1,3).

**Solution:** Mean 2; squared deviations sum to 2, divide by 1.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](41-sample-statistics.ipynb)

---

## 42. Covariance and correlation

## Learning objectives

- Explain covariance and correlation using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Center the variables and normalize covariance by their standard deviations. Correlation equals the cosine between centered sample vectors.

$$r=\frac{\operatorname{Cov}(X,Y)}{s_Xs_Y}$$

## Application and interpretation

Feature relationships.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=T([1,2,3,4]); y=2*x+3; r=torch.corrcoef(torch.stack([x,y])); assert torch.allclose(r,torch.ones_like(r))
series={'x':x,'y':y}
for label, values in series.items():
    print(label, torch.as_tensor(values).detach().flatten()[:12])

fig, ax = plt.subplots(figsize=(7, 3.5))
for i, (label, values) in enumerate(series.items()):
    v = torch.as_tensor(values).detach().cpu().flatten()
    color = ['#155e4e','#c29a3d','#477eaa','#963f50'][i % 4]
    if len(v) == 1:
        ax.scatter([0], v.numpy(), label=label, color=color, s=55)
    else:
        ax.plot(range(len(v)), v.numpy(), marker='o' if len(v)<12 else None, label=label, color=color)
ax.set(xlabel='Sample or component index', ylabel='Value', title="Covariance and correlation")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find correlation between x and -2x+1 for nonconstant x.

**Solution:** -1.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](42-covariance.ipynb)

---

## 43. Sampling distributions

## Learning objectives

- Explain sampling distributions using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Independence removes cross-covariances from the variance of a sum. Therefore standard error of the mean is σ/√n.

$$\operatorname{SE}(\bar X)=\sigma/\sqrt n$$

## Application and interpretation

Confidence in metric estimates.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

ns=T([5,20,80]); empirical=[]
for n in ns.int().tolist(): empirical.append(torch.randn(3000,n,dtype=torch.float64).mean(1).std())
series={'empirical SE':torch.stack(empirical),'theory':ns.rsqrt()}
assert empirical[-1]<empirical[0]
for label, values in series.items():
    print(label, torch.as_tensor(values).detach().flatten()[:12])

fig, ax = plt.subplots(figsize=(7, 3.5))
for i, (label, values) in enumerate(series.items()):
    v = torch.as_tensor(values).detach().cpu().flatten()
    color = ['#155e4e','#c29a3d','#477eaa','#963f50'][i % 4]
    if len(v) == 1:
        ax.scatter([0], v.numpy(), label=label, color=color, s=55)
    else:
        ax.plot(range(len(v)), v.numpy(), marker='o' if len(v)<12 else None, label=label, color=color)
ax.set(xlabel='Sample or component index', ylabel='Value', title="Sampling distributions")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Compute SE for σ=4 and n=16.

**Solution:** 1.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](43-sampling.ipynb)

---

## 44. Maximum likelihood

## Learning objectives

- Explain maximum likelihood using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

For Bernoulli observations, log likelihood is k log p+(n-k)log(1-p). Its interior derivative vanishes at p=k/n; boundary cases use 0 or 1.

$$\hat p=\frac1n\sum_i x_i$$

## Application and interpretation

Negative log likelihood training.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=T([1,0,1,1,0]); p=torch.linspace(.01,.99,99,dtype=torch.float64); ll=x.sum()*p.log()+(len(x)-x.sum())*torch.log1p(-p); assert abs(p[ll.argmax()]-.6)<.011
series={'log likelihood':ll}
for label, values in series.items():
    print(label, torch.as_tensor(values).detach().flatten()[:12])

fig, ax = plt.subplots(figsize=(7, 3.5))
for i, (label, values) in enumerate(series.items()):
    v = torch.as_tensor(values).detach().cpu().flatten()
    color = ['#155e4e','#c29a3d','#477eaa','#963f50'][i % 4]
    if len(v) == 1:
        ax.scatter([0], v.numpy(), label=label, color=color, s=55)
    else:
        ax.plot(range(len(v)), v.numpy(), marker='o' if len(v)<12 else None, label=label, color=color)
ax.set(xlabel='Sample or component index', ylabel='Value', title="Maximum likelihood")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find the MLE for 7 successes in 10 trials.

**Solution:** 0.7.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](44-mle.ipynb)

---

## 45. Confidence intervals

## Learning objectives

- Explain confidence intervals using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

For iid normal data with known σ, the standardized sample mean is standard normal. Invert its central 95% probability to form the interval.

$$\bar x\pm1.96\sigma/\sqrt n$$

## Application and interpretation

Uncertainty reporting.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=torch.randn(3000,25,dtype=torch.float64).mean(1); coverage=(x.abs()<=1.96/5).double().mean(); assert .91<coverage<.98
series={'empirical coverage':coverage.reshape(1),'nominal':T([.95])}
for label, values in series.items():
    print(label, torch.as_tensor(values).detach().flatten()[:12])

fig, ax = plt.subplots(figsize=(7, 3.5))
for i, (label, values) in enumerate(series.items()):
    v = torch.as_tensor(values).detach().cpu().flatten()
    color = ['#155e4e','#c29a3d','#477eaa','#963f50'][i % 4]
    if len(v) == 1:
        ax.scatter([0], v.numpy(), label=label, color=color, s=55)
    else:
        ax.plot(range(len(v)), v.numpy(), marker='o' if len(v)<12 else None, label=label, color=color)
ax.set(xlabel='Sample or component index', ylabel='Value', title="Confidence intervals")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find half-width for σ=2,n=100.

**Solution:** 1.96×2/10=0.392.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](45-confidence-interval.ipynb)

---

## 46. Hypothesis testing

## Learning objectives

- Explain hypothesis testing using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A two-sided standard-normal test uses the probability of values with absolute magnitude at least that observed under the null. It does not give the probability the null is true.

$$p=2(1-\Phi(|z|))$$

## Application and interpretation

Controlled model comparisons.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

z=T([0,1,1.96,3]); p=torch.erfc(z.abs()/math.sqrt(2)); assert abs(p[2]-.05)<.001
series={'two-sided p-values':p}
for label, values in series.items():
    print(label, torch.as_tensor(values).detach().flatten()[:12])

fig, ax = plt.subplots(figsize=(7, 3.5))
for i, (label, values) in enumerate(series.items()):
    v = torch.as_tensor(values).detach().cpu().flatten()
    color = ['#155e4e','#c29a3d','#477eaa','#963f50'][i % 4]
    if len(v) == 1:
        ax.scatter([0], v.numpy(), label=label, color=color, s=55)
    else:
        ax.plot(range(len(v)), v.numpy(), marker='o' if len(v)<12 else None, label=label, color=color)
ax.set(xlabel='Sample or component index', ylabel='Value', title="Hypothesis testing")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Interpret p=0.05.

**Solution:** Under the null and test assumptions, the probability of a result at least as extreme is 5%.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](46-hypothesis-tests.ipynb)

---

## 47. Bootstrap uncertainty

## Learning objectives

- Explain bootstrap uncertainty using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Resampling with replacement from the empirical distribution approximates sampling variability for appropriate statistics and iid data.

$$\hat\theta^{*(b)}=T(X^{*(b)})$$

## Application and interpretation

Metric confidence intervals.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=T([1,2,3,5,8,13]); idx=torch.randint(len(x),(2000,len(x))); means=x[idx].mean(1); q=torch.quantile(means,T([.025,.975])); assert q[0]<x.mean()<q[1]
series={'bootstrap quantiles':q,'observed mean':x.mean().reshape(1)}
for label, values in series.items():
    print(label, torch.as_tensor(values).detach().flatten()[:12])

fig, ax = plt.subplots(figsize=(7, 3.5))
for i, (label, values) in enumerate(series.items()):
    v = torch.as_tensor(values).detach().cpu().flatten()
    color = ['#155e4e','#c29a3d','#477eaa','#963f50'][i % 4]
    if len(v) == 1:
        ax.scatter([0], v.numpy(), label=label, color=color, s=55)
    else:
        ax.plot(range(len(v)), v.numpy(), marker='o' if len(v)<12 else None, label=label, color=color)
ax.set(xlabel='Sample or component index', ylabel='Value', title="Bootstrap uncertainty")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Why is ordinary bootstrap unsuitable for dependent time series?

**Solution:** It destroys temporal dependence; a suitable block bootstrap may preserve it.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](47-bootstrap.ipynb)

---

## 48. Bias–variance decomposition

## Learning objectives

- Explain bias–variance decomposition using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Add and subtract the mean prediction inside squared error. The cross term has expectation zero, leaving squared bias plus variance for a fixed target.

$$E[(\hat f-f)^2]=\operatorname{Bias}^2+\operatorname{Var}(\hat f)$$

## Application and interpretation

Generalization analysis.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

pred=T([1,2,4,5]); target=T(2.); bias=pred.mean()-target; var=pred.var(unbiased=False); mse=(pred-target).square().mean(); assert torch.allclose(mse,bias*bias+var)
series={'bias squared, variance, MSE':torch.stack([bias*bias,var,mse])}
for label, values in series.items():
    print(label, torch.as_tensor(values).detach().flatten()[:12])

fig, ax = plt.subplots(figsize=(7, 3.5))
for i, (label, values) in enumerate(series.items()):
    v = torch.as_tensor(values).detach().cpu().flatten()
    color = ['#155e4e','#c29a3d','#477eaa','#963f50'][i % 4]
    if len(v) == 1:
        ax.scatter([0], v.numpy(), label=label, color=color, s=55)
    else:
        ax.plot(range(len(v)), v.numpy(), marker='o' if len(v)<12 else None, label=label, color=color)
ax.set(xlabel='Sample or component index', ylabel='Value', title="Bias–variance decomposition")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** What if the estimator is unbiased?

**Solution:** MSE relative to the fixed target equals variance.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](48-bias-variance.ipynb)

[Mathematical references](../REFERENCES.md)
