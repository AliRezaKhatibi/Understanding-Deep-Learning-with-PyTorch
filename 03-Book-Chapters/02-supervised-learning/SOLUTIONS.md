# Chapter 2: Worked solutions

## 1. Least squares from normal equations

**Core answer:** The columns become dependent and coefficients are not unique. The fitted projection can still be unique; use a minimum-norm solution or regularization.

**Reasoning:** The objective L(w)=||Xw-y||²/n is convex. Taking its gradient yields 2Xᵀ(Xw-y)/n. Setting the gradient to zero gives the normal equations; a unique solution requires full column rank. In practice least-squares solvers using QR or SVD avoid explicitly squaring the condition number.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.

## 2. Multiclass likelihood and validation

**Core answer:** PyTorch computes log-softmax internally. Passing probabilities applies softmax again and changes the objective and gradients.

**Reasoning:** A categorical distribution assigns probability mass to mutually exclusive classes. Softmax is invariant to a common shift of logits. Minimizing negative log likelihood rewards probability assigned to the observed class. Its gradient with respect to each logit is p_k minus the corresponding one-hot target.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
