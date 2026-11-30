# Linear Algebra | Study guide

## 01. Vectors and linear combinations

## Learning objectives

- Explain vectors and linear combinations using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A linear combination αa+βb is formed componentwise. Distributivity proves linearity in the coefficients. For a=(1,2), b=(3,-1), 2a-b=(-1,5).

$$v=\alpha a+\beta b$$

## Application and interpretation

Feature combinations and affine layers.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

a=T([1,2]); b=T([3,-1]); v=2*a-b
assert torch.equal(v,T([-1,5]))
series={'a':a,'b':b,'2a-b':v}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Vectors and linear combinations")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Compute 3a+2b.

**Solution:** (9,4).

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](01-vectors.ipynb)

---

## 02. Dot product and angles

## Learning objectives

- Explain dot product and angles using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

The Euclidean inner product equals the product of norms times the cosine of the angle, by expanding squared distance and applying the cosine rule.

$$a^Tb=\|a\|\|b\|\cos\theta$$

## Application and interpretation

Cosine similarity and attention.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

a=T([1,0]); b=T([1,1]); c=(a@b)/(a.norm()*b.norm())
assert torch.allclose(c, T(2**-.5))
series={'cosine':c.reshape(1),'angle degrees':torch.rad2deg(torch.acos(c)).reshape(1)}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Dot product and angles")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find the angle between (1,2) and (2,-1).

**Solution:** The dot product is zero; the angle is 90 degrees.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](02-dot-product.ipynb)

---

## 03. Vector norms

## Learning objectives

- Explain vector norms using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

The p-norm summarizes magnitude for p≥1; p=1 sums absolute values, p=2 is Euclidean length, and infinity norm is the maximum absolute entry.

$$\|x\|_p=(\sum_i|x_i|^p)^{1/p}$$

## Application and interpretation

Gradient clipping and regularization.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=T([3,-4]); vals=T([x.norm(p=1),x.norm(),x.norm(p=float('inf'))]); assert torch.equal(vals,T([7,5,4]))
series={'L1,L2,Linf':vals}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Vector norms")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find these three norms of (-2,2,1).

**Solution:** 5, 3 and 2.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](03-norms.ipynb)

---

## 04. Matrix multiplication

## Learning objectives

- Explain matrix multiplication using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

The (i,j) entry of AB is the dot product of row i of A and column j of B. The contracted dimensions must agree; multiplication is generally noncommutative.

$$(AB)_{ij}=\sum_k A_{ik}B_{kj}$$

## Application and interpretation

Dense neural layers and attention.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

A=T([[1,2],[0,1]]); B=T([[2,0],[1,3]]); C=A@B
assert not torch.equal(C,B@A)
series={'AB':C.flatten(),'BA':(B@A).flatten()}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Matrix multiplication")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Multiply [[1,2],[0,1]] by [[2,0],[1,3]].

**Solution:** [[4,6],[1,3]].

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](04-matrix-products.ipynb)

---

## 05. Linear transformations

## Learning objectives

- Explain linear transformations using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Matrix maps preserve linear combinations by distributivity. An affine map with nonzero bias does not preserve the origin.

$$A(\alpha x+\beta y)=\alpha Ax+\beta Ay$$

## Application and interpretation

Affine layers versus linear operators.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

A=T([[2,1],[0,.5]]); x=T([1,2]); y=T([-2,1]); assert torch.allclose(A@(2*x+y),2*(A@x)+A@y)
series={'input':x,'transformed':A@x}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Linear transformations")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Is f(x)=Ax+b linear if b≠0?

**Solution:** No, f(0)=b rather than zero.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](05-linear-maps.ipynb)

---

## 06. Rank and null spaces

## Learning objectives

- Explain rank and null spaces using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Extend a basis of the kernel to a basis of the domain. Images of the added basis vectors form a basis of the image; rank plus nullity equals domain dimension.

$$\dim\ker A+\operatorname{rank}A=n$$

## Application and interpretation

Low-rank weights and bottlenecks.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

A=T([[1,2,3],[2,4,6]]); v=T([-2,1,0]); assert torch.equal(A@v,T([0,0])); assert torch.linalg.matrix_rank(A)==1
series={'singular values':torch.linalg.svdvals(A)}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Rank and null spaces")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find nullity for a 2×3 rank-one matrix.

**Solution:** 3-1=2.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](06-rank.ipynb)

---

## 07. Linear systems

## Learning objectives

- Explain linear systems using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

An invertible square matrix yields a unique solution to Ax=b. Direct numerical solvers avoid explicitly constructing the inverse.

$$Ax=b$$

## Application and interpretation

Least squares and second-order methods.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

