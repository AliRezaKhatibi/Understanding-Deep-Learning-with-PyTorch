# Chapter 21: Worked solutions

## 1. Group-wise evaluation and threshold trade-offs

**Core answer:** No. Metrics capture only particular statistical properties. Consider measurement quality, affected stakeholders, error costs, deployment context, privacy and legal constraints.

**Reasoning:** A global threshold can yield different conditional error rates across groups when score distributions differ. Equal opportunity compares true-positive rates; equalized odds compares both true-positive and false-positive rates. These metrics can conflict with other criteria, including calibration, when prevalence differs.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
