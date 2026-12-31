---
title: "Heuristic Learning and Heuristic AGI (Beating Neural Nets with Code)"
created: 2026-12-31
updated: 2026-12-31
type: concept
confidence: medium
tags: [concept, ai-research-automation, mechanistic-interpretability, reinforcement-learning, agentic-coding, scaling-hypothesis, ai-skepticism, hn-popular, adversarial]
sources:
  - raw/articles/2026-12-24_trinkle23897_beating-neural-nets.md
  - https://trinkle23897.github.io/beating-neural-nets/
  - https://news.ycombinator.com/item?id=51115249
---

# Heuristic Learning and Heuristic AGI (Beating Neural Nets with Code)

**"Beating Neural Nets with Code"** (Dec 24, 2026) by trinkle23897 (n+e, EnvPool/Project Bellwether author) is the month's most-discussed anti-gradient position paper: coding agents ("6.3 Astra", max setting) wrote **pure-Python policies with no neural networks and no gradient descent** that beat trained networks on standard benchmarks. HN item 51115249, 323 pts. The claim chain, with author-reported numbers:

- **ImageNet without a neural net**: from-scratch Fisher-vector + ridge-regression classifiers written entirely by the agent reach **66.0% top-1** (top-5 83.9%) on ImageNet-1K — ahead of AlexNet's 56.5%, within ~4 points of ResNet-18 (69.8%), at 62 MiB weights. The agent even invented a second-stage heuristic: cross-checking a candidate class's score against the 512 classes that co-fire on true positives (for "Persian cat": Angora rabbit, Pomeranian, Pekingese, hamster) to filter false alarms.
- **Atari/MuJoCo vs deep RL**: averaged over 104 Atari + 11 MuJoCo tasks, heuristics beat the author's own prior best 53/2/2; Montezuma's Revenge went 400 → 389,348 (vs Agent57's NN mean, 19 wins/1 tie/37 losses over 57 games).
- **Go without a policy network**: keeping MCTS + self-play but replacing the AlphaGo-Zero neural net with code-written pattern tables, the agent trained only on its own games and iteratively rewrote its own policy.

## The argument

**Heuristic Learning (HL)**: gradient descent updates weights from data; HL updates the *policy's source code* directly from any source of intelligence — here, coding agents. The author's economic framing: neural nets are "an extraordinarily economical way to use human intelligence" under scarcity; with coding agents, the intelligence supply for hand-designing policies grows (claimed exponentially) while cost falls, so HL can displace learned representations the way learned representations displaced hand-engineered features. The endgame claim: build the first AGI with neural nets, then have it use HL to build a **Heuristic AGI** that needs no neural nets at all — "Code was the first form of artificial intelligence. I think it'll be the last, too."

## Assessment and caveats

- Strongest results are **agent-authored classical ML** (Fisher vectors predate deep learning; ISI's Fisher-vector entry nearly won ImageNet 2012 — the author notes this himself), so the real novelty is *who wrote it* and the self-improvement loop, not the algorithms.
- Author pre-commits a falsifiable bet: next-gen Astra should beat ResNet-18 (69.8%) on ImageNet-1K without NNs or gradient descent.
- Read alongside 2026's "AI rediscovers classical algorithms" cluster — this is the strongest programmatic statement that the gradient-descent monopoly is a stepping stone, and its natural home is next to the anti-scaling/interpretability skepticism it explicitly invokes ("do we need neural networks to build AGI?").

## Related

- [[concepts/ai-research-automation]] — agents doing research loops
- [[concepts/scaling-hypothesis]] — the position this argues against
- [[concepts/superintelligence]] — Heuristic AGI as a non-NN AGI route

## Sources

- raw/articles/2026-12-24_trinkle23897_beating-neural-nets.md — article body (partial; math/graphics not extracted)
- [Blog](https://trinkle23897.github.io/beating-neural-nets/)
- [HN 51115249](https://news.ycombinator.com/item?id=51115249) — 323 pts
