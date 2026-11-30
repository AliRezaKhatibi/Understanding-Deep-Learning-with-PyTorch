# Lesson 03: Linear regression

## Learning objectives

- Explain linear regression using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

For prediction wx+b, MSE is the average squared residual. Its weight derivative is 2 mean((wx+b-y)x), and its bias derivative is 2 mean(wx+b-y). The experiment uses slope 3 and intercept 1 plus noise.

$L=\frac{1}{n}\sum_i(\hat y_i-y_i)^2$

## Application and interpretation

Training loss is not an estimate of test performance.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/03-linear-regression.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** What happens when noise increases?

**Solution:** The irreducible expected squared error increases if independent zero-mean noise variance increases.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
