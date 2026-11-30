# Lesson 14: Regularization

## Learning objectives

- Explain regularization using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

L2 adds a squared-weight penalty. Inverted dropout uses a Bernoulli mask with keep probability q and output xm/q. Because E[m]=q, expected output equals x.

$L+\lambda\|w\|_2^2$

## Application and interpretation

Disable dropout for ordinary deterministic inference.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/14-regularization.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Explain dropout at q=0.5 in train and eval modes.

**Solution:** Training survivors are doubled and roughly half are zero; eval is identity.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
