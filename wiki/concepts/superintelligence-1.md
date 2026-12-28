---
title: "Superintelligence 1 — 72.9M SOTA Sub-100M Reasoning Model"
created: 2026-12-28
updated: 2026-12-28
type: concept
tags: [small-language-model, reasoning-model, model-release, open-source, open-weight, training-efficiency, nanogpt-speedrun]
sources:
  - raw/articles/2026-12-28_github_cybertofue_superintelligence-1.md
  - https://news.ycombinator.com/item?id=51062125
---

# Superintelligence 1 — 72.9M SOTA Sub-100M Reasoning Model

**Superintelligence 1** (CyberTofue, Apache-2.0, GitHub) claims the sub-100M-parameter reasoning
frontier: a **72.9M-parameter** model trained on **~20B tokens** that the README presents as
beating billion-parameter models "up to 2,400x larger" (GPT-3 175B, LaMDA 137B, LLaMA-1 13B,
Gemma 1 2B, BLOOM 1.7B, Pythia 1B) on math/science reasoning, with 100-300x fewer tokens than
modern small models. HN 51062125 (248 pts / 160 comments, 26 Dec 2026).

## Claimed numbers (README, v1.1.0)

| Benchmark | Superintelligence 1 (72.9M) | Notable models it reportedly beats |
|---|---|---|
| GSM8K | 18.95% (23.58% maj@8) | GPT-3 175B (15.6%), LLaMA-1 13B (17.8%), Gemma 1 2B (17.7%), TinyLlama 1.1B (1.4%) |
| MATH-500 | 4.00% (7.20% maj@8, 19.00% pass@8) | Llama-2 13B (3.9% single-try); 8-try also beats GPT-3 (5.2%) |
| ARC-Challenge | 27.30% acc_norm | BLOOM 1.7B (26.9%), Pythia 1B (26.5%) |

Training stack visible in the repo: GRPO variants (`grpo.py`, `grpo_r2.py`), SFT, custom
tokenizer, benchmarks directory.

## Assessment

- Absolute scores remain **low by any frontier standard** — GSM8K <25% — so the claim is entirely
  about parameter/token efficiency at the extreme-small end; the "beats GPT-3" framing is a
  benchmark-relative claim about obsolete baselines, not a capability claim.
- The provocative naming (deliberately echoing [[concepts/superintelligence]]) reads as satire of
  lab naming conventions as much as a model release — same energy as the 2026 small-model revival
  that also produced [[concepts/ai-benchmarks/nanogpt-speedrun]]-style replication work.
- Single-author repo, self-reported benchmarks; confidence: **low-medium** until third-party
  eval reproduces the numbers.

## Related

- [[concepts/small-language-models]] — the sub-1B efficiency movement
- [[concepts/superintelligence]] — the term being appropriated
- [[concepts/ai-benchmarks/nanogpt-speedrun]] — adjacent small-training replication culture

## Sources

- raw/articles/2026-12-28_github_cybertofue_superintelligence-1.md (README + HN highlights)
- [repo](https://github.com/CyberTofue/Superintelligence-1)
- [HN 51062125](https://news.ycombinator.com/item?id=51062125)
