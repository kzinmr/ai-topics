---
title: GPT-OSS (OpenAI Open Models)
created: 2026-05-01
updated: 2026-12-29
type: entity
tags:
  - model
  - open-source
  - openai
  - text-generation
  - local-llm
sources:
  - raw/articles/2025-08-05_openai-gpt-oss-open-weight-models.md
  - raw/articles/developers.openai.com--cookbook-articles-gpt-oss-verifying-implementations-readme--ff03cd13.md
  - raw/articles/developers.openai.com--cookbook-articles-gpt-oss-run-locally-ollama-readme--95277d6a.md
  - raw/articles/developers.openai.com--cookbook-examples-gpt-oss-fine-tuning-readme--d01947d1.md
---

# GPT-OSS

OpenAI's first open-weight model release since GPT-2. Released August 5, 2025 under **Apache 2.0 license**. Two Mixture-of-Experts (MoE) variants: `gpt-oss-120b` (117B total, 5.1B active) and `gpt-oss-20b` (21B total, 3.6B active). Trained using reinforcement learning techniques informed by OpenAI's frontier models including o3 and o4-mini.

This release marks a significant strategic shift — OpenAI, historically the most closed of the major AI labs, joining the open-weight movement alongside [[entities/meta]] (LLaMA), [[entities/deepseek]], and [[entities/mistral-ai]].

## Architecture

| Feature | gpt-oss-120b | gpt-oss-20b |
|---|---|---|
| Total Params | 117B | 21B |
| Active/Token | 5.1B | 3.6B |
| Layers | 36 | 24 |
| Experts (Total/Active) | 128/4 | 32/4 |
| Context Window | 128K | 128K |
| Minimum Memory | ~80GB (MXFP4) | ~16GB (MXFP4) |

- **Attention:** Alternating dense and locally banded sparse patterns; Grouped Multi-Query Attention (GQA), group size 8
- **Positional Encoding:** Rotary Positional Embedding (RoPE)
- **Tokenizer:** `o200k_harmony` (open-sourced alongside models)
- **Quantization:** Native MXFP4 support for consumer hardware deployment

## Performance

- **gpt-oss-120b:** Near-parity with o4-mini on core reasoning; outperforms o1 and GPT-4o on HealthBench
- **gpt-oss-20b:** Matches or exceeds o3-mini; optimized for edge/local deployment
- **Adjustable reasoning effort:** low/medium/high — one sentence in system message toggles chain-of-thought depth
- Full chain-of-thought visible to developers (not intended for end-users; may contain hallucinations)

## Safety Framework

- Evaluated under OpenAI's Preparedness Framework
- Internal adversarial fine-tuning on biology and cybersecurity data — models could not reach high-risk capability levels
- $500,000 Kaggle red teaming prize for community-driven safety testing
- CoT monitoring recommended for deployment

## Ecosystem & Deployment
- **Platforms:** Hugging Face, Azure, AWS, vLLM, Ollama, llama.cpp, Databricks
- **Hardware:** NVIDIA, AMD, Cerebras, Groq, Apple Metal
- **Windows:** GPU-optimized ONNX Runtime versions
- **Developer tools:** Harmony Renderer (Python/Rust), Open Model Playground
- **Prompt format:** Harmony prompt format, open-sourced renderer

## Official Verification & Deployment Guides (Cookbook)

OpenAI publishes three Cookbook guides that function as the de-facto conformance reference for the gpt-oss ecosystem:

