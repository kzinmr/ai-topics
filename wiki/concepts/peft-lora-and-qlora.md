---
title: "PEFT — Parameter-Efficient Fine-Tuning"
type: concept
aliases:
  - peft-lora-and-qlora
  - PEFT
  - Parameter-Efficient Fine-Tuning
created: 2026-04-25
updated: 2026-12-11
tags:
  - concept
  - fine-tuning
  - training
status: redirect
related:
  - concepts/post-training/peft-lora-qlora
  - concepts/qlora
  - concepts/post-training/fsdp-qlora
sources: []
---

# PEFT — Parameter-Efficient Fine-Tuning

> **Redirect**: the canonical page is [[concepts/post-training/peft-lora-qlora]] — the full PEFT technique catalog (LoRA, QLoRA, adapters, prefix tuning), memory math, and practical guidance.

## Redirects

- **PEFT / LoRA / QLoRA technique catalog** → [[concepts/post-training/peft-lora-qlora]]
- **QLoRA specifically** (NF4 quantization + double quantization + paged optimizers) → [[concepts/qlora]]
- **FSDP + QLoRA at scale** (Answer.AI × Dettmers × HF × Mobius Labs) → [[concepts/post-training/fsdp-qlora]]
- **Frameworks** → [[concepts/post-training/axolotl|Axolotl]], [[concepts/post-training/unsloth|Unsloth]]
- **Quantization primitives QLoRA builds on** → [[concepts/bitsandbytes]], [[concepts/hqq]]

## Key Ideas (preserved from original)

- **Memory problem**: full fine-tuning of a 70B model requires hundreds of GBs of GPU memory; PEFT reduces this dramatically by updating <1% of parameters.
- **LoRA**: freeze base weights, train low-rank update matrices (rank *r*) attached to attention/MLP projections.
- **QLoRA**: LoRA on top of a quantized (NF4) frozen base — fine-tune 65B on a single 48GB GPU.
- **Same factorisation, other uses**: low-rank factorisation also appears outside adaptation — see [[concepts/low-rank-vocab-embeddings]].

## Related Pages

- [[concepts/fine-tuning]] — decision framework (redirect hub)
- [[concepts/post-training/fine-tuning]] — when to fine-tune vs prompt
- [[entities/sebastian-raschka]] — popular LoRA explainer author
- [[entities/phil-schmid]] — QLoRA / HF PEFT ecosystem
