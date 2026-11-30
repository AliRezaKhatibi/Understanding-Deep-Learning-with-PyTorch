# Chapter 6: Training models

Training minimizes empirical objectives using finite computation. Full-batch descent uses exact empirical gradients; minibatch descent estimates them, creating a noise-compute trade-off. Momentum and adaptive methods modify update dynamics. The objective, learning rate, schedule and stopping criterion must be recorded for reproducible comparisons.

**Prerequisites:** Gradients, quadratic forms, and loss functions.

**Learning materials:** [Study guide](NOTES.md) · [Exercises](EXERCISES.md) · [Worked answers](SOLUTIONS.md)

## Labs

- [Gradient descent on anisotropic curvature](01-gradient-descent-on-anisotropic-curvature.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/06-training-models/01-gradient-descent-on-anisotropic-curvature.ipynb)
- [Minibatch gradient variance](02-minibatch-gradient-variance.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/06-training-models/02-minibatch-gradient-variance.ipynb)
