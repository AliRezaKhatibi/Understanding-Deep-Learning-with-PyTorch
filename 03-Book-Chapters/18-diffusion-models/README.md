# Chapter 18: Diffusion models

Diffusion models progressively corrupt data and learn a reverse generative process. In a discrete Gaussian forward process, the cumulative product of per-step signal-retention factors yields a closed-form noisy sample at any timestep. Noise prediction can be trained with a squared-error objective; reverse sampling requires a correctly specified update rule.

**Prerequisites:** Gaussian distributions, conditional expectation, and neural networks.

**Learning materials:** [Study guide](NOTES.md) · [Exercises](EXERCISES.md) · [Worked answers](SOLUTIONS.md)

## Labs

- [Forward diffusion and noise prediction](01-forward-diffusion-and-noise-prediction.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/18-diffusion-models/01-forward-diffusion-and-noise-prediction.ipynb)
