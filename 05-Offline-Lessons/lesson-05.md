# Lesson 05: Activation functions

## Learning objectives

- Explain activation functions using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Composing affine maps alone yields another affine map. ReLU, sigmoid, tanh and GELU introduce nonlinear representations. Sigmoid derivative p(1-p) is bounded by 1/4 and tends to zero in its tails.

$\mathrm{ReLU}(z)=\max(0,z)$

## Application and interpretation

ReLU is not differentiable at zero; software selects a convention.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/05-activations.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Compare ReLU and LeakyReLU derivatives for negative input.

**Solution:** ReLU has derivative zero; LeakyReLU has its specified positive slope, for example 0.1.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
