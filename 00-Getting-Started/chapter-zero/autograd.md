# Automatic differentiation

Reverse-mode differentiation accumulates derivatives from the scalar loss through the computation graph.

## Worked example

For y=x²+3x at x=2, the derivative is 7.

## Check your understanding

Why clear accumulated gradients before each independent update?

<details><summary>Answer</summary>

PyTorch accumulates gradients in .grad by default.

</details>

## Study guidance

Work through the example by hand before checking the answer. Identify the inputs, the operation and the resulting quantity. These original review cards supplement, rather than replace, the [textbook](https://udlbook.github.io/udlbook/) and the repository's mathematical laboratory.
