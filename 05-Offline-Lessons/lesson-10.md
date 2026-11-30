# Lesson 10: Backpropagation

## Learning objectives

- Explain backpropagation using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

Backpropagation reuses intermediate derivatives. For y=wx and L=(y-t)², the chain rule gives dL/dw=2(y-t)x. With w=2,x=3,t=1 the gradient is 30.

$\frac{dL}{dw}=\frac{dL}{dy}\frac{dy}{dw}$

## Application and interpretation

Detaching an intermediate can break gradient propagation.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/10-backpropagation.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Add a bias initialized to zero and find its derivative.

**Solution:** The bias derivative is 2(y-t)=10; the weight derivative remains 30.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
