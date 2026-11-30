# Lesson 15: Convolutions

## Learning objectives

- Explain convolutions using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Spatial filters share weights across positions. PyTorch Conv2d implements cross-correlation; a vertical step activates a horizontal-difference kernel near the edge.

$y_{ij}=\sum_{uv}K_{uv}x_{i+u,j+v}$

## Application and interpretation

Zero padding can cause boundary responses.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/15-convolutions.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Transpose the edge filter and predict the interior response.

**Solution:** The transposed filter detects horizontal transitions, so the vertical step has near-zero interior response.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
