<div align="center">

<img src="assets/banner.svg" alt="Understanding Deep Learning with PyTorch" width="100%">

[![Python](https://img.shields.io/badge/Python-3.10%2B-0B3B30)](https://python.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-Labs-C7A34C)](https://pytorch.org)
[![Language](https://img.shields.io/badge/Language-English%20%2B%20Persian-155E4E)](CONTRIBUTING.md)
[![License](https://img.shields.io/badge/Code-MIT-0B3B30)](LICENSE)

[![Course CI](https://github.com/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/actions/workflows/course-ci.yml/badge.svg)](https://github.com/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/actions/workflows/course-ci.yml)

**Mathematics first. Implement from scratch. Investigate with evidence.**

[Start here](00-Getting-Started/README.md) · [Notebooks](06-Jupyter-Notebooks/README.md) · [Exercises](08-Exercises/README.md) · [Resources](15-Resources/README.md)

</div>

## About

An independent companion to Simon J. D. Prince's *Understanding Deep Learning* (MIT Press, 2023), developed for an eight-week PyTorch-first course by Alireza Khatibi. The teaching plan targets 8 live sessions of up to 120 minutes and 20 recorded lessons of 30 minutes. The repository currently contains **132 notebooks (20 core labs + 74 mathematical foundations labs + 28 chapter labs + 10 Chapter Zero labs)**; videos and approved lecture files are not included. The weekly mapping below is a proposed repository learning path, not a verified transcription of the official session schedule.

## Chapter Zero workshop

[Start the 120-minute mathematical review](00-Getting-Started/chapter-zero/README.md): 18 concise review cards, 10 verification notebooks, 10 practice checkpoints and an instructor recording guide. The workshop is supplementary to the full mathematical laboratory.

## Mathematics laboratory (v0.2.1)

[![Mathematics roadmap](01-Mathematical-Foundations/math-map.svg)](01-Mathematical-Foundations/README.md)

[Explore all 74 math labs, notes, exercises and solutions](01-Mathematical-Foundations/README.md). This optional university-level reference complements the 20 core course labs.

## English study guides

[21 expanded JADE NOTES](07-Jade-Notes/README.md) · [Core exercises](08-Exercises/README.md) · [Worked answers](09-Solutions/README.md)

**آکادمی رویش AI — Interactive sessions:** [Session 01 / Chapter 01 (v1.2.0-rc1)](07-Jade-Notes/Interactive-HTML/chapter-01/) · [Session 02 / Chapter 02 (v1.1.0)](07-Jade-Notes/Interactive-HTML/chapter-02/) · [Session 03 / Chapter 03 (v1.1.0)](07-Jade-Notes/Interactive-HTML/chapter-03/) · [Session 04 / Chapter 04 (v1.2.0)](07-Jade-Notes/Interactive-HTML/chapter-04/) · [Session 05 / Chapter 05 (v1.0.0)](07-Jade-Notes/Interactive-HTML/chapter-05/) · [Interactive course index](07-Jade-Notes/Interactive-HTML/README.md)

The core course and Markdown study guides are in English; the dedicated Interactive-HTML chapter collection is in Persian. Study guides include mathematical reasoning, runnable demonstrations, applications and practice with worked answers.

## Chapter-by-chapter companion (v0.3.0 development)

[![Chapter roadmap](03-Book-Chapters/chapter-roadmap.svg)](03-Book-Chapters/README.md)

[Explore the 21 chapters](03-Book-Chapters/README.md), 28 original chapter notebooks, measured figures, study guides, exercises and worked answers. This is the first installment of the upcoming v0.3.0 release; the version remains 0.2.1 until the complete release is validated. The bundled INTEGRATION.md and LOCAL_VALIDATION.json document the original pre-import archive and its local validation.

## Learning path

<img src="assets/roadmap.svg" alt="Eight-week learning roadmap" width="100%">

| Week | Focus | Labs | Live guide |
|---|---|---|---|
| 1 | Foundations and supervised learning | [Tensors and shapes](06-Jupyter-Notebooks/01-tensors.ipynb) · [Derivatives and autograd](06-Jupyter-Notebooks/02-autograd.ipynb) · [Linear regression](06-Jupyter-Notebooks/03-linear-regression.ipynb) | [Guide](04-Online-Sessions/week-1.md) |
| 2 | Classification and activations | [Binary classification](06-Jupyter-Notebooks/04-classification.ipynb) · [Activation functions](06-Jupyter-Notebooks/05-activations.ipynb) | [Guide](04-Online-Sessions/week-2.md) |
| 3 | Shallow and deep networks | [Shallow neural networks](06-Jupyter-Notebooks/06-shallow-networks.ipynb) · [Deep networks](06-Jupyter-Notebooks/07-deep-networks.ipynb) · [Loss functions](06-Jupyter-Notebooks/08-loss-functions.ipynb) | [Guide](04-Online-Sessions/week-3.md) |
| 4 | Optimization and backpropagation | [Gradient descent](06-Jupyter-Notebooks/09-gradient-descent.ipynb) · [Backpropagation](06-Jupyter-Notebooks/10-backpropagation.ipynb) · [SGD, momentum and Adam](06-Jupyter-Notebooks/11-optimizers.ipynb) | [Guide](04-Online-Sessions/week-4.md) |
| 5 | Training and generalization | [Initialization and gradient flow](06-Jupyter-Notebooks/12-initialization.ipynb) · [Generalization and learning curves](06-Jupyter-Notebooks/13-generalization.ipynb) · [Regularization](06-Jupyter-Notebooks/14-regularization.ipynb) | [Guide](04-Online-Sessions/week-5.md) |
| 6 | Convolution and residual networks | [Convolutions](06-Jupyter-Notebooks/15-convolutions.ipynb) · [Residual networks](06-Jupyter-Notebooks/16-residual-networks.ipynb) | [Guide](04-Online-Sessions/week-6.md) |
| 7 | Sequences and attention | [Sequence models](06-Jupyter-Notebooks/17-sequences.ipynb) · [Scaled dot-product attention](06-Jupyter-Notebooks/18-attention.ipynb) | [Guide](04-Online-Sessions/week-7.md) |
| 8 | Representation and evaluation | [Autoencoders](06-Jupyter-Notebooks/19-autoencoders.ipynb) · [Evaluation and reproducibility](06-Jupyter-Notebooks/20-evaluation.ipynb) | [Guide](04-Online-Sessions/week-8.md) |

## Quick start

```bash
git clone https://github.com/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch.git
cd Understanding-Deep-Learning-with-PyTorch
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
jupyter lab
```

Core course labs use synthetic tensors, CPU-compatible examples and fixed seeds. No downloads or GPU are required. All 94 original notebooks passed CI before the English editorial revision. Check Actions for current execution results.

## Repository map

- [Math primer](01-Mathematical-Foundations/README.md)
- [Tensors and autograd](02-PyTorch-Fundamentals/README.md)
- [Book reading guide](03-Book-Chapters/README.md)
- [20 lesson outlines](05-Offline-Lessons/README.md)
- [English JADE NOTES](07-Jade-Notes/README.md)
- [Selected solutions](09-Solutions/README.md)
- [Original vector figures](10-Visualizations/README.md)
- [Reproducible generator](11-Synthetic-Datasets/README.md)
- [Project briefs](12-Practical-Projects/README.md)
- [Experiment protocol](13-Research-Lab/README.md)
- [Rubric](14-Assessments/README.md)
- [Static learning portal](docs/README.md)

## Attribution

This is not an official repository of the author or publisher. Read the original book at https://udlbook.github.io/udlbook/. Original code is MIT-licensed. No third-party slides, book excerpts, or unpublished course files are redistributed. See [content rights](CONTENT_RIGHTS.md).
