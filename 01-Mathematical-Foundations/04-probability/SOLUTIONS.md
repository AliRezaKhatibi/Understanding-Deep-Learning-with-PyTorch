# Probability | Worked solutions

## 31. Events and probability

**Question:** For a fair die, find P(even or greater than 4).

**Answer:** Outcomes 2,4,5,6: 4/6.

**Reasoning:** Adding probabilities of two events counts their intersection twice. Subtract the intersection to obtain the union probability.

## 32. Conditional probability

**Question:** Find P(even given die roll >4).

**Answer:** 1/2.

**Reasoning:** Restrict the sample space to B and renormalize its mass. The definition requires P(B)>0.

## 33. Bayes theorem

**Question:** With prior 0.1, likelihoods 0.9 and 0.05, find the posterior.

**Answer:** 0.09/(0.09+0.045)=2/3.

**Reasoning:** Express the joint probability as P(A given B)P(B) and P(B given A)P(A), then equate and divide by P(B).

## 34. Independence

**Question:** Find the probability of two heads in independent fair tosses.

**Answer:** 1/4.

**Reasoning:** Independent events have joint probability equal to the product of marginals. Independence is stronger than zero correlation in general.

## 35. Random variables and expectation

**Question:** Find the expected value of a fair die.

**Answer:** (1+2+3+4+5+6)/6=3.5.

**Reasoning:** Expectation is a probability-weighted average; linearity follows by distributing the sum or integral.

## 36. Variance

**Question:** Find the variance of Bernoulli(p).

**Answer:** p-p²=p(1-p).

**Reasoning:** Expand E[(X-μ)²] to obtain E[X²]-μ². Variance is nonnegative and scales quadratically under scalar multiplication.

## 37. Bernoulli and binomial

**Question:** Find the mean for n=8,p=0.3.

**Answer:** np=2.4.

**Reasoning:** For n independent Bernoulli trials, each sequence with k successes has probability p^k(1-p)^(n-k). Count sequences with the binomial coefficient.

## 38. Gaussian distribution

**Question:** Find Var(3Z+2) for standard normal Z.

**Answer:** 9.

**Reasoning:** The transformation Z=(X-μ)/σ standardizes a normal variable. The normal density integrates to one, and affine scaling multiplies variance by the squared scale.

## 39. Joint and marginal distributions

**Question:** For joint table [[.1,.2],[.3,.4]], find P(Y=0).

**Answer:** .1+.3=.4.

**Reasoning:** Sum a joint mass function over the unwanted variable to obtain a marginal. Conditional distributions are obtained by dividing by the appropriate marginal.

## 40. Law of large numbers and CLT

**Question:** What happens to standard error when n quadruples?

**Answer:** It halves.

**Reasoning:** For iid variables with finite variance, Var(mean)=σ²/n. The classical CLT gives a standard normal limit for the standardized mean when variance is positive.
