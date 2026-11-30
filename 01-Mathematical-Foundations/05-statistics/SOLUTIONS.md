# Statistics | Worked solutions

## 41. Sample mean and variance

**Question:** Find sample variance of (1,3).

**Answer:** Mean 2; squared deviations sum to 2, divide by 1.

**Reasoning:** The sample mean is unbiased for iid observations with finite mean. The expected sum of squared deviations about that estimated mean is (n-1)σ².

## 42. Covariance and correlation

**Question:** Find correlation between x and -2x+1 for nonconstant x.

**Answer:** -1.

**Reasoning:** Center the variables and normalize covariance by their standard deviations. Correlation equals the cosine between centered sample vectors.

## 43. Sampling distributions

**Question:** Compute SE for σ=4 and n=16.

**Answer:** 1.

**Reasoning:** Independence removes cross-covariances from the variance of a sum. Therefore standard error of the mean is σ/√n.

## 44. Maximum likelihood

**Question:** Find the MLE for 7 successes in 10 trials.

**Answer:** 0.7.

**Reasoning:** For Bernoulli observations, log likelihood is k log p+(n-k)log(1-p). Its interior derivative vanishes at p=k/n; boundary cases use 0 or 1.

## 45. Confidence intervals

**Question:** Find half-width for σ=2,n=100.

**Answer:** 1.96×2/10=0.392.

**Reasoning:** For iid normal data with known σ, the standardized sample mean is standard normal. Invert its central 95% probability to form the interval.

## 46. Hypothesis testing

**Question:** Interpret p=0.05.

**Answer:** Under the null and test assumptions, the probability of a result at least as extreme is 5%.

**Reasoning:** A two-sided standard-normal test uses the probability of values with absolute magnitude at least that observed under the null. It does not give the probability the null is true.

## 47. Bootstrap uncertainty

**Question:** Why is ordinary bootstrap unsuitable for dependent time series?

**Answer:** It destroys temporal dependence; a suitable block bootstrap may preserve it.

**Reasoning:** Resampling with replacement from the empirical distribution approximates sampling variability for appropriate statistics and iid data.

## 48. Bias–variance decomposition

**Question:** What if the estimator is unbiased?

**Answer:** MSE relative to the fixed target equals variance.

**Reasoning:** Add and subtract the mean prediction inside squared error. The cross term has expectation zero, leaving squared bias plus variance for a fixed target.
