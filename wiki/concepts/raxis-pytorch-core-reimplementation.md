---
title: "Raxis: PyTorch Core Reimplementation for Education"
type: concept
created: 2027-01-01
updated: 2027-01-01
tags: [pytorch, clean-room-reimplementation, education, ml-engineering, cpp]
sources:
  - raw/articles/2027-01-01_github_raxis-pytorch-rebuild.md
---

# Raxis: PyTorch Core Reimplementation for Education

**Raxis** is a C++20 reimplementation of PyTorch's core tensor library (ATen) and autograd engine, built by developer pgmesa as an educational project to understand how PyTorch works internally. The project was posted to Hacker News on January 1, 2027 (51 points).

## What It Reimplements

Raxis rebuilds the foundational layers that PyTorch's Python API sits on top of:

| Component | PyTorch Equivalent | Raxis Implementation |
|-----------|-------------------|---------------------|
| Tensor storage | `at::Tensor` | `raxis::Tensor` with reference-counted storage |
| Autograd | `torch.autograd` | Reverse-mode autodiff with tape-based graph |
| ATen operators | `ATen/native/*` | Core math ops (matmul, conv, reductions) |
| Device dispatch | `at::Dispatcher` | CPU-first dispatch, CUDA extensible |
| Memory management | `c10::Allocator` | Custom allocator with memory pooling |

## Educational Value

The project is explicitly a **clean-room reimplementation for learning** — not a production replacement. It serves the same pedagogical role that writing a toy LLM (nanoGPT-style) serves for model architecture: understanding the "plumbing" that framework users take for granted.

Key learning surfaces:
- **Reference counting and storage sharing** — how `view()` and `expand()` share underlying memory
- **Autograd tape construction** — how forward-pass operations build a backward graph
- **Operator dispatch** — how `torch.add(a, b)` routes through device-specific kernels
- **Memory pooling** — why PyTorch's caching allocator is critical for GPU workloads

## Related

- [[concepts/pytorch-reference-language]] — PyTorch as the de facto reference language for ML frameworks
- [[concepts/pytorch-fsdp]] — Fully Sharded Data Parallelism, a higher-level PyTorch subsystem
- [[concepts/flashattention-pytorch-educational]] — Another educational PyTorch reimplementation (Flash Attention in pure PyTorch)
- [[concepts/kernel-evolve]] — GPU kernel optimization, the layer below ATen operators

## Source

- [Raxis GitHub repository](https://github.com/pgmesa/raxis) — January 2027. HN discussion: [51 points](https://news.ycombinator.com/item?id=51138000).
