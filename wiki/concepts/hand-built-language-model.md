---
title: "A Language Model Built by Hand (Loch Ericht)"
created: 2026-12-26
updated: 2026-12-26
type: concept
tags:
  - model
  - training
  - transformer
  - reasoning
  - model-architecture
  - inference
sources:
  - raw/articles/2026-12-23_vals-ai_a-language-model-built-by-hand.md
  - https://www.vals.ai/research/hand-built-language-model
  - https://news.ycombinator.com/item?id=51005287
confidence: medium
---

# A Language Model Built by Hand (Loch Ericht)

**A Language Model Built by Hand** is a Vals AI research experiment (Geby Jaff, 21 Dec 2026) in which a team of agents was asked to construct a ≤100M-parameter decoder-only transformer **entirely by hand — with no training at all**: no gradient descent, no fitting to examples, no weights set from corpus statistics. In 73 hours the agents produced a model ("**Loch Ericht**") that compressed the last 5 MB of enwik8 at **1.54 bits/byte** (better than 7-Zip's PPMd on the same text), added numbers up to 120 digits, and solved **32/40** word problems written after the run ended.

## Why it matters

It is a direct probe of **what the optimizer contributes** to a language model. If you remove the loss function and let agents set every weight from prior knowledge plus hand-designed circuits, how capable is the result? The author's own answer: real — "it would have been ridiculous even two years ago to ask anyone to set 100 million parameters by hand" — but not competitive with training for language. The relevant predecessor is Google DeepMind's **Tracr** (compiles code into transformer weights), whose authors predicted "we will likely never compile full-fledged language models."

## Rules

- All weights derivable and explainable; Python computation allowed; a team may even write a compiler turning a program into weights.
- **Forbidden:** gradient descent, least squares, any search for weights on the data; n-gram/word-frequency statistics from a corpus; copying weights of a trained network; embedding benchmark problems or answers.
- **Allowed:** prior knowledge about English/the world as justification for weights; public practice problems and failure traces to redesign a circuit by hand (without automating it).
- Inference: a fixed engine with byte-level tokenization, decoder-only transformer, ≤100M parameters including zeros. Scoring in a closed sandbox reconstructs weights from submitted source and runs withheld test sets; only aggregate scores feed back to agents.

## Tasks & results

Math (GSM8K, MATH-500), programs (HumanEval, MBPP), 40 questions from each of 27 BIG-Bench Hard tasks, exact arithmetic to 30 digits, 500 GSM-Symbolic questions, and enwik8 byte prediction. Best enwik8 submission scored **1.54 bits/byte** on the final 5 MB. The model is chunked (≤4,095 bytes + BoT = 4,096 tokens) with no cross-chunk memory; at matched chunking DEFLATE/LZMA2/bzip2 reach ≈3.6 bits/byte and per-chunk PPMd 3.11 — so the hand-built transformer beat conventional compressors on this text.

## Author's caveat

"I wouldn't use this method to make a chatbot: for language, training wins by a lot, and this doesn't compete." The result is best read as an **existence proof about hand-designed circuits + agent prior knowledge**, and a boundary case for [[concepts/just-large-models]] and [[concepts/recursive-self-improvement]] (agents building a model without a training loop), rather than a threat to gradient-trained LLMs. Vendor/author-reported numbers from a single self-run experiment; treat specifics as one study's measurements.
