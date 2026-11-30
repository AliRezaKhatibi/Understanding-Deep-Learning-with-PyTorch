# Week 8: Representation and evaluation

Proposed 120-minute guide; align with the approved course timetable.

| Block | Minutes |
|---|---:|
| Retrieval practice | 10 |
| Mathematical intuition | 30 |
| Derivation and examples | 30 |
| Live coding | 30 |
| Exercises and Q&A | 20 |

## Labs and learning checks

### Autoencoders

An encoder and decoder minimize reconstruction error through a latent representation. A linear 4→2→4 autoencoder can represent a rank-two linear subspace.

[Notebook](../06-Jupyter-Notebooks/19-autoencoders.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/19-autoencoders.ipynb)

**Question:** Reduce the bottleneck to one for truly rank-two data.

**Answer:** A rank-one linear representation cannot exactly reconstruct both independent directions.

### Evaluation and reproducibility

A confusion matrix counts true and predicted classes. With TP=3, FP=1, FN=1, TN=2, precision and recall are both 0.75.

[Notebook](../06-Jupyter-Notebooks/20-evaluation.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/20-evaluation.ipynb)

**Question:** Compute F1, specificity and accuracy.

**Answer:** F1=0.75, specificity=2/3, accuracy=5/7.

Exit ticket: report an observed result, its limitations, and a follow-up experiment.
