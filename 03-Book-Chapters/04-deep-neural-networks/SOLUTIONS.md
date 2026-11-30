# Chapter 4: Worked solutions

## 1. Affine collapse and nonlinear composition

**Core answer:** No. Their composition remains affine and cannot express the XOR decision boundary.

**Reasoning:** Two affine maps compose into one affine map by distributivity. Inserting a nonlinear activation breaks this identity in general. A deep architecture without nonlinearities is still affine, although factorized parameters change optimization.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.

## 2. Depth through repeated tent maps

**Core answer:** 32, because each composition doubles the previous number of pieces.

**Reasoning:** On [0,1], g maps the interval onto itself with two linear pieces, each covering the full output range. Composing with g splits each previous monotone piece into two, producing 2^L pieces under these exact weights. This is a constructed expressivity example, not a claim that all learned networks behave this way.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
