# Chapter 10: Worked solutions

## 1. Spatial convolution and receptive fields

**Core answer:** Starting at one pixel, each layer adds two to the receptive field: 1+3×2=7 in each spatial dimension.

**Reasoning:** A spatial output element combines a kernel-sized neighborhood. Sharing one kernel across locations reduces parameters relative to fully connected maps. Padding adds boundary values, stride selects sampling locations, and dilation spaces kernel taps.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
