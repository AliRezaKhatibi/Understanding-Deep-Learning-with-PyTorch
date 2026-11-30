# Calculus | Study guide

## 13. Limits

## Learning objectives

- Explain limits using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

For small positive h, sin(h)≤h≤tan(h) implies cos(h)≤sin(h)/h≤1. The squeeze theorem and symmetry give the two-sided limit 1.

$$\lim_{h\to0}\frac{\sin h}{h}=1$$

## Application and interpretation

Continuity of activation and loss functions.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

h=T([.1,.01,.001,.0001]); v=torch.sin(h)/h; assert abs(v[-1]-1)<1e-7
series={'sin(h)/h':v}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Limits")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find lim (1-cos h)/h as h→0.

**Solution:** Zero, using the conjugate and the sine limit.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](13-limits.ipynb)

---

## 14. Derivative from first principles

## Learning objectives

- Explain derivative from first principles using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Expand (x+h)²-x²=2xh+h². Divide by h and take h→0 to obtain 2x.

$$f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}h$$

## Application and interpretation

Gradient calculations.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

h=T([.1,.01,.001]); v=((2+h)**2-4)/h; assert abs(v[-1]-4)<.002
series={'difference quotient':v,'exact':torch.full_like(v,4)}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Derivative from first principles")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Differentiate x³ from the definition.

**Solution:** Expansion gives 3x²+3xh+h² before taking the limit, hence 3x².

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](14-derivative.ipynb)

---

## 15. Product rule

## Learning objectives

- Explain product rule using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Add and subtract u(x+h)v(x) in the difference quotient of uv. Separate the two terms and use differentiability and continuity.

$$(uv)'=u'v+uv'$$

## Application and interpretation

Products of gates and activations.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=T(2.).requires_grad_(); y=x**2*torch.sin(x); g=torch.autograd.grad(y,x)[0]; expected=2*x*torch.sin(x)+x*x*torch.cos(x); assert torch.allclose(g,expected)
series={'product terms':torch.stack([2*x*torch.sin(x),x*x*torch.cos(x)]),'total':g.reshape(1)}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Product rule")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Differentiate x exp(x).

**Solution:** (1+x)exp(x).

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](15-product-rule.ipynb)

---

## 16. Chain rule

## Learning objectives

- Explain chain rule using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Compose the first-order local approximations of two differentiable functions. The derivative of the outer function at the inner output multiplies the inner derivative.

$$(f\circ g)'(x)=f'(g(x))g'(x)$$

## Application and interpretation

Backpropagation.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=T(2.).requires_grad_(); y=(3*x+1)**2; g=torch.autograd.grad(y,x)[0]; assert g==42
series={'inner derivative':T([3]),'outer derivative':T([14]),'combined':g.reshape(1)}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Chain rule")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Differentiate sin(x²).

**Solution:** 2x cos(x²).

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](16-chain-rule.ipynb)

---

## 17. Exponential and logarithm

## Learning objectives

- Explain exponential and logarithm using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

The derivative of exp(x) equals itself. Differentiating the inverse relation exp(log x)=x gives the derivative 1/x for positive x.

$$\frac{d}{dx}\log x=1/x,\quad (e^x)'=e^x$$

## Application and interpretation

Likelihood and log-domain numerical computations.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=torch.linspace(.2,3,50,dtype=torch.float64).requires_grad_(); g=torch.autograd.grad(torch.log(x).sum(),x)[0]; assert torch.allclose(g,1/x)
series={'log derivative':g,'exp derivative':torch.exp(x)}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Exponential and logarithm")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Differentiate log(2x) for x>0.

**Solution:** 1/x.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](17-exponential-log.ipynb)

---

## 18. Higher derivatives

## Learning objectives

- Explain higher derivatives using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

The second derivative measures change of slope and describes local curvature; differentiate x³ twice to get 6x.

$$f''(x)=(f'(x))'$$

## Application and interpretation

Hessians and curvature.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=T(2.).requires_grad_(); g=torch.autograd.grad(x**3,x,create_graph=True)[0]; h=torch.autograd.grad(g,x)[0]; assert h==12
series={'f,first,second':torch.stack([x**3,g,h])}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Higher derivatives")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find the third derivative of x³.

**Solution:** 6.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](18-higher-derivatives.ipynb)

---

## 19. Taylor approximations

## Learning objectives

- Explain taylor approximations using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Match derivatives at the expansion point to obtain polynomial coefficients. For exp(x) at zero, coefficients are 1/k!. The remainder controls approximation error.

$$e^x=1+x+x^2/2!+\cdots$$

## Application and interpretation

Local models and second-order optimization.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=torch.linspace(-1,1,80,dtype=torch.float64); y=torch.exp(x); p1=1+x; p2=p1+x*x/2; p3=p2+x**3/6
assert (y-p3).abs().max()<(y-p1).abs().max()
series={'exact':y,'degree 1':p1,'degree 3':p3}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Taylor approximations")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find the second-order Taylor polynomial of cos x at zero.

**Solution:** 1-x²/2.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](19-taylor.ipynb)

---

## 20. Critical points

## Learning objectives

- Explain critical points using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

An interior differentiable local extremum must have derivative zero, but that alone is insufficient. Examine signs or higher derivatives.

$$f'(x^*)=0$$

## Application and interpretation

Loss landscapes.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=torch.linspace(-2,2,101,dtype=torch.float64); f=x**4-2*x*x; assert torch.isclose((T(1.)**4-2*T(1.)**2),T(-1.))
series={'function':f,'derivative':4*x**3-4*x}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Critical points")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Classify critical points of x⁴-2x².

**Solution:** ±1 are minima; zero is a local maximum.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](20-critical-points.ipynb)

---

## 21. Definite integrals

## Learning objectives

- Explain definite integrals using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

The fundamental theorem relates a definite integral of a continuous function to an antiderivative. Integrating x² on [0,1] gives 1/3.

$$\int_0^1 x^2 dx=1/3$$

## Application and interpretation

Expected losses and probability densities.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

ns=[8,32,128]; vals=[]
for n in ns:
    x=torch.linspace(0,1,n+1,dtype=torch.float64); vals.append(torch.trapezoid(x*x,x))
v=torch.stack(vals); assert abs(v[-1]-1/3)<abs(v[0]-1/3)
series={'trapezoid errors':(v-1/3).abs()}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Definite integrals")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Integrate x³ on [0,2].

**Solution:** [x⁴/4] gives 4.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](21-integration.ipynb)

---

## 22. Sigmoid and saturation

## Learning objectives

- Explain sigmoid and saturation using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Differentiate (1+exp(-x))⁻¹ to obtain sigmoid(x)(1-sigmoid(x)). This approaches zero in both tails.

$$\sigma'(x)=\sigma(x)(1-\sigma(x))$$

## Application and interpretation

Vanishing gradients.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=torch.linspace(-8,8,81,dtype=torch.float64).requires_grad_(); s=torch.sigmoid(x); g=torch.autograd.grad(s.sum(),x)[0]; assert torch.allclose(g,s*(1-s))
series={'sigmoid':s,'derivative':g}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Sigmoid and saturation")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** What is the largest sigmoid derivative?

**Solution:** 1/4 at x=0.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](22-sigmoid.ipynb)

[Mathematical references](../REFERENCES.md)
