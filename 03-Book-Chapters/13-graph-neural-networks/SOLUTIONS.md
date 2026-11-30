# Chapter 13: Worked solutions

## 1. Normalized graph aggregation

**Core answer:** Its self-loop gives degree one, preventing division by zero and allowing its own features to pass through the aggregation.

**Reasoning:** Adding self-loops allows each node to retain its own information. Symmetric degree normalization scales an edge by the inverse square root of both endpoint degrees. Relabeling nodes permutes the output rather than changing the underlying computation.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
