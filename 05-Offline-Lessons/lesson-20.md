# Lesson 20: Evaluation and reproducibility

## Learning objectives

- Explain evaluation and reproducibility using the mathematical relation below.
- Predict the numerical outcome before execution and compare it with the actual output.
- Connect the concept to a deep learning task and state the assumptions.

## Theory and derivation

A confusion matrix counts true and predicted classes. With TP=3, FP=1, FN=1, TN=2, precision and recall are both 0.75.

$\mathrm{Recall}=TP/(TP+FN)$

## Application and interpretation

Handle zero denominators explicitly and report independent test results.

## 30-minute lesson plan

| Time | Activity |
|---|---|
| 0–5 min | Motivation and prerequisite recall |
| 5–15 min | Theory and worked example |
| 15–25 min | [Notebook demonstration](../06-Jupyter-Notebooks/20-evaluation.ipynb) |
| 25–30 min | Exercise and feedback |

## Exercises and worked solution

**Core:** Compute F1, specificity and accuracy.

**Solution:** F1=0.75, specificity=2/3, accuracy=5/7.

**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.

**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.
