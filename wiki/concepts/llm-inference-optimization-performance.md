---
title: "LLM Inference Optimization & Performance"
type: concept
aliases:
  - llm-inference-optimization-performance
  - inference optimization
created: 2026-04-25
updated: 2026-12-16
tags:
  - concept
  - llm-inference
  - inference-engine
  - performance
  - optimization
sources:
  - wiki/concepts/inference/_index.md
status: redirect
---

# LLM Inference Optimization & Performance

> **Hub redirect.** This 2026-04-25 bulk-import stub (title was a tag pile:
> "llm, inference, optimization, performance") is an **alias point into the
> inference hub**, not a standalone page. The canonical catalog of engines and
> optimization techniques is [[concepts/inference/_index]]. This page is kept
> because 13 pages carry inbound links to this slug — do not fork content here.

## Where the content lives

- **Engines**: [[concepts/inference/vllm]], [[concepts/inference/sglang]], [[concepts/inference/tgi]], [[concepts/inference/llama-cpp]], [[concepts/tensorrt-llm]]
- **Quantization & formats**: [[concepts/nvfp4-4bit-floating-point]], [[concepts/gguf]] (see hub for AWQ/GPTQ/FP8)
- **Speculative decoding / search**: [[concepts/deepspec-dspark]], [[concepts/specscale-speculative-search-serving]]
- **Serving economics & provisioning**: [[concepts/inference-provisioned-throughput]]
- **Scheduling / routing**: [[concepts/coding-agents/model-routing]], [[concepts/token-pooling]] (index-side storage optimization)
- **Hardware angle**: [[concepts/nvidia-blackwell-architecture]], [[concepts/cpu-inference-llm]]

## The five optimization axes (hub summary)

1. **Speculative decoding** — small draft model + large verifier
2. **KV-cache management** — PagedAttention, RadixAttention
3. **Batching** — continuous batching, chunked prefill
4. **Model parallelism** — tensor / pipeline / expert
5. **Quantization** — FP4/FP8/INT4, AWQ, GPTQ

## Related Pages

- [[concepts/inference/_index]] — **canonical hub**
- [[concepts/serving-llms-vllm]] — hands-on serving guide
