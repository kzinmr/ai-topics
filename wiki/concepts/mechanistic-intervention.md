---
title: "Mechanistic Intervention (doubleAI)"
type: concept
created: 2026-12-11
updated: 2026-12-11
tags: [mechanistic-interpretability, self-improving, recursive-self-improvement, model-architecture, llm-training, transformer-architecture, ai-research, agentic-coding, code-generation, weight-editing]
sources:
  - https://www.doubleai.com/research/can-llms-redesign-themselves-as-they-train
  - raw/newsletters/2026-12-10-true-positive-weekly-188.md
related_concepts:
  - recursive-self-improvement
  - interpretability
---

# Mechanistic Intervention (doubleAI)

A research direction from **doubleAI** (the Maxwell team, Maxwell = "Maxwell's Daemon", `doubleai.com`) that puts a **coding agent inside a neural network's training run** so that architecture — the last hand-designed piece of a transformer — becomes learnable during training. The agent reads the network's internal state the way mechanistic interpretability does, but instead of explaining a *finished* network it *changes* the network while it can still adapt: it diagnoses what the network fails to learn and fixes it by writing small programs that grow into the network as new layers.

**▶ Summary**: Self-reported early results where a coding agent, inserted into a transformer's training loop, discovers its own interpretability tools ("phantom gradient") and injects "code layers" — closing generalisation gaps gradient descent cannot reach.

## Core idea

Only a network's weights normally change during training; optimiser, data mix, and architecture stay static. The team asks: why not make *everything* learnable, including architecture? Programs generalise **by construction** (same rule applied to every input, seen or unseen) and are short (minimum-description-length: the shorter the hypothesis, the fewer examples needed), so code can cover for gradient descent, which "settles for whatever lowers the loss fastest" — often shortcut representations that are fractured, entangled, and hold only on training data.

## The phantom gradient

The **first mechanistic-intervention tool discovered by the agent**. Unlike ordinary gradients (w.r.t. weights), the **phantom gradient** is the gradient of the loss **w.r.t. the transformer's internal representations** — `∂L/∂h_ℓ` at every token and every layer. It is "the gradient of weights that are not there": imagine giving every token, in every document, its own zero-initialised weight per layer added to its representation; the phantom gradient is the gradient those weights would receive. It forms a **demand map** showing where SGD fails to satisfy the loss; persistent per-layer demand across checkpoints triggers a code-layer insertion.

**Centring normalisation is required.** Raw phantom-gradient tensors mislead — dominated by *which token* the answer is. The agents discovered they must first subtract, for each layer, the mean over all documents whose correct next token is the same, leaving what the *context* asked for. Candidate code layers are scored by how closely their output points along the centred phantom gradient on held-out documents, vs a plain linear-map baseline; the final keep/drop decision is still left to ordinary training.

## Code layers

Small programs grown into the network as new layers, inserted **behind a gate initialised at zero**; if useful, gradient descent opens the gate within ~100 steps, turning a discrete architecture edit into a continuous optimisation. Layers are often **"alien"** — e.g. one computes gradients of hidden representations within a single forward pass and uses them to self-correct.

**Timing matters** (a new training dynamic): inserting a layer mid-training can beat training with it from step 0 — inserted later, the network has already built its own circuits and learns to use the layer on top of them; present from the start, it leans on the layer instead of building circuits.

## Experiments and results

- **Sample-efficiency (nanochat)** — Karpathy's [2025] small ChatGPT-style LM: a **12-layer, ~286M-parameter** transformer, ordinary next-token training. Identical setup except the agent may insert code layers at chosen checkpoints. The agent inserted **3 code layers**, loss dropped below ordinary training after each, and the **gap persisted to the end of training (step 5,000)**.
- **Out-of-window recall** — a **124M-parameter** transformer on 8K-token docs with attention limited to a sliding window of the last 500 tokens. The agent designed an **exact-match lookup** layer (retrieves tokens that followed earlier occurrences of the last three tokens, added to every attention head). Recall of a variable defined 600–4,000 tokens earlier is impossible without it; inserted at step 1,200 it **recalls far more** than the layer present from step 0.
- **CLRS-Text** (classical-algorithm benchmark; [Markeeva et al. 2024]) — a 12-layer ~86M transformer plateaus at 55%. Trained normally, the model solves only the input sizes it saw and **fails on the sizes in between**; code layers grown during training **close most gaps, raising in-between accuracy 33% → 79%**.
- **Self-editing** — **DeepSeek-V4.1-Flash**, acting as the agent on itself with a code layer that reads its own hidden states, raised accuracy on **AIME 2026 and HMMT 2026 from 64% → 71% (without thinking)**.

## Rigor & caveats

The test set is kept hidden from the agent in every experiment; surviving candidates race a **control run** (same checkpoint/batches, layer switched off, to rule out a "lottery ticket") and a **sham layer** (matched parameters but corrupted information, to rule out pure parameter-count gains). All numbers are **self-reported by doubleAI** with no third-party reproduction or published paper in this wiki's corpus — treat as early-stage, unverified. Results are explicitly "early signs"; the mechanistic-intervention toolkit is described as "still at an early stage", with a call for community development.

## Relation to recursive self-improvement

Positioned as models "carrying themselves beyond the tasks they already know" — doing science on themselves with people setting only the goal and the rules. It is a concrete, architecture-level instance of [[concepts/recursive-self-improvement]], distinguished by its mechanistic-interpretability grounding (phantom gradient) and the timing-dependent training dynamics it reveals.

## Related

- [[concepts/recursive-self-improvement]]
- [[concepts/interpretability]]
- [[concepts/weight-space-programming]]
- [[entities/doubleai]]

## Sources

- [Can LLMs redesign themselves as they train? — doubleAI](https://www.doubleai.com/research/can-llms-redesign-themselves-as-they-train)
- Curated via True Positive Weekly #188 (Andriy Burkov); raw: `raw/newsletters/2026-12-10-true-positive-weekly-188.md`
