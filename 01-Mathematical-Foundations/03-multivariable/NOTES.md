# Multivariable Calculus | Study guide

## 23. Partial derivatives

## Learning objectives

- Explain partial derivatives using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Hold other coordinates fixed while differentiating one coordinate. For f=x²y, the gradient is (2xy,x²).

$$\partial_x(x^2y)=2xy$$

## Application and interpretation

Parameter gradients.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=T([2,3]).requires_grad_(); f=x[0]**2*x[1]; g=torch.autograd.grad(f,x)[0]; assert torch.equal(g,T([12,4]))
series={'gradient':g}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Partial derivatives")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find the y partial derivative.

**Solution:** x².

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](23-partials.ipynb)

---

## 24. Gradient and steepest ascent

## Learning objectives

- Explain gradient and steepest ascent using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

The directional derivative along a unit vector u is ∇f·u. Cauchy-Schwarz bounds it by the gradient norm, attained in the gradient direction.

$$D_u f=\nabla f^Tu$$

## Application and interpretation

Gradient descent.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

g=T([3,4]); theta=torch.linspace(0,2*math.pi,100,dtype=torch.float64); U=torch.stack([theta.cos(),theta.sin()],1); v=U@g
assert torch.allclose(g@(g/g.norm()),g.norm())
series={'directional derivative':v}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Gradient and steepest ascent")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find the unit steepest descent direction for gradient (3,4).

**Solution:** (-3/5,-4/5).

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](24-gradient.ipynb)

---

## 25. Jacobian

## Learning objectives

- Explain jacobian using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

The Jacobian stacks output derivatives with respect to input coordinates. It maps small input perturbations to first-order output changes.

$$J_{ij}=\partial f_i/\partial x_j$$

## Application and interpretation

Vector-Jacobian products.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

f=lambda x: torch.stack([x[0]*x[1],x[0]**2+x[1]]); x=T([2,3]); J=torch.autograd.functional.jacobian(f,x); assert torch.equal(J,T([[3,2],[4,1]]))
series={'row 1':J[0],'row 2':J[1]}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Jacobian")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find the Jacobian of (x+y,x-y).

**Solution:** [[1,1],[1,-1]].

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](25-jacobian.ipynb)

---

## 26. Hessian

## Learning objectives

- Explain hessian using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

The Hessian contains second partial derivatives; equality of mixed partials holds under continuous second derivatives. Its spectrum determines local quadratic curvature.

$$H_{ij}=\partial_i\partial_j f$$

## Application and interpretation

Second-order optimization.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

f=lambda x: x[0]**2+3*x[0]*x[1]+5*x[1]**2; H=torch.autograd.functional.hessian(f,T([1,2])); assert torch.equal(H,T([[2,3],[3,10]]))
series={'eigenvalues':torch.linalg.eigvalsh(H)}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Hessian")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find the Hessian of x²+y².

**Solution:** 2I.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](26-hessian.ipynb)

---

## 27. Multivariate chain rule

## Learning objectives

- Explain multivariate chain rule using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Compose linear approximations of differentiable vector functions to obtain J_f J_g. Dimensions must match the intermediate representation.

$$J_{f\circ g}=J_fJ_g$$

## Application and interpretation

Layerwise backpropagation.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

A=T([[1,2],[3,4]]); x=T([.3,.5]); f=lambda z: torch.sin(A@z); J=torch.autograd.functional.jacobian(f,x); assert torch.allclose(J,torch.diag(torch.cos(A@x))@A)
series={'Jacobian entries':J.flatten()}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Multivariate chain rule")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** For f(z)=sum(z) and z=Ax, find the input gradient.

**Solution:** Aᵀ1.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](27-multivariate-chain.ipynb)

---

## 28. Quadratic forms

## Learning objectives

- Explain quadratic forms using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Differentiate xᵀAx componentwise. Each coordinate contributes through both occurrences of x, giving (A+Aᵀ)x.

$$\nabla(x^TAx)=(A+A^T)x$$

## Application and interpretation

Quadratic losses and regularization.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

A=T([[2,1],[3,4]]); x=T([1,2]).requires_grad_(); g=torch.autograd.grad(x@A@x,x)[0]; assert torch.allclose(g,(A+A.T)@x)
series={'gradient':g}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Quadratic forms")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Simplify the gradient for symmetric A.

**Solution:** 2Ax.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](28-quadratic-forms.ipynb)

---

## 29. Lagrange multipliers

## Learning objectives

- Explain lagrange multipliers using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

At a constrained local extremum with nonzero constraint gradient, feasible tangent directions have zero first-order objective change. Thus gradients are parallel.

$$\nabla f=\lambda\nabla g$$

## Application and interpretation

Constrained optimization.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

theta=torch.linspace(0,2*math.pi,361,dtype=torch.float64); val=3*theta.cos()+4*theta.sin(); assert abs(val.max()-5)<.001
series={'objective on unit circle':val}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Lagrange multipliers")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Maximize x+y on the unit circle.

**Solution:** √2 at (1/√2,1/√2).

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](29-lagrange.ipynb)

---

## 30. Second-order local geometry

## Learning objectives

- Explain second-order local geometry using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Apply scalar Taylor expansion to t↦f(x+td); the first and second derivatives are gᵀd and dᵀHd. Opposite curvature signs indicate a saddle at a stationary point.

$$f(x+d)\approx f(x)+g^Td+\tfrac12d^THd$$

## Application and interpretation

Nonconvex loss landscapes.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

t=torch.linspace(-2,2,81,dtype=torch.float64); H=T([[2,0],[0,-2]]); assert torch.linalg.eigvalsh(H)[0]<0
series={'x direction':t*t,'y direction':-t*t}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Second-order local geometry")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Classify a stationary point with indefinite Hessian.

**Solution:** A saddle point.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](30-second-order.ipynb)

[Mathematical references](../REFERENCES.md)
