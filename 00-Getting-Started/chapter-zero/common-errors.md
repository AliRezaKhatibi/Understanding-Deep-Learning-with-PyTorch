# Common mistakes

| Symptom | Cause | Correction |
|---|---|---|
| Wrong matrix output shape | Confusing elementwise and matrix products | Check contracted axes before using @. |
| Wrong derivative of a composition | Missing inner derivative | Write the outer and inner functions separately. |
| Probability greater than one | Treating a density as point probability | Integrate the density over an interval. |
| Unexpected gradient value | Accumulated gradients | Reset .grad between independent calculations. |
| Diverging quadratic optimization | Learning rate exceeds stability range | Derive the update multiplier and reduce the rate. |
| Inflated evaluation score | Reusing held-out examples for tuning | Keep the final test set untouched. |

Reproduce the smallest failing example and check each assumption before changing multiple settings.
