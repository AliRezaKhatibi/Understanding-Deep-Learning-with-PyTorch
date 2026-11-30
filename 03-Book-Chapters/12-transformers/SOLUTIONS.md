# Chapter 12: Worked solutions

## 1. Scaled attention and causal masking

**Core answer:** During training the full sequence is available, but each predicted token must only depend on preceding tokens; otherwise information from future targets leaks into the prediction.

**Reasoning:** The query-key dot product scores relevance; scaling controls the typical logit variance for independent unit-variance coordinates. Softmax over keys yields weights summing to one. A causal mask prohibits attention to future positions.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
