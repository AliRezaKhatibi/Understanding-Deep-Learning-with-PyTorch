# Week 4: Optimization and backpropagation

Proposed 120-minute guide; align with the approved course timetable.

| Block | Minutes |
|---|---:|
| Retrieval practice | 10 |
| Mathematical intuition | 30 |
| Derivation and examples | 30 |
| Live coding | 30 |
| Exercises and Q&A | 20 |

## Labs and learning checks

### Gradient descent

For L(w)=w², the gradient is 2w and the update is w_next=(1-2η)w. The magnitude decreases precisely when 0<η<1; η=0.5 reaches zero immediately.

[Notebook](../06-Jupyter-Notebooks/09-gradient-descent.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/09-gradient-descent.ipynb)

**Question:** Explain η=1 and η=1.1.

**Answer:** At 1 the sign alternates without decay. At 1.1 the magnitude grows by a factor of 1.2.

### Backpropagation

Backpropagation reuses intermediate derivatives. For y=wx and L=(y-t)², the chain rule gives dL/dw=2(y-t)x. With w=2,x=3,t=1 the gradient is 30.

[Notebook](../06-Jupyter-Notebooks/10-backpropagation.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/10-backpropagation.ipynb)

**Question:** Add a bias initialized to zero and find its derivative.

**Answer:** The bias derivative is 2(y-t)=10; the weight derivative remains 30.

### SGD, momentum and Adam

SGD follows a gradient estimate; momentum accumulates direction; Adam rescales bias-corrected first moments with second moments. The Hessian of a²+20b² is diag(2,40), with condition number 20.

[Notebook](../06-Jupyter-Notebooks/11-optimizers.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/11-optimizers.ipynb)

**Question:** Does a single optimizer comparison establish universal superiority?

**Answer:** No. Compare tuned methods across objectives, seeds and equal budgets.

Exit ticket: report an observed result, its limitations, and a follow-up experiment.
