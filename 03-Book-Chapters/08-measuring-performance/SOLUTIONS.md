# Chapter 8: Worked solutions

## 1. Thresholds, precision, recall and ROC

**Core answer:** Precision-recall depends directly on prevalence through precision. ROC rates are conditional on class and remain unchanged under this assumption.

**Reasoning:** A probability threshold determines a binary decision. Lowering it increases the predicted-positive set, so recall and false-positive rate cannot decrease, although precision need not move monotonically. A ROC curve compares these two rates over thresholds.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
