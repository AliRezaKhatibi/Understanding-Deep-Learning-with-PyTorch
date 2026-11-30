# Chapter 18: Worked solutions

## 1. Forward diffusion and noise prediction

**Core answer:** No. It demonstrates the forward process and noise-prediction training, but does not implement or validate reverse sampling.

**Reasoning:** Independent Gaussian perturbations compose to Gaussian noise. Recursively substituting x_t=√α_t x_(t-1)+√(1-α_t)ϵ_t gives the cumulative signal factor √ᾱ_t. A noise-prediction network learns the conditional mean of ϵ under MSE, given the noisy observation and timestep.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
