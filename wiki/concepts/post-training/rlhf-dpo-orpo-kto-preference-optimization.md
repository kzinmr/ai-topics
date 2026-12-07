---
title: "Preference Optimization Methods (alias → RLHF reference)"
type: concept
aliases:
  - rlhf-dpo-orpo-kto-preference-optimization
  - preference-optimization-methods
created: 2026-04-25
updated: 2026-12-06
tags:
  - alignment
  - reinforcement-learning
  - redirect
related:
  - concepts/post-training/rlhf
  - concepts/post-training/rlhf-dpo-preference
  - concepts/post-training/grpo
sources: []
---

# Preference Optimization Methods — Alias

> **Redirect.** This slug was a bulk-generated stub carrying the same title as [[concepts/post-training/rlhf-dpo-preference]] ("RLHF, DPO, ORPO, KTO — Preference Optimization") while containing only a TODO block. Three near-duplicate stubs existed under different slugs; this one now points at the two pages that actually hold the material, and adds a short **selection guide** for choosing among them.

## Canonical Pages

| Page | Depth | Use it for |
|---|---|---|
| [[concepts/post-training/rlhf]] | Full reference (~13 KB) | What RLHF is, advanced approaches, the whole preference-optimization spectrum, Goodhart over-optimization, implementations |
| [[concepts/post-training/rlhf-dpo-preference]] | Concise method comparison | The method-by-method table, DPO loss, when to use each |
| [[concepts/post-training/rlhf-reinforcement-learning-from-human-feedback]] | Deep dive | RLHF pipeline internals |

## Selection Guide (the one thing worth restating)

```
SFT → DPO → ORPO → KTO → RLHF → GRPO
Simple                                        Complex
Low data requirements                         High data requirements
```

| Method | Data required | Reward model | Complexity | Pick when |
|---|---|---|---|---|
| **DPO** | Preference pairs (chosen/rejected) | No | Low | You have good preference pairs and want simpler, more stable training than RLHF |
| **ORPO** | Preference pairs | No | Low | You want SFT + preference in **one** stage; better sample efficiency |
| **KTO** | Binary accept/reject only | No | Low | You only have yes/no feedback, not ranked pairs (Kahneman–Tversky prospect theory) |
| **RLHF** | Human preference rankings | **Yes** | High | Maximum alignment quality; you can afford a reward model + PPO |
| **GRPO** | Verifiable tasks + format rules | No | Medium | Reasoning, math, structured output — verifiable rewards |

**Decision shortcuts:**

- Only binary thumbs-up/down telemetry? → **KTO**.
- Small dataset, want one training stage? → **ORPO**.
- Real preference pairs, no reward-model budget? → **DPO**.
- Verifiable reward exists (math, code, schema validity)? → **GRPO** — skip human preferences entirely.
- Need the best possible alignment and cost is not the binding constraint? → **RLHF**, and read [[concepts/post-training/rlhf]] § Over-Optimization first, because the reward model is where Goodhart bites.

## Related

- [[concepts/post-training/rlhf]] — canonical reference
- [[concepts/post-training/rlhf-dpo-preference]] — method comparison
- [[concepts/post-training/grpo]] — group relative policy optimization
- [[concepts/post-training/post-training]] — the stage that encompasses all of these
- [[concepts/post-training/trl]] — the library implementing them
- [[concepts/evaluation/reward-hacking]] — the failure mode of reward-model approaches

## Sources

- Rafailov et al. (2023) *Direct Preference Optimization* — arXiv:2305.18290
- Hong et al. (2024) *ORPO: Monolithic Preference Optimization*
- Ethayarajh et al. (2024) *KTO: Model Alignment as Prospect Theoretic Optimization*
- Ouyang et al. (2022) *Training language models to follow instructions with human feedback* — arXiv:2203.02155
- DeepSeek-R1 — arXiv:2501.12948

(Full source list lives on [[concepts/post-training/rlhf]].)
