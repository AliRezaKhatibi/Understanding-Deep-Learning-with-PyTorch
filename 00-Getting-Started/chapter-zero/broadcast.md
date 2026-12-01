# Broadcasting

Trailing axes must match or one of them must equal one.

## Worked example

A (3,4) matrix plus a (4,) vector adds the vector to each row.

## Check your understanding

Can shapes (3,4) and (3,) be added directly?

<details><summary>Answer</summary>

No; reshape the latter to (3,1) for row offsets.

</details>

## Study guidance

Work through the example by hand before checking the answer. Identify the inputs, the operation and the resulting quantity. These original review cards supplement, rather than replace, the [textbook](https://udlbook.github.io/udlbook/) and the repository's mathematical laboratory.
