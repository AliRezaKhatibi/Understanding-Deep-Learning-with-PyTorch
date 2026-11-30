# Probability | Study guide

## 31. Events and probability

## Learning objectives

- Explain events and probability using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Adding probabilities of two events counts their intersection twice. Subtract the intersection to obtain the union probability.

$$P(A\cup B)=P(A)+P(B)-P(A\cap B)$$

## Application and interpretation

Dataset event probabilities.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

s=torch.arange(1,7); a=s%2==0; b=s>3; p=lambda m:m.double().mean(); assert torch.allclose(p(a|b),p(a)+p(b)-p(a&b))
series={'A,B,intersection,union':torch.stack([p(a),p(b),p(a&b),p(a|b)])}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Events and probability")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** For a fair die, find P(even or greater than 4).

**Solution:** Outcomes 2,4,5,6: 4/6.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](31-events.ipynb)

---

## 32. Conditional probability

## Learning objectives

- Explain conditional probability using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Restrict the sample space to B and renormalize its mass. The definition requires P(B)>0.

$$P(A|B)=P(A\cap B)/P(B)$$

## Application and interpretation

Conditional prediction.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

s=torch.arange(1,7); b=s>3; a=s%2==0; p=(a&b).sum()/b.sum(); assert abs(p-2/3)<1e-6
series={'conditional':p.reshape(1)}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Conditional probability")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find P(even given die roll >4).

**Solution:** 1/2.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](32-conditional.ipynb)

---

## 33. Bayes theorem

## Learning objectives

- Explain bayes theorem using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Express the joint probability as P(A given B)P(B) and P(B given A)P(A), then equate and divide by P(B).

$$P(A|B)=\frac{P(B|A)P(A)}{P(B)}$$

## Application and interpretation

Probabilistic classification.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

prior=T([.01,.1,.5]); post=.9*prior/(.9*prior+.05*(1-prior)); assert post[0]<.2
series={'prior':prior,'posterior':post}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Bayes theorem")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** With prior 0.1, likelihoods 0.9 and 0.05, find the posterior.

**Solution:** 0.09/(0.09+0.045)=2/3.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](33-bayes.ipynb)

---

## 34. Independence

## Learning objectives

- Explain independence using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Independent events have joint probability equal to the product of marginals. Independence is stronger than zero correlation in general.

$$P(A\cap B)=P(A)P(B)$$

## Application and interpretation

Sampling assumptions.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

s=torch.cartesian_prod(torch.arange(2),torch.arange(2)); a=s[:,0]==1; b=s[:,1]==1; assert (a&b).double().mean()==a.double().mean()*b.double().mean()
series={'joint versus product':T([.25,.25])}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Independence")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find the probability of two heads in independent fair tosses.

**Solution:** 1/4.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](34-independence.ipynb)

---

## 35. Random variables and expectation

## Learning objectives

- Explain random variables and expectation using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Expectation is a probability-weighted average; linearity follows by distributing the sum or integral.

$$E[X]=\sum_xxp(x)$$

## Application and interpretation

Expected risk.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=T([0,1,2]); p=T([.2,.5,.3]); e=(x*p).sum(); assert torch.allclose(e,T(1.1))
series={'mass':p,'weighted values':x*p}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Random variables and expectation")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find the expected value of a fair die.

**Solution:** (1+2+3+4+5+6)/6=3.5.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](35-random-variables.ipynb)

---

## 36. Variance

## Learning objectives

- Explain variance using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Expand E[(X-μ)²] to obtain E[X²]-μ². Variance is nonnegative and scales quadratically under scalar multiplication.

$$\operatorname{Var}X=E[X^2]-(E[X])^2$$

## Application and interpretation

Gradient noise and uncertainty.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=T([0,1,2]); p=T([.2,.5,.3]); e=(x*p).sum(); v=((x-e)**2*p).sum(); assert torch.allclose(v,(x*x*p).sum()-e*e)
series={'weighted square deviations':(x-e)**2*p}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Variance")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find the variance of Bernoulli(p).

**Solution:** p-p²=p(1-p).

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](36-variance.ipynb)

---

## 37. Bernoulli and binomial

## Learning objectives

- Explain bernoulli and binomial using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

For n independent Bernoulli trials, each sequence with k successes has probability p^k(1-p)^(n-k). Count sequences with the binomial coefficient.

$$P(X=k)=\binom nkp^k(1-p)^{n-k}$$

## Application and interpretation

Binary targets and count models.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

n=8;p=.3;k=torch.arange(n+1,dtype=torch.float64); pmf=torch.exp(torch.distributions.Binomial(n,p).log_prob(k)); assert abs(pmf.sum()-1)<1e-6
series={'binomial pmf':pmf}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Bernoulli and binomial")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find the mean for n=8,p=0.3.

**Solution:** np=2.4.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](37-bernoulli-binomial.ipynb)

---

## 38. Gaussian distribution

## Learning objectives

- Explain gaussian distribution using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

The transformation Z=(X-μ)/σ standardizes a normal variable. The normal density integrates to one, and affine scaling multiplies variance by the squared scale.

$$p(x)=\frac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/(2\sigma^2)}$$

## Application and interpretation

Noise models and latent priors.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=torch.linspace(-8,8,501,dtype=torch.float64); p=torch.exp(torch.distributions.Normal(0.,1.).log_prob(x)); assert abs(torch.trapezoid(p,x)-1)<1e-6
series={'standard normal density':p}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Gaussian distribution")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find Var(3Z+2) for standard normal Z.

**Solution:** 9.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](38-normal.ipynb)

---

## 39. Joint and marginal distributions

## Learning objectives

- Explain joint and marginal distributions using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Sum a joint mass function over the unwanted variable to obtain a marginal. Conditional distributions are obtained by dividing by the appropriate marginal.

$$p_X(x)=\sum_y p(x,y)$$

## Application and interpretation

Latent variable models.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

P=T([[.1,.2],[.3,.4]]); px=P.sum(1); py=P.sum(0); assert torch.allclose(px,T([.3,.7])); assert torch.allclose(py.sum(),T(1.))
series={'X marginal':px,'Y marginal':py}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Joint and marginal distributions")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** For joint table [[.1,.2],[.3,.4]], find P(Y=0).

**Solution:** .1+.3=.4.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](39-joint-marginal.ipynb)

---

## 40. Law of large numbers and CLT

## Learning objectives

- Explain law of large numbers and clt using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

For iid variables with finite variance, Var(mean)=σ²/n. The classical CLT gives a standard normal limit for the standardized mean when variance is positive.

$$\sqrt n(\bar X-\mu)/\sigma\Rightarrow N(0,1)$$

## Application and interpretation

Minibatch noise and evaluation uncertainty.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

ns=[4,16,64,256]; errs=[]
for n in ns:
    sample=torch.rand(4000,n,dtype=torch.float64).mean(1); errs.append(sample.var())
v=torch.stack(errs); assert v[-1]<v[0]
series={'empirical variance':v,'theory':1/(12*T(ns))}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Law of large numbers and CLT")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** What happens to standard error when n quadruples?

**Solution:** It halves.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](40-lln-clt.ipynb)

[Mathematical references](../REFERENCES.md)
