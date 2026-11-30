# Week 7: Sequences and attention

Proposed 120-minute guide; align with the approved course timetable.

| Block | Minutes |
|---|---:|
| Retrieval practice | 10 |
| Mathematical intuition | 30 |
| Derivation and examples | 30 |
| Live coding | 30 |
| Exercises and Q&A | 20 |

## Labs and learning checks

### Sequence models

A GRU updates a hidden state in temporal order. For input (8,12,3) and hidden size 16, a single unidirectional batch-first GRU returns (8,12,16) and final state (1,8,16).

[Notebook](../06-Jupyter-Notebooks/17-sequences.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/17-sequences.ipynb)

**Question:** Reverse the time axis and compare outputs.

**Answer:** Outputs usually change because the recurrence depends on order.

### Scaled dot-product attention

Queries and keys yield scaled dot products; row softmax normalizes weights, which multiply values. Q(4,8), K(6,8), V(6,5) produce weights (4,6) and output (4,5).

[Notebook](../06-Jupyter-Notebooks/18-attention.ipynb) · [Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/06-Jupyter-Notebooks/18-attention.ipynb)

**Question:** How is a causal mask constructed?

**Answer:** Mask entries above the diagonal with negative infinity before softmax.

Exit ticket: report an observed result, its limitations, and a follow-up experiment.
