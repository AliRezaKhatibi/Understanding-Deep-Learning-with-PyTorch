# Tensor shapes

A batch of N examples with D features has shape (N,D); axis semantics matter as much as size.

## Worked example

A (32,10) batch times a (10,4) weight matrix yields (32,4).

## Check your understanding

What is the shape of the bias broadcast over the output?

<details><summary>Answer</summary>

(4,) is sufficient.

</details>

## Study guidance

Work through the example by hand before checking the answer. Identify the inputs, the operation and the resulting quantity. These original review cards supplement, rather than replace, the [textbook](https://udlbook.github.io/udlbook/) and the repository's mathematical laboratory.
