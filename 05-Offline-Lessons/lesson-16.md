# Lesson 16: Residual networks

## Learning objectives

- Explain residual networks using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A residual block computes y=x+F(x). Differentiation gives J=I+J_F, exposing an identity gradient contribution even if the residual Jacobian is small.

$y=x+F(x)$

## Application and interpretation

Identity contributions can still cancel residual gradients.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/16-residual-networks.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** What if channel dimensions differ?

**Solution:** Use a suitable projection or other alignment before addition.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
