# Lesson 13: Generalization and learning curves

## Learning objectives

- Explain generalization and learning curves using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Training curves describe fitted data; validation curves describe held-out observations. A large gap may indicate overfitting, noise mismatch or distribution shift.

$L_{val}-L_{train}$

## Application and interpretation

The toy training targets are noisy while validation targets are noiseless.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/13-generalization.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Why must the final test set remain untouched?

**Solution:** Using it for model selection adapts the model to test observations and biases the performance estimate.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
