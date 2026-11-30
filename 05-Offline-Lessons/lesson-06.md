# Lesson 06: Shallow neural networks

## Learning objectives

- Explain shallow neural networks using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A hidden nonlinear layer combines learned features. XOR labels opposite corners alike; no single affine decision boundary separates the two classes. Nonlinear hidden units can form multiple regions.

$h=\mathrm{ReLU}(Wx+b)$

## Application and interpretation

Four training samples illustrate capacity, not generalization.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/06-shallow-networks.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Remove the hidden layer in the XOR experiment.

**Solution:** The affine classifier cannot correctly classify all four corners simultaneously.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
