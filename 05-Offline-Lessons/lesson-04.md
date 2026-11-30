# Lesson 04: Binary classification

## Learning objectives

- Explain binary classification using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A binary logit z maps to probability sigmoid(z). Bernoulli negative log likelihood has logit derivative sigmoid(z)-y. Use BCEWithLogitsLoss for stable training.

$p=\sigma(z)$

## Application and interpretation

Choose thresholds on validation data, not the test set.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/04-classification.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Find the logit threshold corresponding to probability 0.8.

**Solution:** log(0.8/0.2)=log(4), approximately 1.386.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
