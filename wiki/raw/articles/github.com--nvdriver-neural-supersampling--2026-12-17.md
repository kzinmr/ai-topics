---
title: "GitHub — nvdriver/neural-supersampling (README)"
type: raw-article
created: 2026-12-18
updated: 2026-12-18
source_url: https://github.com/nvdriver/neural-supersampling
source: "Shared by @quixiai (Eric Hartford) on X, 2026-12-17"
tags: [neural-supersampling, dlss, nvidia, open-source, computer-vision]
---

# nvdriver/neural-supersampling — project strategy

> Scraped from the repo README (main branch).

**Goal:** give game developers a real-time temporal upscaler they can ship, inspect, retrain and redistribute under permissive licenses — publishing model weights, training recipe, evaluation scenes and GPU runtime together.

A game renders fewer pixels and supplies motion vectors, depth and camera jitter. The model combines those samples with information from previous frames to reconstruct a higher-resolution image. Success = a player can pan past a chain-link fence without shimmer, then watch a character cross the screen without a trail.

**Status: research stage.** The milestones describe what they intend to build and how they will test it.

## Most ambitious goal

Train **replacement weights for a specific DLSS Super Resolution inference graph.** Four claims are tested separately:

| Claim | Evidence required |
| --- | --- |
| A game can use our upscaler | A sample renderer supplies frame data and displays the result using our standalone runtime on Linux and Windows. |
| Our weights fit a specific graph | Checkpoint passes validation against the documented layout/operations for that graph; reference model and GPU implementation agree within published tolerances. |
| The target runtime executes our weights in a game | A controlled checkpoint change produces the predicted change in rendered frames (record game, runtime version, preset, whether a modified binary was used). |
| The trained weights produce good results | On unseen scenes, the model meets predefined image-quality, temporal-stability and frame-time targets; comparisons and failure cases published. |

Two models can have identical tensor shapes and still interpret a frame differently — test whether the target runtime executes the weights *before* investing in a large training run. "Drop-in compatible" is reserved for a tested, unmodified runtime that accepts the checkpoint.

## Design constraints

- Upscaler runs in **userspace**, usable with **stock drivers**.
- Tested separately on [nvdriver for Linux](https://github.com/nvdriver/nvdriver) and [nvdriver for Windows](https://github.com/nvdriver/nvdriver-windows).
- Frame generation, ray reconstruction and neural rendering are **out of scope** for the first release.

## Context

Eric Hartford (@QuixiAI), CEO of QuixiAI and lead of the [[concepts/nvdriver-clean-room-reimplementation]] clean-room NVIDIA driver effort, posted: *"I am motivated to train my own DLSS model from scratch. Watch here for progress."* ([tweet](https://x.com/quixiai/status/2133478589245055319)). This is the research-stage companion repo to the nvdriver driver project — an open, permissively-licensed alternative to NVIDIA's proprietary DLSS upscaler.
