---
title: "NemoChonk preserve_thinking benchmarking artifact (Dec 24, 2026)"
type: query
created: 2026-12-27
updated: 2026-12-27
tags:
  - gguf
  - quantization
  - inference
  - benchmark
  - llm-inference
  - chat-template
  - vllm
sources:
  - https://x.com/danielhanchen/status/2136129345462911311
  - https://github.com/NielsRogge/harbor-hf-jobs/blob/a3acc3f4aff138706bba3abf5e282824641feb44/harbor_hf/templates/nemochonk_tools.jinja#L18
---

# NemoChonk preserve_thinking benchmarking artifact

**Question**: Why did Unsloth's lossless UD-Q8_K_XL / UD-Q4_K_XL NemoChonk GGUFs appear to "overthink" 3–4x more than vLLM runs in third-party evals?

**Answer** (Daniel Han, Dec 24, 2026): It was a harness configuration artifact, not a quantization defect. llama.cpp was invoked with `preserve_thinking = False` while vLLM ran with `preserve_thinking = True`. With thinking blocks not preserved across turns, the GGUF runs had to **rethink every turn** — inflating token counts 3–4x versus the vLLM baseline ([tweet](https://x.com/danielhanchen/status/2136129345462911311)).

## Durable takeaways

- **`preserve_thinking` parity is a mandatory control in llama.cpp-vs-vLLM comparisons** for reasoning models. Asymmetric settings turn a harness flag into a fake "model overthinks" result.
- The offending template was traced to a specific line of the eval harness itself — NielsRogge's `harbor-hf-jobs` NemoChonk tools chat template ([nemochonk_tools.jinja#L18](https://github.com/NielsRogge/harbor-hf-jobs/blob/a3acc3f4aff138706bba3abf5e282824641feb44/harbor_hf/templates/nemochonk_tools.jinja#L18)), i.e. Harbor running on HF Jobs. Eval-harness chat templates, not just serving-engine flags, can decide this.
- Methodological lesson generalizes beyond NemoChonk: before attributing verbosity/thinking-length differences to quantization (GGUF vs safetensors), verify both stacks render identical chat templates and think-block handling. Related reading: [[concepts/post-training/grpo-rl-training]] (thinking-budget behavior under RL), [[concepts/llama-cpp]].

## Context

- NemoChonk quants ship from [[entities/daniel-han|Daniel Han]] / Unsloth; the "lossless UD-*" naming scheme and KLD-based validation are documented in Unsloth docs (see [[entities/muse-glimmer]] INT4/NVFP4 QAT analysis section).
- Han's follow-up reply (Dec 25, status 2136383212045939163) on UD-Q4_K_XL vs UD-IQ4_XS naming is logged separately on [[entities/daniel-han]].
