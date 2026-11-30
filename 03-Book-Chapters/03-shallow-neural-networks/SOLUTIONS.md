# Chapter 3: Worked solutions

## 1. Constructing a piecewise-linear ReLU spline

**Core answer:** It is zero before 2, rises with unit slope from 2 to 4, and is constant at 2 afterward.

**Reasoning:** Each hinge is zero to the left of its breakpoint and grows linearly to the right. Therefore its coefficient changes the slope by c_j at t_j. This yields an exact representation of continuous one-dimensional piecewise-linear functions with specified knots.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.

## 2. Width and function approximation

**Core answer:** No. The function class is nested in principle, but finite optimization, initialization and learning rates may produce different outcomes.

**Reasoning:** A trainable hidden unit has a learned breakpoint and slope. Increasing width expands the function class, but does not guarantee that training converges to the best member. Use the same observations and optimizer budget to compare widths.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
