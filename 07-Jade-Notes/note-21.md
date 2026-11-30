# JADE NOTES 21 | Scientific experimentation

## Learning objectives

Distinguish measured results from illustrative values, establish independent splits, and quantify run-to-run variation.

## Experimental protocol

Define a hypothesis, baseline, metrics, data split, stopping criterion and seeds before training. Record hyperparameters, software versions, hardware and raw outputs. Select models on validation data and reserve the test set for final evaluation. Report all planned trials and explain exclusions.

## Mathematical foundations

For independent repeated measurements, the sample mean and variance are

$$\bar x=\frac{1}{n}\sum_i x_i,\qquad s^2=\frac{1}{n-1}\sum_i(x_i-\bar x)^2.$$

## Worked example

For illustrative accuracies 0.80, 0.82 and 0.84, the mean is 0.82. Squared deviations sum to 0.0008; dividing by 2 and taking the square root gives a sample standard deviation of 0.02. These are not measured repository results.

## Computational example

~~~python
import torch
scores = torch.tensor([0.80, 0.82, 0.84], dtype=torch.float64)
print(scores.mean(), scores.std(unbiased=True))
~~~

## Exercise and solution

Why is choosing the best seed misleading? It selectively reports an unusually favorable result and hides variability. Report all trials and avoid selecting models on final test scores.

## References

- [PyTorch reproducibility](https://pytorch.org/docs/stable/notes/randomness.html)
- [Research protocol](../13-Research-Lab/README.md)
