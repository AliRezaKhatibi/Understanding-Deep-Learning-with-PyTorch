# Core course worked solutions

## 01. Tensors and shapes

**Question:** Count the parameters of a 3-to-2 affine layer.

**Answer:** There are 3×2 weights and 2 biases, totaling 8.

**Reasoning:** An affine layer contracts the input feature dimension and broadcasts its bias across examples. With X of shape (4,3) and W of shape (3,2), XW+b has shape (4,2). Each element is a dot product plus a bias.

## 02. Derivatives and autograd

**Question:** Compute the second derivative at x=2.

**Answer:** f''(x)=6x, so the answer is 12. Use create_graph=True to differentiate the first gradient.

**Reasoning:** For f(x)=x³+2x, differentiating term by term gives f'(x)=3x²+2. At x=2 this is 14. Reverse-mode automatic differentiation propagates local sensitivities along a computation graph.

## 03. Linear regression

**Question:** What happens when noise increases?

**Answer:** The irreducible expected squared error increases if independent zero-mean noise variance increases.

**Reasoning:** For prediction wx+b, MSE is the average squared residual. Its weight derivative is 2 mean((wx+b-y)x), and its bias derivative is 2 mean(wx+b-y). The experiment uses slope 3 and intercept 1 plus noise.

## 04. Binary classification

**Question:** Find the logit threshold corresponding to probability 0.8.

**Answer:** log(0.8/0.2)=log(4), approximately 1.386.

**Reasoning:** A binary logit z maps to probability sigmoid(z). Bernoulli negative log likelihood has logit derivative sigmoid(z)-y. Use BCEWithLogitsLoss for stable training.

## 05. Activation functions

**Question:** Compare ReLU and LeakyReLU derivatives for negative input.

**Answer:** ReLU has derivative zero; LeakyReLU has its specified positive slope, for example 0.1.

**Reasoning:** Composing affine maps alone yields another affine map. ReLU, sigmoid, tanh and GELU introduce nonlinear representations. Sigmoid derivative p(1-p) is bounded by 1/4 and tends to zero in its tails.

## 06. Shallow neural networks

**Question:** Remove the hidden layer in the XOR experiment.

**Answer:** The affine classifier cannot correctly classify all four corners simultaneously.

**Reasoning:** A hidden nonlinear layer combines learned features. XOR labels opposite corners alike; no single affine decision boundary separates the two classes. Nonlinear hidden units can form multiple regions.

## 07. Deep networks

**Question:** Count parameters for widths 2,16,16,1.

**Answer:** 48+272+17=337 parameters.

**Reasoning:** A deep network composes multiple transformations. A dense layer from m to n has mn+n trainable parameters. Depth can produce hierarchical representations but does not ensure effective optimization.

## 08. Loss functions

**Question:** Compare MSE and MAE for residuals 0.1,0.2,0.3,0.4,10.

**Answer:** MSE=20.06 and MAE=2.2; squared loss is more sensitive to the outlier.

**Reasoning:** MSE penalizes residuals quadratically, while MAE penalizes them linearly. Categorical cross entropy equals logsumexp(logits) minus the target logit. Huber loss combines quadratic and linear regimes.

## 09. Gradient descent

**Question:** Explain η=1 and η=1.1.

**Answer:** At 1 the sign alternates without decay. At 1.1 the magnitude grows by a factor of 1.2.

**Reasoning:** For L(w)=w², the gradient is 2w and the update is w_next=(1-2η)w. The magnitude decreases precisely when 0<η<1; η=0.5 reaches zero immediately.

## 10. Backpropagation

**Question:** Add a bias initialized to zero and find its derivative.

**Answer:** The bias derivative is 2(y-t)=10; the weight derivative remains 30.

**Reasoning:** Backpropagation reuses intermediate derivatives. For y=wx and L=(y-t)², the chain rule gives dL/dw=2(y-t)x. With w=2,x=3,t=1 the gradient is 30.

## 11. SGD, momentum and Adam

**Question:** Does a single optimizer comparison establish universal superiority?

**Answer:** No. Compare tuned methods across objectives, seeds and equal budgets.

**Reasoning:** SGD follows a gradient estimate; momentum accumulates direction; Adam rescales bias-corrected first moments with second moments. The Hessian of a²+20b² is diag(2,40), with condition number 20.

## 12. Initialization and gradient flow

**Question:** Compare Kaiming initialization with excessively small weights.

**Answer:** Kaiming scaling can improve signal propagation; individual norms still vary.

**Reasoning:** Under independent zero-mean assumptions, fan-in scaling controls the second moment of preactivations. ReLU retains approximately half the second moment of symmetric inputs; variance near 2/fan_in compensates for this.

## 13. Generalization and learning curves

**Question:** Why must the final test set remain untouched?

**Answer:** Using it for model selection adapts the model to test observations and biases the performance estimate.

**Reasoning:** Training curves describe fitted data; validation curves describe held-out observations. A large gap may indicate overfitting, noise mismatch or distribution shift.

## 14. Regularization

**Question:** Explain dropout at q=0.5 in train and eval modes.

**Answer:** Training survivors are doubled and roughly half are zero; eval is identity.

**Reasoning:** L2 adds a squared-weight penalty. Inverted dropout uses a Bernoulli mask with keep probability q and output xm/q. Because E[m]=q, expected output equals x.

## 15. Convolutions

**Question:** Transpose the edge filter and predict the interior response.

**Answer:** The transposed filter detects horizontal transitions, so the vertical step has near-zero interior response.

**Reasoning:** Spatial filters share weights across positions. PyTorch Conv2d implements cross-correlation; a vertical step activates a horizontal-difference kernel near the edge.

## 16. Residual networks

**Question:** What if channel dimensions differ?

**Answer:** Use a suitable projection or other alignment before addition.

**Reasoning:** A residual block computes y=x+F(x). Differentiation gives J=I+J_F, exposing an identity gradient contribution even if the residual Jacobian is small.

## 17. Sequence models

**Question:** Reverse the time axis and compare outputs.

**Answer:** Outputs usually change because the recurrence depends on order.

**Reasoning:** A GRU updates a hidden state in temporal order. For input (8,12,3) and hidden size 16, a single unidirectional batch-first GRU returns (8,12,16) and final state (1,8,16).

## 18. Scaled dot-product attention

**Question:** How is a causal mask constructed?

**Answer:** Mask entries above the diagonal with negative infinity before softmax.

**Reasoning:** Queries and keys yield scaled dot products; row softmax normalizes weights, which multiply values. Q(4,8), K(6,8), V(6,5) produce weights (4,6) and output (4,5).

## 19. Autoencoders

**Question:** Reduce the bottleneck to one for truly rank-two data.

**Answer:** A rank-one linear representation cannot exactly reconstruct both independent directions.

**Reasoning:** An encoder and decoder minimize reconstruction error through a latent representation. A linear 4→2→4 autoencoder can represent a rank-two linear subspace.

## 20. Evaluation and reproducibility

**Question:** Compute F1, specificity and accuracy.

**Answer:** F1=0.75, specificity=2/3, accuracy=5/7.

**Reasoning:** A confusion matrix counts true and predicted classes. With TP=3, FP=1, FN=1, TN=2, precision and recall are both 0.75.
