---
title: "Riemann-8K"
type: concept
created: 2026-12-28
updated: 2026-12-28
tags: [arxiv, formal-verification, mathematics, ai-in-science, llm-internals, code-generation]
confidence: medium
sources:
  - raw/articles/2026-12-19_arxiv_2612.32252_riemann-8k-lean-mining.md
related:
  - events/2026-11-20-alpoge-riemann-hypothesis-claude
  - concepts/ai-mathematics-theorem-proving
---

# Riemann-8K

**Riemann-8K** (arXiv:2612.21025 → **2612.32252**, cs.LG, submitted Dec 19, 2026 by Lai Wei et al.) is the first concrete downstream artifact of the [[events/2026-11-20-alpoge-riemann-hypothesis-claude|Alpöge–Claude Riemann Hypothesis proof]]: a verified formal-reasoning training dataset **mined from the proof's own 17-million-line Lean library**. HN 120 pts (Dec 27, 2026).

## Method

1. **Harvest**: replay any proof in the RH Lean library up to an arbitrary step → recover (goal, available facts) → convert intermediate theorems and unfinished proofs into training problems.
2. **Solve**: four teacher models propose solutions.
3. **Verify**: every solution checked in Lean against the original statement → **8,058 verified demonstrations from 4,139 theorems**.
4. **Train**: fine-tune three open-weight models, evaluate on four public benchmarks.

## Headline results

- In **all 12** model×benchmark comparisons: **pass@1 after fine-tuning beats pass@4 before** — a single post-training attempt outperforms four pre-training attempts.
- Theorems missed by all four original attempts contribute **>75% of the mean pass@1 gain**.
- Qwen3.8-27B: **miniF2F pass@4 39.34% → 70.49%**; **ProofNet pass@4 8.60% → 22.04%**.

## Significance

- Establishes **research-grade proof corpora as verified-problem generators**: instead of contest problems (the usual RFT/STaR diet), intermediate lemmas from a real, machine-checked research proof provide automatically-verifiable reasoning supervision at scale.
- Inverts the usual critique of the RH event: whatever the epistemic status of the *theorem*, the **17M-line Lean artifact is immediately useful infrastructure** — a data flywheel where every frontier AI–human proof enriches the next generation of open models.
- Pairs with auto-formalization and [[concepts/ai-mathematics-theorem-proving|AI theorem-proving]] trends; the "1 after > 4 before" framing continues the reasoning-RL eval convention.

## Caveats

- Preprint; single submission; benchmarks are miniF2F/ProofNet-class (undergraduate competition level), not research mathematics.
- The paper treats the RH library as given ground truth; the wiki records the underlying proof claim as [[events/2026-11-20-alpoge-riemann-hypothesis-claude|contested / not peer-verified]].
- Confidence: medium on reported numbers (vendor-neutral arXiv preprint, no independent replication yet).

## Related

- [[events/2026-11-20-alpoge-riemann-hypothesis-claude]] — source of the Lean library
- [[concepts/ai-mathematics-theorem-proving]] — the broader program
- [[concepts/formal-verification]] — Lean/mathlib context

## Sources

- [arXiv:2612.32252](https://arxiv.org/abs/2612.32252)
- Raw: `raw/articles/2026-12-19_arxiv_2612.32252_riemann-8k-lean-mining.md`
