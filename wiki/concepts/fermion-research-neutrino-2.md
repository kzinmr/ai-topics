---
title: "Fermion Research Neutrino-2 (26B reasoning in 4.8 GB)"
type: concept
created: 2026-12-24
updated: 2026-12-24
tags: [fermion-research, open-weight, quantization, kv-cache, on-device-ai, local-llm, reasoning-model, looped-models, inference-economics, thinking-machines-lab, developer-tooling]
confidence: medium
related:
  - "[[entities/thinking-machines-lab]]"
  - "[[concepts/inkling]]"
  - "[[concepts/dynamic-residual-routing]]"
  - "[[concepts/agent-model-drift]]"
sources:
  - raw/articles/2026-12-24_fermion-research_neutrino-2-26b-in-4-8gb.md
  - https://www.fermionresearch.com/research/neutrino-2/
  - https://news.ycombinator.com/item?id=51033885
---

# Fermion Research Neutrino-2 (26B reasoning in 4.8 GB)

On December 24, 2026 Fermion Research released **Neutrino-2**: a **26.4B-parameter looped reasoning model shipped at 4,795,427,584 bytes (4.80 GB)** — 4.07× smaller than the model's own 19.53 GB official release and 10.87× smaller than its 16-bit weights (52.14 GB). Fermion claims **98.8% of the official release's accuracy across nine benchmarks** (MMLU-Pro, GPQA-Diamond, MATH-500, HumanEval+, MBPP+, IFEval, GSM8K, BFCL, MGSM), **over 100 tok/s on a fanless 16 GB MacBook Air**, **2,073 tok/s on a single H100** at batch size 288, and **full 131,072-token context in 6.3 GB of RAM**. HN reached **425 points / 36 comments** (item 51033885).

## Technical claims

| Item | Claim |
|---|---|
| Base | Built on **Inkling-2-Mini** (Thinking Machines Lab) |
| Architecture | Looped — a sub-network re-executes on every token |
| Weight file | 4.80 GB vs 19.53 GB official release, 52.14 GB at 16-bit |
| CPU-only | 17.3 tok/s on CPU cores with the GPU off — above Bonsai 2.5 27B, Gemma 4 12B and Loyal-Puli 30B running on a full GPU |
| Without draft head | 44.4 tok/s, claimed 1.7× the fastest other 25B+ model tested |
| KV cache | **Fermion-KV** (new KV-cache compression) holds 131K context in 6.3 GB total RAM (6.5 GB balanced) |
| Tool calling | 78.1% BFCL with the **Collider** agent, above the official release |
| Runtime | `pip install -U fermion-research`, Metal 4 + ARM64 NEON binaries for Apple silicon, CUDA for Linux/NVIDIA |
| Agent | **Collider**, Apache-2.0, zero-dependency, fully local: MCP servers, custom Python tools, thinking-loop circuit breaker, `--kv auto\|compact\|fp16` |
| License | **Fermion Community License 1.1** — free for research/education/personal and for companies under US$1M revenue *and* under US$1M funding; commercial licence above that |

Fermion's stated hard part is the loop: because the core block re-runs on every token, quantization error in that block is fed back into itself and compounds across long reasoning chains, and standard low-bit formats do not fit the architecture. Its benchmark framing is also pointed — it argues **perplexity hides how compressed models really fail** (loops mid-proof, broken JSON in tool calls, near-working code, collapse outside English), which is why nine task benchmarks were run head-to-head instead.

## The contested parts

- **"Open-weight" vs the licence.** Top comment `thrtythreeforty`: "I will die on this hill: I wouldn't describe this as an open-weight (let alone open-source) model, but the weights are available to download and run on your laptop. The licence restricts large companies from using it." `trvz` pushed back that open-source claims nothing about the licence and commercial restriction is legitimate. The **compression method itself is undisclosed**, which `59nadir` generalised into "US labs in a nutshell".
- **Proprietary kernels under an open weight file.** The public binary is not the production stack: Fermion states it builds "substantially faster proprietary datacenter and edge kernels" and sells internal-kernel licensing plus custom post-training, claiming up to 90% inference-cost reduction versus frontier APIs. `sbinnee` ("their engine seems proprietary? … I will stick to llamacpp") and `bunnywantspluto` ("point your agent at reverse-engineering their engine and port it to llama.cpp") mark the split between the open-weights community's expectation and this business shape. `Tade0` recommended Strata/PolyStrata instead, with the claim that llama.cpp deliberately trades peak performance for portability.
- **Vendor-reported numbers.** Every figure above is Fermion's own, on its own harness; no third-party replication exists as of Dec 24. Treat the 98.8%-retention claim as vendor-attested until reproduced.
- **Where the ceiling is.** `sfifs` (running mid-sized MoE quants on two DGX Sparks, ~90% lower opex) and `neutrinobro` argue there is still large headroom at low parameter counts; `d-cc` questions whether anyone needs this locally when a $20/month subscription exists; `fakwandi_priv` sees it as the enabling condition for always-on personal assistants, with DRAM — not FLOPs — as the binding constraint.

## Why it matters

This is the sharpest 2026 illustration of a structural tension: a **local-inference artifact that is simultaneously open-weights, closed-method, and licence-restricted**, sold through a kernel-licensing business. It supplies the demand-side argument for on-device agents (frontier-adjacent reasoning in a fanless laptop's RAM budget) while withholding the reproducible method, which is exactly the axis on which the open-weights community grants or withholds legitimacy. Compare the trajectory of its own base model, [[concepts/inkling]] (Apache-2.0, 975B MoE) — the licence posture is not inherited from upstream.

## Related Pages

- [[entities/thinking-machines-lab]] — base-model lineage (Inkling 2)
- [[concepts/inkling]] — the Apache-2.0 upstream model
- [[concepts/dynamic-residual-routing]] — looped/recurrent-in-depth architecture lineage
- [[concepts/agent-model-drift]] — why unverified vendor-side numbers are a reliability problem
