---
title: "Justine Tunney"
type: entity
created: 2026-05-04
updated: 2026-11-29
tags:
  - entity
  - person
  - open-source
  - company
aliases:
  - Justine Tunney
  - jart
  - justine.lol
sources:
  - https://justine.lol/
  - https://github.com/jart
  - https://justine.lol/matmul/
  - raw/articles/justine.lol--matmul--95d4772b.md
  - raw/articles/justine.lol--rseq--3947646a.md
  - raw/articles/jart.dev--history--cca3e6be.md
---

# Justine Tunney

**Justine Tunney** is a software engineer and open-source developer known for creating **llamafile**, leading the `llama.cpp` CPU performance work, her contributions to the Cosmopolitan Libc project, and her deep expertise in restartable sequences (rseq) for multicore systems programming. She was previously at Mozilla (llamafile) and Google.

## Overview

Tunney is one of the most impactful engineers in the local LLM ecosystem. Her work on CPU-side optimization for LLM inference — particularly the 84 new matrix multiplication kernels for llamafile — demonstrated that CPUs can achieve competitive performance for prompt processing, challenging the assumption that GPUs are strictly necessary for LLM inference.

She is a prolific systems programmer with deep expertise in CPU architecture (ARM, x86, AVX), assembly optimization, cross-platform binary distribution through Cosmopolitan Libc, and Linux kernel syscall interfaces (particularly rseq).

## Key Projects

| Project | Description |
|:--------|:------------|
| **llamafile** | Single-file executable LLM runner — bundles model weights + inference engine into one binary. Created at Mozilla. |
| **llama.cpp CPU kernels** | 84 matrix multiplication kernels achieving 30-500% speedup over standard llama.cpp on CPUs |
| **Cosmopolitan Libc** | A libc implementation that allows C/C++ programs to run on multiple OSes (Linux, Mac, Windows, FreeBSD) from a single executable |
| **tinyblas** | Custom BLAS implementation for llamafile with hand-tuned CPU matmul kernels |
| **cosmocc / rseq utilities** | Cosmopolitan runtime with rseq-based scalable malloc, sharding, and hit counter implementations |

## Key Technical Contributions

### CPU Matrix Multiplication (84 Kernels)

Tunney's work on `GGML_OP_MUL_MAT` (~95% of llama.cpp's processing time) is foundational to local LLM inference performance:

- **Architecture-specific tuning:** ARMv8.2, Intel Alderlake, AVX512 (Zen 4), Apple Silicon
- **Outer-loop unrolling:** Vectorized outer products sharing register loads across multiple FMA operations
- **Custom threading model:** Avoids OpenMP spinlock starvation via `BEGIN_KERNEL`/`END_KERNEL` macros
- **Efficiency core management:** Specifically avoids running on efficiency cores to prevent lockstep bottleneck

> "I believe by improving the core technology, we can give users the best possible llama.cpp experience... quantization could become the bigger bottleneck [than memory bandwidth]. That would mean less need to trade away knowledge for speed."

**Benchmark scope (Mar 2024):** measured across Skylake (i9-9900), Raspberry Pi 5 (ARMv8.2 dotprod/fp16 ISAs) and Alderlake (i9-14900K). 2x speedup vs llama.cpp on Skylake for F16/Q8_0; RPI5 gained a further ~2x from an AVX512-derived kernel (both CPUs share 32 vector registers). On Alderlake, x86 kernels use a float32 compute type internally (no rounding-error tradeoff, unlike ARMv8.2 fp16), and llamafile deliberately avoids efficiency cores. Practical application: a spam-filter pipeline (`llamafile -m TinyLlama-1.1B-Chat --grammar 'root ::= "yes" | "no"'`) classifies email in 3s on RPI5 and 420ms on Alderlake — an example where **prompt eval time, not token generation, is the binding constraint**.

### Restartable Sequences (rseq) — May 2026

Tunney's deep-dive article on Linux restartable sequences (Linux 4.18+, 2018) demonstrates the power of rseq for multicore systems programming:

**Performance results on high-core-count CPUs:**

| CPU | Cores | rseq malloc speedup | Hit counter (rseq vs mutex) |
|:----|:-----:|:-------------------:|:--------------------------:|
| Raspberry Pi 5 | 4 | 3× | — |
| System76 Thelio Astra (Ampere Altra) | 128 | **34×** | 274M vs 161K ops/sec |
| AMD Threadripper Pro 7995WX | 96 | **43×** | 274M vs 161K ops/sec |

**Key insight:** When comparing rseq to a naive glibc mutex for hit counter increment, rseq achieves **a million times faster** CPU-time consumption.

**LLM competence note:** Tunney notes that "LLMs are not yet smart enough to help build restartable sequences" — a relevant data point for the [[concepts/llm-understanding]] debate and the frontier of AI-for-systems-programming.

### Career Update (May 2026)

Tunney received a job offer from Google's Gradient Canopy team to improve TPU performance for Gemini.

### Llamafile

Created a zero-dependency, single-file executable for running LLMs locally by bundling weights and `llama.cpp` into a Cosmopolitan Libc binary. Democratized local LLM access. 32% organizational adoption reported.

## Positions & Writings

### AI Training Shouldn't Erase Authorship (Aug 2024, jart.dev)

Tunney's most direct statement about AI training data, and the ethical complement to her technical
open-source work. She quit Google in 2018 to work as an open-source hobbyist (Cosmopolitan, published under
the permissive **ISC license**), explicitly as a **gift economy** bet: BSD-style licenses forfeit
monetization, so the compensation is attribution — "Folks see my name at the top of each source code file,
and they remember that I was someone who helped them."

Her grievance is that frontier models trained on that code **return the substance but not the credit**.
Asking Claude "what sort of code has Justin Tunney wrote?" yields "the faintest idea" — it instead
misattributes her to a 13-year-old Wall Street protest, so the only surviving trace of her public identity
is the least flattering one. **Mechanism she identifies**: data builders treat authorship metadata as PII;
she names Microsoft's **presidio** as representative of the GitHub-scraping scrubbers that strip names, git
metadata and copyright comments, keeping "the wisdom and alpha my code contains, and not the story of the
people who wrote it."

Her normative claim is a *licensing* claim, not merely a courtesy: "if these AIs like Claude are learning
from my code, then what I want is for Claude to know and remember that I helped it. **This is actually
required by the ISC license.**" Full analysis: [[concepts/open-source-licensing]].

Stakes framing: "Imagine if Isaac Newton's name was erased, but the calculus textbooks remained" —
attributed publication being the pillar that made science work for 500 years, and role models (Linus
Torvalds for her) the mechanism by which children enter programming. She contrasts early Google, which
"didn't just provide knowledge, but also connected visitors with webmasters" via PageRank, against today's
de-attribution, and predicts the robots.txt-style trust collapse that follows when the sharing contract
breaks. Her constructive ask is provenance infrastructure, not scrubbing: "AI can help us discover the
provenance of ideas. It can illuminate who the unsung heroes are."

## Cross-References

- [[concepts/inference/llama-cpp]] — Contributed CPU matmul optimizations
- [[concepts/local-llm/_index]] — Local LLM ecosystem
- [[concepts/llm-understanding]] — LLM competence frontier (rseq builders not yet replaceable)

## Sources

- [justine.lol](https://justine.lol/)
- [GitHub: jart](https://github.com/jart)
- [LLaMA Goes Faster on CPUs](https://justine.lol/matmul/)
- [Restartable Sequences](https://justine.lol/rseq/) (May 31, 2026)
