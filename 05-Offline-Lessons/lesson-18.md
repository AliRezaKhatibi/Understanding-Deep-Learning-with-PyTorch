# Lesson 18: Scaled dot-product attention

## Learning objectives

- Explain scaled dot-product attention using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Queries and keys yield scaled dot products; row softmax normalizes weights, which multiply values. Q(4,8), K(6,8), V(6,5) produce weights (4,6) and output (4,5).

$\mathrm{softmax}(QK^T/\sqrt{d})V$

## Application and interpretation

A fully masked row can produce undefined softmax values.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/18-attention.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** How is a causal mask constructed?

**Solution:** Mask entries above the diagonal with negative infinity before softmax.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
