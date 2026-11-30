# Week 5: Training and generalization

Proposed 120-minute guide; align with the approved course timetable.

| Block | Minutes |
|---|---:|
| Retrieval practice | 10 |
| Mathematical intuition | 30 |
| Derivation and examples | 30 |
| Live coding | 30 |
| Exercises and Q&A | 20 |

## Labs and learning checks

### Initialization and gradient flow

Under independent zero-mean assumptions, fan-in scaling controls the second moment of preactivations. ReLU retains approximately half the second moment of symmetric inputs; variance near 2/fan_in compensates for this.

[Notebook](../06-Jupyter-Notebooks/12-initialization.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/12-initialization.ipynb)

**Question:** Compare Kaiming initialization with excessively small weights.

**Answer:** Kaiming scaling can improve signal propagation; individual norms still vary.

### Generalization and learning curves

Training curves describe fitted data; validation curves describe held-out observations. A large gap may indicate overfitting, noise mismatch or distribution shift.

[Notebook](../06-Jupyter-Notebooks/13-generalization.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/13-generalization.ipynb)

**Question:** Why must the final test set remain untouched?

**Answer:** Using it for model selection adapts the model to test observations and biases the performance estimate.

### Regularization

L2 adds a squared-weight penalty. Inverted dropout uses a Bernoulli mask with keep probability q and output xm/q. Because E[m]=q, expected output equals x.

[Notebook](../06-Jupyter-Notebooks/14-regularization.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/14-regularization.ipynb)

**Question:** Explain dropout at q=0.5 in train and eval modes.

**Answer:** Training survivors are doubled and roughly half are zero; eval is identity.

Exit ticket: report an observed result, its limitations, and a follow-up experiment.
