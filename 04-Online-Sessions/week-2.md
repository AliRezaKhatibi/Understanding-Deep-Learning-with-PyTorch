# Week 2: Classification and activations

Proposed 120-minute guide; align with the approved course timetable.

| Block | Minutes |
|---|---:|
| Retrieval practice | 10 |
| Mathematical intuition | 30 |
| Derivation and examples | 30 |
| Live coding | 30 |
| Exercises and Q&A | 20 |

## Labs and learning checks

### Binary classification

A binary logit z maps to probability sigmoid(z). Bernoulli negative log likelihood has logit derivative sigmoid(z)-y. Use BCEWithLogitsLoss for stable training.

[Notebook](../06-Jupyter-Notebooks/04-classification.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/04-classification.ipynb)

**Question:** Find the logit threshold corresponding to probability 0.8.

**Answer:** log(0.8/0.2)=log(4), approximately 1.386.

### Activation functions

Composing affine maps alone yields another affine map. ReLU, sigmoid, tanh and GELU introduce nonlinear representations. Sigmoid derivative p(1-p) is bounded by 1/4 and tends to zero in its tails.

[Notebook](../06-Jupyter-Notebooks/05-activations.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/05-activations.ipynb)

**Question:** Compare ReLU and LeakyReLU derivatives for negative input.

**Answer:** ReLU has derivative zero; LeakyReLU has its specified positive slope, for example 0.1.

Exit ticket: report an observed result, its limitations, and a follow-up experiment.
