# Chapter 7: Worked solutions

## 1. Manual backpropagation through two layers

**Core answer:** Because a=W₁x+b₁, the derivative of a with respect to b₁ is identity; the bias gradient equals δ₁.

**Reasoning:** For column-vector inputs, set a=W₁x+b₁, h=φ(a), z=W₂h+b₂. The gradient at the first preactivation equals W₂ᵀ times the output gradient, multiplied elementwise by the activation derivative. The outer product of that preactivation gradient and x gives the weight gradient.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.

## 2. Activation and gradient scale across depth

**Core answer:** ReLU outputs are nonnegative with nonzero mean. With centered independent next-layer weights, the input second moment enters the preactivation variance.

**Reasoning:** For independent centered weights and activations, the preactivation second moment scales with fan-in times weight variance. Under approximate symmetry, ReLU retains half of that moment. He initialization compensates at the level of expected second moments, not necessarily every layer or sample.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
