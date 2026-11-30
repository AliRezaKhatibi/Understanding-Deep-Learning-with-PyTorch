# Lesson 07: Deep networks

## Learning objectives

- Explain deep networks using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A deep network composes multiple transformations. A dense layer from m to n has mn+n trainable parameters. Depth can produce hierarchical representations but does not ensure effective optimization.

$f(x)=f_L\circ\cdots\circ f_1(x)$

## Application and interpretation

Compare depth at matched parameter or compute budgets.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/07-deep-networks.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Count parameters for widths 2,16,16,1.

**Solution:** 48+272+17=337 parameters.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
