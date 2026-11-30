# Chapter 5: Worked solutions

## 1. Gaussian likelihood and robust residuals

**Core answer:** Sum of absolute deviations is minimized by a median; squared deviations are minimized by the mean.

**Reasoning:** With fixed positive variance, minimizing Gaussian negative log likelihood is equivalent to minimizing squared error. Absolute loss instead corresponds to a Laplace location model with fixed scale. Huber loss is smooth at its transition and linear in large residuals.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.

## 2. Stable categorical cross-entropy

**Core answer:** The probabilities, cross-entropy and its derivatives with respect to individual logits remain unchanged, apart from finite precision effects.

**Reasoning:** Subtracting the maximum does not change softmax because a common factor cancels. The log-sum-exp form prevents overflow for large finite logits and yields gradient softmax(z)-one_hot(y).

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
