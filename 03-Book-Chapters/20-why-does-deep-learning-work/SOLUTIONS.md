# Chapter 20: Worked solutions

## 1. Implicit bias of gradient descent in an underdetermined linear system

**Core answer:** Gradient updates have no null-space component, so the initial null-space component is preserved, and the final solution need not be minimum norm.

**Reasoning:** With zero initialization, every gradient lies in the row space of X. Hence every iterate stays in that space. If gradient descent converges to an interpolating solution, it is the minimum Euclidean-norm interpolator because null-space components only add norm. This is a linear illustration of implicit bias, not a theorem for arbitrary networks.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
