# Lesson 01: Tensors and shapes

## Learning objectives

- Explain tensors and shapes using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

An affine layer contracts the input feature dimension and broadcasts its bias across examples. With X of shape (4,3) and W of shape (3,2), XW+b has shape (4,2). Each element is a dot product plus a bias.

$Y=XW+b$

## Application and interpretation

PyTorch Linear stores weights as (out_features,in_features); this experiment uses the transpose convention.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/01-tensors.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Count the parameters of a 3-to-2 affine layer.

**Solution:** There are 3×2 weights and 2 biases, totaling 8.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
