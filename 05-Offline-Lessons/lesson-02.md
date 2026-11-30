# Lesson 02: Derivatives and autograd

## Learning objectives

- Explain derivatives and autograd using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

For f(x)=x³+2x, differentiating term by term gives f'(x)=3x²+2. At x=2 this is 14. Reverse-mode automatic differentiation propagates local sensitivities along a computation graph.

$f(x)=x^3+2x$

## Application and interpretation

Gradients accumulate when backward is called repeatedly.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/02-autograd.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Compute the second derivative at x=2.

**Solution:** f''(x)=6x, so the answer is 12. Use create_graph=True to differentiate the first gradient.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
