# Chapter 17: Worked solutions

## 1. Gaussian latent VAE on synthetic clusters

**Core answer:** The approximate posterior becomes close to the prior regardless of input, so the decoder uses little or no latent information. Low KL alone does not prove useful representation.

**Reasoning:** Jensen’s inequality or the posterior KL identity gives the lower bound on log evidence. For a diagonal Gaussian posterior and standard normal prior, KL is one half the sum of μ²+σ²-1-log σ². The reparameterization z=μ+σϵ allows gradients through μ and σ.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