- **Verifying implementations** — because gpt-oss was trained on the [[concepts/gpt/gpt-oss-model-card|harmony]] format, non-OpenAI inference stacks must map Chat Completions / Responses inputs back to harmony correctly; mismatches cause cascading generation failures and degraded function calling. Two subtleties that break naive ports: (1) **CoT between tool calls** — the model can emit tool calls *inside* its chain of thought, so the raw CoT must be returned by the API and passed back in with the tool result until a final response is reached (raw CoT hidden from end-users but never dropped); (2) **MoE weights are MXFP4-only**, so inference code written for other open models needs adaptation. OpenAI ships a basic PyTorch reference, an optimized Triton implementation, and a verified vLLM implementation as educational baselines. The Responses API is recommended over Chat Completions because its `reasoning` items carry a `content` array with a `reasoning_text` element for raw CoT — "the most important part for accurate performance is to return the raw CoT as part of the output."
- **Running locally with Ollama** — quantized local deployment path for consumer hardware.
- **Fine-tuning with Hugging Face Transformers** — see the multilingual reasoning SFT recipe below.

These sit alongside the [[concepts/gpt/gpt-oss-model-card]] as the primary sources for "is my provider actually correct?" questions — the guide is explicitly written for developers who want to audit a third-party host rather than trust it.

### Multilingual reasoning SFT (gpt-oss-20b)

OpenAI's Cookbook ships a supervised fine-tuning recipe (authored by Hugging Face's Edward Beeching, Quentin Gallouédec, and Lewis Tunstall — the Llama 2 author lineup) that makes `gpt-oss-20b` reason in a chosen language. It targets a subtle failure mode of large reasoning models like [[entities/openai]]'s o3: **the language of the chain-of-thought can differ from the language of the question**, so a Spanish question may be reasoned about in English even when the final answer is translated.

- **Control lever:** a `reasoning language: {language}` instruction placed in the `system`/`developer` message, combined with SFT on a multilingual reasoning dataset rather than prompt-only steering.
- **Data:** `HuggingFaceH4/Multilingual-Thinking` train split; rows are message lists fed to `SFTTrainer` with the original tokenizer so the model's chat template applies.
- **Format:** gpt-oss uses the **Harmony format**, separating channels — `developer` (instructions, incl. reasoning language), `user`, `assistant`, plus the `analysis` channel (the model's chain-of-thought) and the `final` channel (what the end-user sees).
- **Method:** load `gpt-oss-20b` with eager attention and dequantize the **MXFP4** weights; train LoRA (`r=8`, `lora_alpha=16`, `target_modules="all-linear"`) while freezing the base. Because MoE expert projections are *parameters* not modules, `target_parameters` names them explicitly — `7/15/23.mlp.experts.gate_up_proj` and `...down_proj`.
- **Workflow:** `plan` (prints model/dataset/six expert targets, no torch import) → one `--max-steps 1` pilot check (trainable params nonzero, loss finite, adapter config saved) → one-epoch run (grad accumulation 4×4 = 16 examples/update on one GPU) → `evaluate --language German|Chinese` in a fresh process, checking that the answer (e.g. "Canberra") stays correct while the reasoning language switches.

The recipe matters for **multilingual agent deployments** where reasoning-language drift is a correctness and latency issue, not just a cosmetic one. See [[concepts/fine-tuning]].

Environment: Python 3.12 + `uv`, isolated CUDA with bfloat16 support, dequantized weights + optimizer state in memory (check model/dataset licenses first).

## Strategic Significance

OpenAI's embrace of open-weight models under Apache 2.0 represents a pragmatic acknowledgment that the open model ecosystem — led by [[entities/meta]]'s LLaMA family, [[entities/deepseek]], and [[entities/qwen3-6-plus]] — has become an unstoppable force. The permissive license enables fine-tuning, commercial use, and on-premises deployment without API dependency.

OpenAI itself recommends hosted API for multimodal support or managed tools, but gpt-oss provides a sovereign alternative.

## Related
- [[entities/openai]] — parent company and broader model family
- [[entities/hugging-face]] — primary distribution platform
- [[concepts/mixture-of-experts]] — MoE architecture principles
- [[concepts/local-llm]] — local deployment landscape
- [[entities/gemma-4]] — Google's competing open model family
- [[entities/gpt-5.5]] — OpenAI's latest proprietary model
- [[entities/vicki-boykis]] — Identified GPT-OSS as the local model quality inflection point
