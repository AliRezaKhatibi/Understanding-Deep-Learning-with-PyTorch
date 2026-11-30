# Lesson 12: Initialization and gradient flow

## Learning objectives

- Explain initialization and gradient flow using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Under independent zero-mean assumptions, fan-in scaling controls the second moment of preactivations. ReLU retains approximately half the second moment of symmetric inputs; variance near 2/fan_in compensates for this.

$\mathrm{Var}(w)\approx2/n_{in}$

## Application and interpretation

The assumptions are approximations, not guarantees.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/12-initialization.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Compare Kaiming initialization with excessively small weights.

**Solution:** Kaiming scaling can improve signal propagation; individual norms still vary.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
