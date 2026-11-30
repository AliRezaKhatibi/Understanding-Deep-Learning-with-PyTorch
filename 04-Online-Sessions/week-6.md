# Week 6: Convolution and residual networks

Proposed 120-minute guide; align with the approved course timetable.

| Block | Minutes |
|---|---:|
| Retrieval practice | 10 |
| Mathematical intuition | 30 |
| Derivation and examples | 30 |
| Live coding | 30 |
| Exercises and Q&A | 20 |

## Labs and learning checks

### Convolutions

Spatial filters share weights across positions. PyTorch Conv2d implements cross-correlation; a vertical step activates a horizontal-difference kernel near the edge.

[Notebook](../06-Jupyter-Notebooks/15-convolutions.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/15-convolutions.ipynb)

**Question:** Transpose the edge filter and predict the interior response.

**Answer:** The transposed filter detects horizontal transitions, so the vertical step has near-zero interior response.

### Residual networks

A residual block computes y=x+F(x). Differentiation gives J=I+J_F, exposing an identity gradient contribution even if the residual Jacobian is small.

[Notebook](../06-Jupyter-Notebooks/16-residual-networks.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/16-residual-networks.ipynb)

**Question:** What if channel dimensions differ?

**Answer:** Use a suitable projection or other alignment before addition.

Exit ticket: report an observed result, its limitations, and a follow-up experiment.
