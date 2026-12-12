---
title: "Evolution Strategies at Scale for LLM Post-Training"
created: 2026-12-12
updated: 2026-12-12
type: concept
tags: [evolutionary-algorithms, post-training, reinforcement-learning, reward-hacking, optimization, model-training, fine-tuning, arxiv]
sources:
  - raw/articles/2025-09-29_arxiv_2509.24372_evolution-strategies-at-scale.md
  - https://arxiv.org/abs/2509.24372
  - HN discussion: https://news.ycombinator.com/item?id=50855968 (208p/40c, 2026-12-11)
confidence: medium
---

# Evolution Strategies at Scale for LLM Post-Training

**Evolution Strategies (ES)** is a gradient-free, population-based optimization method. In September 2025 a paper (Qiu, Gan, Hayes, … Miikkulainen; rev. v3 2026-07-14, arXiv:2509.24372) claimed the **first successful application of ES to full-parameter fine-tuning of LLMs at the billion-parameter scale, without dimensionality reduction** — challenging the long-held assumption that ES does not scale to modern model sizes. The result resurfaced to HN attention on 2026-12-11 (208 points). It positions ES as a **backpropagation-free post-training paradigm** and a genuine alternative to the RL-dominant fine-tuning stack.

## Why this is a claim worth tracking

Modern LLM post-training is overwhelmingly RL-based ([[concepts/post-training/rlhf]], GRPO, RLVR, PPO). The prevailing engineering belief has been that evolutionary / black-box optimization cannot compete with gradient methods at billion-parameter scale — past "ES for deep learning" results (Salimans et al. 2017, Such et al. 2017) were confined to small control tasks or required heavy tricks. This paper argues that belief was an artifact of under-scaled experiments, not a fundamental barrier.

If the result holds up under independent replication, it matters because ES offers properties that RL fine-tuning struggles with:

| Reported ES advantage | Why it matters vs. RL post-training |
|---|---|
| **Tolerance to long-horizon / delayed rewards** | RL credit assignment degrades when reward arrives far from the action; ES samples whole parameter perturbations, sidestepping per-step credit assignment |
| **Robustness across diverse base LLMs** | Less reliance on a well-tuned reward/policy loop that may behave differently per base model |
| **Reduced susceptibility to [[concepts/evaluation/reward-hacking]]** | No differentiable reward model to overfit via gradient pressure; the agent cannot easily find a high-reward low-quality exploit that gradients happily chase |
| **Improved training stability** | No policy-collapse / KL-blowup failure modes characteristic of on-policy RL |

## Positioning in the post-training landscape

- ES is **backpropagation-free** — it does not need a differentiable loss through the model, so it can optimize *any* scalar fitness signal (including opaque or extremely sparse reward functions). This contrasts with RLVR/[[concepts/post-training/rlvr]] where the reward must still be computed but gradients flow through the policy.
- It is **not** a pretraining method — it targets the fine-tuning / post-training stage only. See [[concepts/post-training/_index]].
- Conceptually adjacent to [[concepts/beneficial-rl]] and reward-shaping work, but the key differentiator is the *absence of gradients*, not a particular reward design.

## Caveats (read before citing)

- **Confidence: medium.** This is an **abstract-only** capture — the experimental section (exact model sizes, benchmarks, baselines, population/sample budgets, compute cost) was not retrieved. The "outperform established RL implementations" claim is the authors' own framing (authors include Optimal/evolutionary-ML practitioners and Risto Miikkulainen, the NEAT author) — i.e. an incentive-aligned evaluation, not an independent benchmark.
- ES's classic weakness is **sample inefficiency**: gradient-free search typically needs orders of magnitude more evaluations than gradient methods. The paper does not (in the abstract) address compute parity, which is the main axis skeptics attack. HN discussion (208p) likely centered on exactly this — full thread not captured here.
- Treat the "new direction for LLM fine-tuning beyond RL" framing as a **prospectus, not a settled result**, until a third party reproduces it.

## Watch for

- Independent replication / a compute-matched comparison vs. tuned GRPO.
- An applied follow-up (which base models, which tasks — code, math, instruction-following).
- If corroborated, fold into [[concepts/post-training/_index]] as an "ES / gradient-free post-training" sub-page entry.

## Related

- [[concepts/post-training/_index]] — the post-training cluster (SFT, RLHF, GRPO, RLVR, async RL)
- [[concepts/post-training/rlhf]] / [[concepts/post-training/grpo]] / [[concepts/post-training/rlvr]] — the RL-dominant methods ES claims to beat
- [[concepts/evaluation/reward-hacking]] — the failure mode ES claims reduced susceptibility to
- [[concepts/beneficial-rl]] — gradient-based reward design as a contrast
