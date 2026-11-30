# Lesson 09: Gradient descent

## Learning objectives

- Explain gradient descent using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

For L(w)=w², the gradient is 2w and the update is w_next=(1-2η)w. The magnitude decreases precisely when 0<η<1; η=0.5 reaches zero immediately.

$w_{t+1}=w_t-\eta\nabla L(w_t)$

## Application and interpretation

Stable step sizes depend on curvature.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/09-gradient-descent.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Explain η=1 and η=1.1.

**Solution:** At 1 the sign alternates without decay. At 1.1 the magnitude grows by a factor of 1.2.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