A=T([[3,1],[1,2]]); b=T([9,8]); x=torch.linalg.solve(A,b); assert torch.allclose(A@x,b)
series={'solution':x,'residual':A@x-b}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Linear systems")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Solve 2x+y=5 and x-y=1.

**Solution:** Adding equations yields x=2 and y=1.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](07-systems.ipynb)

---

## 08. Eigenvalues and eigenvectors

## Learning objectives

- Explain eigenvalues and eigenvectors using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A nonzero eigenvector satisfies Av=λv. Thus A-λI is singular; for symmetric matrices eigenvectors can form an orthonormal basis.

$$Av=\lambda v$$

## Application and interpretation

Curvature and covariance.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

A=T([[2,1],[1,2]]); d,V=torch.linalg.eigh(A); assert torch.allclose(A@V,V*d)
series={'eigenvalues':d}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Eigenvalues and eigenvectors")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Find the eigenvalues of [[4,1],[1,4]].

**Solution:** 3 and 5, with eigenvectors (1,-1) and (1,1).

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](08-eigenvalues.ipynb)

---

## 09. Orthogonality and projections

## Learning objectives

- Explain orthogonality and projections using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Set p=cu and require (x-p)·u=0. Solving gives c=(x·u)/(u·u) for nonzero u.

$$p=\frac{x^Tu}{u^Tu}u$$

## Application and interpretation

Projection onto learned subspaces.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

x=T([3,4]); u=T([1,1]); p=(x@u)/(u@u)*u; assert torch.allclose((x-p)@u,T(0.))
series={'x':x,'projection':p,'residual':x-p}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Orthogonality and projections")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Project (3,4) onto the horizontal axis.

**Solution:** (3,0).

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](09-orthogonality.ipynb)

---

## 10. Singular value decomposition

## Learning objectives

- Explain singular value decomposition using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

AᵀA is positive semidefinite; its orthonormal eigenvectors are right singular vectors and square roots of eigenvalues are singular values. SVD reconstructs A from orthogonal factors.

$$A=U\Sigma V^T$$

## Application and interpretation

Model compression and PCA.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

A=T([[3,1],[0,2],[0,0]]); U,s,Vh=torch.linalg.svd(A,full_matrices=False); assert torch.allclose((U*s)@Vh,A)
series={'singular values':s}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Singular value decomposition")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** How do you construct a rank-one approximation?

**Solution:** Keep the largest singular value and its associated left and right singular vectors.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](10-svd.ipynb)

---

## 11. Least squares

## Learning objectives

- Explain least squares using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Differentiate squared residual norm to obtain 2Aᵀ(Ax-b). The normal equations characterize minimizers; QR and SVD avoid squaring the condition number.

$$A^T(Ax-b)=0$$

## Application and interpretation

Regression and linear baselines.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

A=T([[1,0],[1,1],[1,2]]); b=T([1,3,4]); x=torch.linalg.lstsq(A,b).solution; assert torch.allclose(A.T@(A@x-b),torch.zeros(2,dtype=A.dtype),atol=1e-9)
series={'observed':b,'fitted':A@x}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Least squares")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Why avoid explicitly solving normal equations for ill-conditioned matrices?

**Solution:** Their spectral condition number is squared when A has full column rank.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](11-least-squares.ipynb)

---

## 12. Principal component analysis

## Learning objectives

- Explain principal component analysis using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Maximize vᵀCv subject to unit norm. Lagrange multipliers give Cv=λv; the largest eigenvalue maximizes explained variance.

$$\max_{\|v\|=1}v^TCv$$

## Application and interpretation

Dimensionality reduction and representation analysis.

### Computational example

~~~python
import math
import torch
import matplotlib.pyplot as plt
torch.manual_seed(42)
T = lambda x: torch.as_tensor(x, dtype=torch.float64)
plt.rcParams.update({'figure.dpi': 105, 'axes.grid': True, 'axes.facecolor': '#fff8e7', 'axes.edgecolor': '#155e4e', 'axes.labelcolor': '#0b3b30'})

X=T([[1,1],[2,2.1],[3,2.9],[4,4.2]]); X=X-X.mean(0); C=X.T@X/(len(X)-1); d,V=torch.linalg.eigh(C); assert d[-1]>d[0]
series={'explained fractions':d.flip(0)/d.sum()}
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
ax.set(xlabel='Sample or component index', ylabel='Value', title="Principal component analysis")
ax.legend(fontsize=8); fig.tight_layout(); plt.show(); plt.close(fig)
~~~

## Exercises and worked solution

**Core:** Why center data before PCA?

**Solution:** The covariance then measures variation around the mean rather than the origin.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.

[Open notebook](12-pca.ipynb)

[Mathematical references](../REFERENCES.md)
