# Chapter 15: Worked solutions

## 1. Toy one-dimensional adversarial game

**Core answer:** It blocks gradients into the generator while optimizing the discriminator, avoiding unnecessary generator gradient computation and accidental updates.

**Reasoning:** For fixed generator and ideal discriminator, maximizing the pointwise objective yields D*(x)=p_data(x)/(p_data(x)+p_g(x)) where the denominator is positive. In practice the discriminator uses logits and the non-saturating generator loss asks fake samples to receive positive labels.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
