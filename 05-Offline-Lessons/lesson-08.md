# Lesson 08: Loss functions

## Learning objectives

- Explain loss functions using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

MSE penalizes residuals quadratically, while MAE penalizes them linearly. Categorical cross entropy equals logsumexp(logits) minus the target logit. Huber loss combines quadratic and linear regimes.

$-\log p_y$

## Application and interpretation

CrossEntropyLoss normally expects raw logits and class indices.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/08-loss-functions.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Compare MSE and MAE for residuals 0.1,0.2,0.3,0.4,10.

**Solution:** MSE=20.06 and MAE=2.2; squared loss is more sensitive to the outlier.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
