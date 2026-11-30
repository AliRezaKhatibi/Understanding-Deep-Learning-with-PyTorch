# Information Theory | Worked solutions

## 69. Shannon entropy

**Question:** Find fair-coin entropy in bits.

**Answer:** One bit.

**Reasoning:** Entropy is the expected self-information -log p. With natural logs it is measured in nats; base two gives bits. Zero-probability terms use the continuous extension 0 log 0=0.

## 70. Cross entropy

**Question:** What if p=q?

**Answer:** Cross entropy equals entropy.

**Reasoning:** Cross entropy averages -log q under distribution p. It equals entropy of p plus KL(p||q) when the quantities are finite.

## 71. KL divergence

**Question:** Is KL symmetric?

**Answer:** No; reversing arguments generally changes its value.

**Reasoning:** Apply log u≤u-1 to u=q/p and sum with weights p to prove nonnegativity under suitable support assumptions.

## 72. Mutual information

**Question:** What is mutual information for independent variables?

**Answer:** Zero.

**Reasoning:** Mutual information is KL between a joint distribution and the product of its marginals. Expanding logs yields H(X)+H(Y)-H(X,Y) for discrete variables.

## 73. Log-sum-exp

**Question:** Give lower and upper bounds for n finite logits.

**Answer:** max z ≤ LSE(z) ≤ max z + log n.

**Reasoning:** Factor exp(m) out of a sum of exponentials and take the logarithm, with m equal to the largest input. Remaining exponentials are at most one.

## 74. Information and optimal coding

**Question:** Find ideal length for probability 1/8.

**Answer:** 3 bits.

**Reasoning:** For dyadic probabilities, lengths -log₂ p are integers satisfying Kraft equality. Their expected length equals Shannon entropy.
