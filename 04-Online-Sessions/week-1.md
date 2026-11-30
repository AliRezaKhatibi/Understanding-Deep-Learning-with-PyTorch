# Week 1: Foundations and supervised learning

Proposed 120-minute guide; align with the approved course timetable.

| Block | Minutes |
|---|---:|
| Retrieval practice | 10 |
| Mathematical intuition | 30 |
| Derivation and examples | 30 |
| Live coding | 30 |
| Exercises and Q&A | 20 |

## Labs and learning checks

### Tensors and shapes

An affine layer contracts the input feature dimension and broadcasts its bias across examples. With X of shape (4,3) and W of shape (3,2), XW+b has shape (4,2). Each element is a dot product plus a bias.

[Notebook](../06-Jupyter-Notebooks/01-tensors.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/01-tensors.ipynb)

**Question:** Count the parameters of a 3-to-2 affine layer.

**Answer:** There are 3×2 weights and 2 biases, totaling 8.

### Derivatives and autograd

For f(x)=x³+2x, differentiating term by term gives f'(x)=3x²+2. At x=2 this is 14. Reverse-mode automatic differentiation propagates local sensitivities along a computation graph.

[Notebook](../06-Jupyter-Notebooks/02-autograd.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/02-autograd.ipynb)

**Question:** Compute the second derivative at x=2.

**Answer:** f''(x)=6x, so the answer is 12. Use create_graph=True to differentiate the first gradient.

### Linear regression

For prediction wx+b, MSE is the average squared residual. Its weight derivative is 2 mean((wx+b-y)x), and its bias derivative is 2 mean(wx+b-y). The experiment uses slope 3 and intercept 1 plus noise.

[Notebook](../06-Jupyter-Notebooks/03-linear-regression.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/03-linear-regression.ipynb)

**Question:** What happens when noise increases?

**Answer:** The irreducible expected squared error increases if independent zero-mean noise variance increases.

Exit ticket: report an observed result, its limitations, and a follow-up experiment.
