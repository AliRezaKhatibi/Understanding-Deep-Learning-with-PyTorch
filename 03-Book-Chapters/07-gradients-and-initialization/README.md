# Chapter 7: Gradients and initialization

Backpropagation propagates vector-Jacobian products through compositions. Long products of Jacobians may amplify or attenuate gradients. Initialization schemes use assumptions about independence and activation distributions to maintain useful scales; residual paths and normalization can also affect dynamics.

**Prerequisites:** Chain rule, Jacobians, variance, and matrix norms.

**Learning materials:** [Study guide](NOTES.md) · [Exercises](EXERCISES.md) · [Worked answers](SOLUTIONS.md)

## Labs

- [Manual backpropagation through two layers](01-manual-backpropagation-through-two-layers.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/07-gradients-and-initialization/01-manual-backpropagation-through-two-layers.ipynb)
- [Activation and gradient scale across depth](02-activation-and-gradient-scale-across-depth.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/07-gradients-and-initialization/02-activation-and-gradient-scale-across-depth.ipynb)
