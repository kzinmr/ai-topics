---
title: "Weights-as-Code LLM (LLM-authored corpus-statistic weight tables)"
created: 2026-12-01
updated: 2026-12-02
type: concept
tags:
  - model-architecture
  - transformer-architecture
  - weight-editing
  - model-training
  - model-training-as-code
  - interpretability
  - distributed-training
confidence: low
sources:
  - raw/articles/2026-11-30_weights-as-code_llm-writes-initial-weights.md
  - https://news.ycombinator.com/item?id=50699217
related:
  - "[[concepts/weight-space-programming]]"
  - "[[concepts/model-training-as-code]]"
---

# Weights-as-Code LLM

**Weights-as-code** is a language-model architecture (Youngseong Kim, independent researcher; HN 514 pts, item 50699217) in which a frontier LLM writes the *program* that fills ~97% of the model's stored weights with corpus statistics — no gradient step — and gradient descent trains only a small network on top. It is a distinct, more concrete descendant of the [[concepts/weight-space-programming]] idea: rather than an LLM editing a few weights of an existing model, here an LLM authors an entire **compiler** that turns raw text into the model's initial weights.

## Core idea

An LLM (per the preprint, **Gemini 4 Neon**) writes a compiler `P` that compiles a text corpus `D` into frozen sparse tables `T = P(D)`. The compiler converts **31.8B tokens of corpus statistics into a 7.96 GiB bank of sparse tables** — over 97% of the model's stored bytes — without a single gradient step. Gradient descent then trains only a **103M-parameter network** on top of the frozen tables.

The Transformer reads the tables at every position through:
- an **"Engram" block** placed after its fourth layer, and
- **gated fusion with its output logits**.

After pretraining, an **external edit layer** adds new facts *without any training*, enabling continual knowledge updates.

## Reported results

- **Perplexity**: Trained on 10B tokens on a single GPU, the table model reaches word-level perplexity **46.4** on held-out FineWeb-Edu docs — 11% lower than a parameter-matched model without tables (52.1), comparable under standard parameter scaling laws (Kaplan et al. loss ∝ N^−0.076) to making the network ~1.5× larger; +1.2 points mean zero-shot accuracy across ten tasks.
- **Table scaling**: keeping only the most frequent fraction `F` of table entries still improves perplexity with every doubling, with no sign of saturation.
- **Continual knowledge updates**: over 10,000 sequential WikiBigEdit edits, the edit layer answers **99.9%** of edited questions and **97.4%** of their paraphrases, leaves 98.2% of unrelated answers unchanged, and shifts perplexity by only 0.003% at **12 ms per fact with no gradient step**. Fine-tuning and LoRA, by comparison, recall at most 36.3% of edits and push perplexity above 1,000.

Code and results: `github.com/Kim-Ai-gpu/wtable-lm`.

## Assessment (confidence: low)

Single-author, independent preprint; results are **unverified** by third parties. The most-cited HN objections:

- **Not "from scratch" in the strong sense**: `spider-mario` (correcting the HN title) notes the *compiler that builds the tables* was designed by Gemini 4 Neon, which used corpus statistics as initial weights and proposed complementary channels — so an LLM authored the weight-generating program, but this is closer to LLM-designed feature extraction than true gradient-free model creation.
- **Bitter-lesson risk** (`luka598`): LLM doing feature extraction then gradient descent on those features resembles pre-deep-learning pipelines that distilled data via domain knowledge; a machine replacing a human domain expert is still susceptible to the bitter lesson.
- **Continual-update caveat** (`hoppp`): "continual knowledge updates sound good on paper but give it time and it'll learn to curse back like a mofo" — no adversarial/long-horizon safety story for the edit layer.
- **Missing simple baseline** (`gobdovan`): many "NN skill" claims collapse against trivial baselines.
- Adjacent to "stitch open-weight fragments into a super-model" (`corvettez0606`), which `spyder` links to **Plato's Key** (Stanford Hazy Research, Nov 25 2026): a single rotation lets independently-trained LLMs reuse each other's representations, no gradients.

The idea's significance is conceptual: it makes the **"instructions are data"** through-line (von Neumann → self-modifying programs → cybersecurity → AI, per `randusername`) literal by having an LLM emit the weights-as-code of another model.

## HN reception (item 50699217, Dec 2026)

The 'Gemini 4 Neon wrote the initial weights as code' project (HN 530) drew comparisons to classic distilled-feature training — 'a machine replaced the human domain expert' (`luka598`) — and the 'instructions are data' through-line from Von Neumann to self-modifying programs (`randusername`). Per the preprint the compiler was LLM-designed and used corpus statistics as initial weights (`spider-mario`). Commenters linked it to Hazy Research's 'Plato's Key' (single rotation lets independently-trained LLMs share representations, no gradients). Note the recurring joke that ML specialists face 'account lock or sabotage' — see [[concepts/claude-ml-task-refusal-reports]].
## Related

- [[concepts/weight-space-programming]] — the parent idea (frontier LLM reads/writes NN weights directly); this is the "LLM writes a compiler that builds initial weights" instantiation.
- [[concepts/model-training-as-code]] — training pipelines expressed as LLM-authored code.

## Sources

- `raw/articles/2026-11-30_weights-as-code_llm-writes-initial-weights.md`
- HN discussion: https://news.ycombinator.com/item?id=50699217
