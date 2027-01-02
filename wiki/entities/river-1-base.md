---
title: "River-1-Base"
created: 2027-01-02
updated: 2027-01-02
type: entity
tags:
  - model
  - open-weight
  - mixture-of-experts
  - training-efficiency
  - llm-training
  - startup
  - deepseek
  - long-context
sources:
  - raw/newsletters/2027-01-01-grok-5-puts-musk-back-in-the-race.md
  - raw/articles/simonwillison.net--2026-dec-31-grok-5-river-1--a1d4f06e.md
---

# River-1-Base

**River-1-Base** is a **2.66T-parameter open-weight MoE model (52.8B active, 1M context)** released on **December 31, 2026** by **River**, a US startup founded by **Igor Babuschkin**, formerly a co-founder of xAI. It shipped the same day as [[events/2027-01-01-grok-5-release|Grok 5]], and the pair bookended 2026 with unusually candid training-compute disclosures from one closed and one open lab (Simon Willison's framing).

## Training economics

| Attribute | Value |
|-----------|-------|
| Parameters | 2.66T total / **52.8B active** (MoE) |
| Context | 1M tokens |
| Team | **4 people**, end-to-end |
| Duration | ~**60 days** |
| Hardware | NVIDIA GB300 GPUs |
| Compute | ~**1.38M GB300 GPU-hours** |
| Cost | ~**$7.5M all-in** at ~$5.45/hr market rate (~$6M at steady-state speed) |
| Weight size | **5.32 TB** on Hugging Face |

The headline claim: roughly **half the compute DeepSeek reportedly used for a comparable-scale model**, from a four-person team. River's own tests reportedly show it ahead on held-out code and scientific-text prediction. Caveat: these are self-reported vendor numbers, not independent evaluations — no third-party leaderboard placement was available at release.

## Licensing

Released under an **open-weight license with name attribution**: any downstream model must clearly carry "River" in its name. This sits between permissive (Apache/MIT) and restrictive open-weight regimes — free to use and fine-tune, but the branding constraint travels with derivative works. See [[concepts/open-weights-licensing-tightening]].

## Positioning

- It is a **base model**, not chat-tuned — developers are expected to fine-tune for tasks.
- Willison was waiting for an **instruct-tuned variant** on OpenRouter as of Dec 31.
- The release extends the small-team-frontier-open-model line (DeepSeek, and the tiny-lab extremes) and is a primary data point for training-efficiency arguments: 4 people + $7.5M vs the hundreds-of-engineers/9-figure narrative for frontier-class pretraining.

## Related

- [[entities/xai]] — Babuschkin's former employer; same-day Grok 5 release
- [[events/2027-01-01-grok-5-release]] — same-day proprietary release
- [[concepts/open-weights-local-llm]] — open-weight ecosystem context
- [[concepts/open-weight-vs-closed-llm-gap]] — the gap this release narrows (on paper)
- [[entities/deepseek]] — the compute-efficiency benchmark it is measured against

## Sources

- Superintel (beehiiv, Kim Isenberg), "Grok 5 puts Musk back in the race" (2027-01-01) — raw: `raw/newsletters/2027-01-01-grok-5-puts-musk-back-in-the-race.md`
- Simon Willison, "Grok 5 and River-1-Base" (2026-12-31) — https://simonwillison.net/2026/Dec/31/grok-5-river-1/ — raw: `raw/articles/simonwillison.net--2026-dec-31-grok-5-river-1--a1d4f06e.md`
