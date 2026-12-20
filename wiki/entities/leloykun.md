---
title: "Franz Louis Cesista (leloykun)"
type: entity
created: 2026-11-22
updated: 2026-12-20
tags:
  - person
  - nanogpt-speedrun
  - open-source
  - optimization
  - ml-research
aliases:
  - '@leloykun'
  - Franz Louis Cesista
  - Franz Cesista
sources:
  - https://github.com/leloykun
  - https://github.com/KellerJordan/modded-nanogpt
  - https://leloykun.github.io/
  - https://leloykun.github.io/papers/
  - https://leloykun.github.io/ponder/
  - https://leloykun.github.io/personal-projects/
  - https://x.com/leloykun
  - https://jeremybernste.in/writing/deriving-muon
---

# Franz Louis Cesista (`@leloykun`)

| | |
|---|---|
| **GitHub** | [leloykun](https://github.com/leloykun) |
| **X/Twitter** | [@leloykun](https://x.com/leloykun) (~7.6K followers) |
| **Bio** | Member of Technical Staff @ Mirendil • Math @ AdMU • prev ML Research Engineer @ Expedock • 2x IOI & 2x ICPC World Finalist |
| **Blog** | [leloykun.github.io](https://leloykun.github.io) |
| **Known for** | nanoGPT speedrun record contributions; Muon co-authorship; optimizer theory on matrix manifolds |

Franz Louis Cesista is a competitive-programming-trained ML researcher whose recent work centers on **first-principles optimizer theory** — deriving optimizers like Muon as steepest descent under spectral/Finsler norms — and hands-on LLM training speedrunning. He is currently a Member of Technical Staff at **Mirendil**, after earlier stints as a Research Scientist / early engineering hire at **Expedock Software Inc.** (logistics automation) and booking-demand forecasting work for **Grab**'s Southeast Asia operations.

## nanoGPT speedrun contributions

Franz Louis Cesista is credited in the official [modded-nanogpt](https://github.com/KellerJordan/modded-nanogpt)
record table (train a 124M GPT-2 to 3.28 val loss on FineWeb, 8xH100):

| Record | Time | Change | Date | Credits |
|--------|------|--------|------|---------|
| #15 | 3.95 min | U-net pattern value embeddings, code optimizations | 2024-12-08 | @leloykun, @YouJiacheng |
| #20 | **2.992 min** (first sub-3-minute) | Merged QKV, long-short attention, attention scale, lower Adam eps, batched Muon | 2025-01-16 | @leloykun + 5 others |
| #21 | 2.933 min | Reduced batch size | 2025-01-26 | @leloykun |

## Muon co-author

Listed as **Franz Cesista** among the Muon co-authors ("joint work with Keller Jordan,
Yuchen Jin, Vlado Boza, Jiacheng You, Franz Cesista and Laker Newhouse") in
Jeremy Bernstein's [Deriving Muon](https://jeremybernste.in/writing/deriving-muon).
See [[concepts/jxbz]].

His personal research agenda extends this line: a long series of "Ponder" notes derives
optimizers as **steepest descent under arbitrary norms** (spectral norm, Schatten-p,
Finsler-structured manifolds, Stiefel manifold, Birkhoff polytope), and asks "In which
space do my features live?" rather than "Which optimizer should I use?" Notable entries:

- **Muon from first principles** — what makes Muon different from other optimizers and why it works
- **LoRA-Muon** — applying Muon's spectral steepest-descent rule to low-rank adaptation; learning rates transfer across rank/width/depth
- **Muon optimizer coefficients** — optimizing Newton–Schulz coefficients for an extra 1–2% on top of Muon's ~2x efficiency gain over Adam
- **Universal convergence bounds** for first-order optimization under arbitrary norms with Nesterov momentum + decoupled weight decay, including critical batch-size scaling laws
- **GRPO critique** — argues GRPO may not be the best choice for training reasoning models
- **Lean4 formalization** — deriving Flash Attention 2, FlashNorm and other "flash" kernels automatically in Lean4, lowered to TileLang (see `steepest-descent-lean` repo, 18 stars)

## Publications & applied work

- **RASG** (IEEE MIPR 2024) — Retrieval Augmented Structured Generation for Business Document Information Extraction; SOTA on Key-Information Extraction (KIE) and Line Items Recognition (LIR).
- **Multimodal Structured Generation (MMSG)** — CVPR 2nd Multimodal Foundation Models Challenge: constrains output logits of frozen multimodal foundation models to reason-then-emit structured output; 2nd place on the hidden test set in Phase 2.
- **Lipschitz Transformers** — trains transformers with Lipschitz certificates enforced throughout training (no layer norm / QK norm needed); found optimizer dynamics matter — switching AdamW → Muon improves weight decay and spectral normalization, reaching equal performance at lower Lipschitz bounds.

## Systems & open-source work

- **flash-attention-minimal** (38 stars) — Flash Attention 1 & 2 in ~350 lines of CUDA/C++
- **orthogonalizing conv layers** — orthogonalizing circular convolutional layers for the Muon optimizer
- **flex-nano-vllm** — FlexAttention-based minimal vLLM-style inference engine for fast Gemma 2 inference
- **parameter-golf** — train the smallest LM that fits in 16MB (best model wins)
- **llama2.cpp** — C++ Llama2 implementation with parallelized multi-head attention over Karpathy's original

## Competitive programming background

2x IOI (International Olympiad in Informatics) and 2x ICPC World Finalist. Maintains a competitive-programming algorithms/data-structures collection used by the community. Russian AI Cup World Finals entries: Codeball (2018, physics-aware Rocket-League-style bot orchestrator) and Codewars (2017, particle-swarm/potential-flow RTS AI).

## Related Pages

- [[concepts/jxbz]] — Muon theory author
- [[concepts/brendanh0gan]] — fellow speedrun contributor
- [[entities/grad]] — fellow speedrun contributor
- [[entities/you-jiacheng]] — co-credited on speedrun record #15

## Sources

- GitHub profile + repo listing (scraped 2026-12-20)
- Personal site: [About](https://leloykun.github.io/), [Papers](https://leloykun.github.io/papers/), [Ponder](https://leloykun.github.io/ponder/), [Personal Projects](https://leloykun.github.io/personal-projects/) (via Jina Reader, 2026-12-20)
- X profile @leloykun via xurl (2026-12-20)
- [modded-nanogpt record table](https://github.com/KellerJordan/modded-nanogpt)
- [Deriving Muon — Jeremy Bernstein](https://jeremybernste.in/writing/deriving-muon)

> Note: enrichment on 2026-12-20 skeleton-enrich-daily run. Profile deliberately conservative — all claims from his own site, GitHub, X bio, and the modded-nanogpt record table.
