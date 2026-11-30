# Chapter 19: Worked solutions

## 1. Bellman targets and Q-learning on a tiny chain

**Core answer:** The table stores a separate value for every state-action pair. DQN uses a parameterized neural network and introduces function-approximation and target-stability issues.

**Reasoning:** The optimal action-value function satisfies the Bellman optimality equation under standard finite discounted MDP assumptions. Tabular Q-learning updates a visited state-action pair toward the one-step reward plus discounted best next value. Terminal transitions omit the bootstrap term.

**Research evaluation:** A strong submission specifies a baseline, isolates the changed variable, includes the relevant numerical results, and explains limitations rather than assuming the expected hypothesis is true.
