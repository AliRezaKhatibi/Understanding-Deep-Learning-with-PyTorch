# Chapter-by-chapter companion

![Chapter roadmap](chapter-roadmap.svg)

Independent English-language study material aligned to the 21 main chapters of Simon J. D. Prince’s *Understanding Deep Learning*. Each chapter has a study guide, executable CPU experiments, original measured figures, exercises and worked answers. This is a first chapter-track installment; several advanced chapters are introductory demonstrations rather than full architecture implementations.

## Learning objectives

The objectives below are an independent teaching interpretation based on the chapter openings, main sections, and summaries in the [9 February 2026 edition of the reference PDF](https://github.com/udlbook/udlbook/releases/download/v5.0.3/UnderstandingDeepLearning_02_09_26_C.pdf). Page numbers refer to the numbering printed in the book. The notebook column describes the companion in this repository.

| Chapter | Subject | Book start page | After reading, the learner can | Notebooks |
|---:|---|---:|---|---:|
| 1 | [Introduction](01-introduction/README.md) | 1 | Given a new application, identify the learning setting, describe the input and expected output or reward, and discuss the consequences of an error. | 2 |
| 2 | [Supervised learning](02-supervised-learning/README.md) | 17 | Use a small linear regression example to distinguish prediction, parameter fitting, the training loss, and evaluation on unseen examples. | 2 |
| 3 | [Shallow neural networks](03-shallow-neural-networks/README.md) | 25 | Build a piecewise-linear function from one hidden layer of ReLU units and explain what the universal approximation result says about its expressive capacity. | 2 |
| 4 | [Deep neural networks](04-deep-neural-networks/README.md) | 41 | Trace a multilayer network as a composition of functions in matrix notation and explain why depth can represent some functions with fewer units. | 2 |
| 5 | [Loss functions](05-loss-functions/README.md) | 56 | Choose a distribution for the target and derive a loss via negative log-likelihood. Connect the resulting objective to squared error or cross-entropy. | 2 |
| 6 | [Training models](06-training-models/README.md) | 77 | Apply and compare gradient descent, stochastic gradient descent, momentum, and Adam. Explain the role of learning rate and batch size. | 2 |
| 7 | [Gradients and initialization](07-gradients-and-initialization/README.md) | 96 | Compute gradients with the chain rule and backpropagation. Explain how initialization affects activation and gradient magnitudes. | 2 |
| 8 | [Measuring performance](08-measuring-performance/README.md) | 118 | Measure generalization on separate data, interpret error through noise, bias, and variance, and explain how model capacity, sample size, and hyperparameter selection affect evaluation. | 1 |
| 9 | [Regularization](09-regularization/README.md) | 138 | Distinguish explicit and implicit regularization and explain how methods such as augmentation, dropout, and early stopping can improve generalization. | 1 |
| 10 | [Convolutional networks](10-convolutional-networks/README.md) | 161 | Trace a convolution and explain local connectivity, weight sharing, translation equivariance, and how spatial sampling affects feature maps. | 1 |
| 11 | [Residual networks](11-residual-networks/README.md) | 186 | Read a residual block as an additive update and explain how skip connections and batch normalization help train deep architectures. | 1 |
| 12 | [Transformers](12-transformers/README.md) | 207 | Compute self-attention and distinguish encoder, decoder, and encoder–decoder architectures through language modeling, representation, and translation examples. | 1 |
| 13 | [Graph neural networks](13-graph-neural-networks/README.md) | 240 | Represent a problem as a graph, update node representations from their neighborhoods, and identify graph-, node-, and edge-level prediction tasks. | 1 |
| 14 | [Unsupervised learning](14-unsupervised-learning/README.md) | 269 | Distinguish learning structure from unlabeled data, generating samples, and assigning probabilities or densities. Evaluate a generative model for quality, diversity, and coverage. | 1 |
| 15 | [Generative adversarial networks](15-generative-adversarial-networks/README.md) | 276 | Explain how a discriminator provides the training signal for a GAN generator and identify failure modes such as unstable training and loss of sample diversity. | 1 |
| 16 | [Normalizing flows](16-normalizing-flows/README.md) | 304 | Use invertible transformations and change of variables to explain exact density evaluation and sampling from a base distribution. | 1 |
| 17 | [Variational autoencoders](17-variational-autoencoders/README.md) | 327 | Describe latent-variable generation and approximate posterior inference, and explain the roles of the ELBO and reparameterization in VAE training. | 1 |
| 18 | [Diffusion models](18-diffusion-models/README.md) | 349 | Trace the forward noising and learned reverse denoising processes, and explain why predicting noise can be used to train a diffusion model. | 1 |
| 19 | [Deep reinforcement learning](19-deep-reinforcement-learning/README.md) | 374 | Formulate a sequential decision problem with states, actions, rewards, returns, and policies. Distinguish value-based, policy-gradient, and actor–critic approaches. | 1 |
| 20 | [Why does deep learning work?](20-why-does-deep-learning-work/README.md) | 402 | Analyze why fitting and generalization in overparameterized networks are surprising, and distinguish empirical observations about depth, width, and loss landscapes from open questions. | 1 |
| 21 | [Deep learning and ethics](21-deep-learning-and-ethics/README.md) | 421 | Analyze an AI system in terms of objective alignment, bias, explainability, potential misuse, and the collective responsibilities of researchers and institutions. | 1 |
| | Total | | | 28 |

## Chapter 1 and the transition to Chapter 2

The [interactive Chapter 1 handout](../07-Jade-Notes/Interactive-HTML/chapter-01/chapter-01.html) is suitable for the introductory session. Its core reading establishes the learning settings, task and target types, training versus evaluation, and responsible use. The [regression lab](../07-Jade-Notes/Interactive-HTML/chapter-01/chapter-01.html#lab-reg) provides a direct bridge to the next chapter.

The handout already has a teaching plan, worked exercises, and a quiz. A useful revision would mark the core reading and one lab directly in the handout, so beginners can identify the first-pass route before opening the extended gallery and PyTorch workshop. A short exit task can also consolidate the existing exercises. Give learners an unfamiliar problem and ask them to identify the inputs, target or reward, learning setting, and a defensible evaluation method. Full treatments of loss design, optimizers, and backpropagation belong to Chapters 5, 6, and 7 respectively.

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/
