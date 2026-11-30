# Week 3: Shallow and deep networks

Proposed 120-minute guide; align with the approved course timetable.

| Block | Minutes |
|---|---:|
| Retrieval practice | 10 |
| Mathematical intuition | 30 |
| Derivation and examples | 30 |
| Live coding | 30 |
| Exercises and Q&A | 20 |

## Labs and learning checks

### Shallow neural networks

A hidden nonlinear layer combines learned features. XOR labels opposite corners alike; no single affine decision boundary separates the two classes. Nonlinear hidden units can form multiple regions.

[Notebook](../06-Jupyter-Notebooks/06-shallow-networks.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/06-shallow-networks.ipynb)

**Question:** Remove the hidden layer in the XOR experiment.

**Answer:** The affine classifier cannot correctly classify all four corners simultaneously.

### Deep networks

A deep network composes multiple transformations. A dense layer from m to n has mn+n trainable parameters. Depth can produce hierarchical representations but does not ensure effective optimization.

[Notebook](../06-Jupyter-Notebooks/07-deep-networks.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/07-deep-networks.ipynb)

**Question:** Count parameters for widths 2,16,16,1.

**Answer:** 48+272+17=337 parameters.

### Loss functions

MSE penalizes residuals quadratically, while MAE penalizes them linearly. Categorical cross entropy equals logsumexp(logits) minus the target logit. Huber loss combines quadratic and linear regimes.

[Notebook](../06-Jupyter-Notebooks/08-loss-functions.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/08-loss-functions.ipynb)

**Question:** Compare MSE and MAE for residuals 0.1,0.2,0.3,0.4,10.

**Answer:** MSE=20.06 and MAE=2.2; squared loss is more sensitive to the outlier.

Exit ticket: report an observed result, its limitations, and a follow-up experiment.
