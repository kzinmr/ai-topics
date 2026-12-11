---
title: "doubleAI"
type: entity
created: 2026-10-24
updated: 2026-12-11
tags:
  - company
  - model
  - formal-verification
  - program-synthesis
  - performance
  - startup
  - ai-research
  - self-improving
sources:
  - https://heymaxwell.ai/
  - https://doubleai.com
  - https://www.doubleai.com/research/can-llms-redesign-themselves-as-they-train
  - raw/articles/2026-10-22_doubleai-maxwell-code-execution-model.md
related_concepts:
  - code-execution-model
  - mechanistic-intervention
---

# doubleAI

doubleAI is a startup that coined the **Code Execution Model (CEM)** category — AI models that sit between code and silicon, rewriting a running program's binary for the exact machine and data it sees, with every rewrite formally proven equivalent to the original. Its first product, **Maxwell** ("Maxwell's Daemon"), opened for early access in October 2026.

**▶ Summary**: Startup behind Maxwell, the self-described first Code Execution Model — formally-proven, in-process binary rewriting with up to 38× pipeline / 4.25× kernel speedups claimed.

## Product: Maxwell

Maxwell watches a program execute, then swaps in formally-proven optimizations tailored to that machine while the program keeps running — on both CPUs and GPUs. Reported results (all self-published): 38× faster data-processing pipelines, 4.25× faster AI inference kernels, 1.87× faster LTX-2.5 4K video generation (134s vs 250s per clip on two B200s), 90% of SOL-ExecBench Blackwell kernels beating NVIDIA's PyTorch baselines after one day of search, and a verified drop-in cuGraph reimplementation 3.6× faster on average. See [[concepts/code-execution-model]] for the category framing, the formal-verification correctness gate, and the credibility caveats.

## Positioning

The company's public materials frame CEMs as a distinct model class from code-writing LLMs: a CEM's output is a binary, not source; its constraint set is "the model must never err," since no human reviews the swaps; and its enabling tool is formal verification — the same technique doubleAI credits with recent AI-driven advances in mathematics.

## Research: Mechanistic Intervention (Dec 2026)

Beyond Maxwell, the doubleAI / Maxwell team published **"Can LLMs redesign themselves as they train?"** (Dec 2026) — a research direction that inserts a **coding agent into a neural network's training run** so architecture becomes learnable. The agent discovers its own interpretability tool, the **phantom gradient** (the gradient of the loss w.r.t. internal representations, `∂L/∂h_ℓ` at every token/layer, requiring centring normalisation), and grows **"code layers"** into the network behind zero-initialised gates. Self-reported results: nanochat 12L/~286M with 3 inserted code layers keeping a persistent loss gap; CLRS-Text in-between-size accuracy **33%→79%**; **DeepSeek-V4.1-Flash** self-editing with its own code layer raising AIME/HMMT 2026 **64%→71%** (without thinking). A notable finding: inserting a layer mid-training beats including it from step 0. See [[concepts/mechanistic-intervention]] for full method and caveats. All figures are self-published vendor results with no third-party reproduction.

## Caveats

Coverage of doubleAI consists almost entirely of its own product site (`heymaxwell.ai`, `doubleai.com`). There is no third-party benchmark reproduction, no published paper, and no independent reporting in this wiki's corpus as of 2026-10-24. Treat it as an early-stage, unverified vendor.

## Related

- [[concepts/code-execution-model]] — the category it proposes; full results and analysis
- [[concepts/formal-verification-llm-agents]] — proof-based correctness gating (Anthropic × Theorem, Verus)
- [[concepts/inference]] — the layer Maxwell claims to automate
- [[concepts/ai-supply-chain-security]] — trust surface of a live binary rewriter
- [[concepts/mechanistic-intervention]] — the team's Dec 2026 coding-agent-in-training research

## Sources

- [Maxwell — The first Code Execution Model](https://heymaxwell.ai/) (raw: `raw/articles/2026-10-22_doubleai-maxwell-code-execution-model.md`)
- [Can LLMs redesign themselves as they train?](https://www.doubleai.com/research/can-llms-redesign-themselves-as-they-train) (Dec 2026, via True Positive Weekly #188)
