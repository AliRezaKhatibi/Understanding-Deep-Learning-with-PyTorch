# Lesson 19: Autoencoders

## Learning objectives

- Explain autoencoders using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

An encoder and decoder minimize reconstruction error through a latent representation. A linear 4→2→4 autoencoder can represent a rank-two linear subspace.

$L=\|x-g(f(x))\|^2$

## Application and interpretation

Low reconstruction error does not establish semantic usefulness.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/19-autoencoders.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Reduce the bottleneck to one for truly rank-two data.

**Solution:** A rank-one linear representation cannot exactly reconstruct both independent directions.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
