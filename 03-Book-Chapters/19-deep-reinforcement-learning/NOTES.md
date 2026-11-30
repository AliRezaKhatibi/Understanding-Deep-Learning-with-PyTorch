# Chapter 19: Deep reinforcement learning | Independent study guide

## Overview

Reinforcement learning concerns sequential decisions where actions affect rewards and future states. A value function estimates expected discounted return under a policy. Q-learning uses a bootstrapped target; deep Q-networks approximate values with a neural network and may use replay and target networks for stability.

## Prerequisites

Probability, expectation, dynamic programming, and neural networks.

## 1. Bellman targets and Q-learning on a tiny chain

### Mathematical foundations

The optimal action-value function satisfies the Bellman optimality equation under standard finite discounted MDP assumptions. Tabular Q-learning updates a visited state-action pair toward the one-step reward plus discounted best next value. Terminal transitions omit the bootstrap term.

$$ Q(s,a)\leftarrow Q(s,a)+\eta[r+\gamma\max_{a\prime}Q(s\prime,a\prime)-Q(s,a)] $$

### Worked numerical example

If reward is 1, next best value is 2 and γ=0.9, the nonterminal target is 2.8. For a terminal transition the target is simply 1.

### Reproducible PyTorch experiment

```python
import math
import numpy as np
import torch
from torch import nn
import matplotlib.pyplot as plt

torch.manual_seed(42)
np.random.seed(42)
torch.set_num_threads(1)
plt.rcParams.update({"axes.facecolor": "#fff8e7", "axes.grid": True, "axes.prop_cycle": plt.cycler(color=["#155e4e", "#c49c41", "#437b9d", "#a65d65"])})

Q=torch.zeros(5,2); returns=[]; gamma=.9
for ep in range(400):
    s=0; total=0.
    for step in range(30):
        a=int(torch.randint(2,()).item()) if torch.rand(()).item()<.25 else int(Q[s].argmax().item()); ns=max(0,min(4,s+(1 if a else -1))); done=ns==4; reward=1. if done else -.02; target=reward if done else reward+gamma*Q[ns].max().item(); Q[s,a]+=.2*(target-Q[s,a]); s=ns; total+=reward
        if done: break
    returns.append(total)
assert all(Q[s,1]>Q[s,0] for s in range(4))
fig,axs=plt.subplots(1,2,figsize=(8,3.5)); axs[0].imshow(Q,cmap='Greens'); axs[0].set(xlabel='action',ylabel='state',title='Learned Q table'); axs[1].plot(np.convolve(returns,np.ones(20)/20,mode='valid')); axs[1].set(xlabel='episode',ylabel='mean return')
fig.tight_layout()
plt.show()
```

![Measured experiment output](figures/01-bellman-targets-and-q-learning-on-a-tiny-chain.png)

**Interpretation:** Distinguish a terminal transition from a time-limit truncation, and evaluate policies separately from exploratory training.

[Run notebook](01-bellman-targets-and-q-learning-on-a-tiny-chain.ipynb) · [Open in Colab](https://colab.research.google.com/github/AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch/blob/main/03-Book-Chapters/19-deep-reinforcement-learning/01-bellman-targets-and-q-learning-on-a-tiny-chain.ipynb)

### Practice

What is the difference between this example and DQN?

**Worked answer:** The table stores a separate value for every state-action pair. DQN uses a parameterized neural network and introduces function-approximation and target-stability issues.

**Further investigation:** Replace the table with a small value network and compare target-network updates and replay sampling with controlled seeds.

## Further reading

- Simon J. D. Prince, *Understanding Deep Learning*, MIT Press (2023): https://udlbook.github.io/udlbook/
- PyTorch documentation: https://pytorch.org/docs/stable/

This is an independent companion, not a reproduction of the textbook.
