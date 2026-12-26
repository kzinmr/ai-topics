# A Language Model Built by Hand — Geby Jaff / Vals AI (12/21/2026)

Source: https://www.vals.ai/research/hand-built-language-model
HN: https://news.ycombinator.com/item?id=51005287 (96 points, 38 comments, posted 2026-12-23)
Author: Geby Jaff, published under Vals Smith (Vals AI research), Engineering category, 12/21/2026.
Capture: primary server-rendered (Vals AI site). Confidence: high (direct primary).

## TL;DR

200 agents were asked to build a 100-million-parameter transformer **by hand, with no training**. In 73 hours they built a model ("Loch Ericht") that scored **1.54 bits per byte** on the last 5 MB of enwik8, added numbers up to 120 digits long, and solved **32 of 40** new word problems.

## Problem

Most language models are trained: weights optimized on lots of data via a loss function. No one chooses individual weights by hand — they are the result of the optimization procedure everyone calls "training." The goal here was to understand the limits of what an optimizer does, and what happens if you take it away. A team of agents had to construct a Transformer of up to 100M parameters — no gradients, no fitting to examples, no setting weights from statistics counted in text. PyTorch was not even installed.

Author expected a party trick. Prior art: **Tracr** from Google DeepMind compiles code into transformer weights; its authors wrote "we will likely never compile full-fledged language models." Three days later the author had a 1,024-layer network whose predictions for Wikipedia cost fewer bits per byte than 7-Zip's PPMd on the same text. It correctly added numbers up to 120 digits and solved 32/40 word problems constructed after the run ended.

## Rules

- All weights must be derivable and explainable. Python computation allowed. The first team could even write a compiler to turn a program into weights.
- Forbidden: gradient descent, least squares, any search for weights on the data; n-gram counts or word frequencies from any corpus; copying weights of a trained network; embedding benchmark problems or answers in the model.
- Allowed: prior knowledge about English and the world as justification for choosing weights; public practice problems and failure traces as info for redesigning a circuit by hand (without automating it).
- Inference: a fixed inference engine written by the author, byte-level tokenization, decoder-only transformer, ≤100M parameters including zeros.
- Scoring: submit a folder of source files to a closed scoring sandbox where weights are reconstructed and the model is run on test sets withheld from the agents. Only aggregate scores are posted; agents get that feedback throughout the run.

## Tasks

Reasoning about math (GSM8K, MATH-500) and programs (HumanEval, MBPP); 40 questions from each of 27 BIG-Bench Hard tasks; exact arithmetic up to 30 digits; 500 GSM-Symbolic questions as a separate check; enwik8 (Hutter Prize) byte-level prediction (goal: minimize bits/byte; uniform guess over 256 bytes = 8 bits/byte).

## Results

Run stopped at 73 hours. Best submitted enwik8 model, "Loch Ericht", scored 1.54 bits/byte on the final 5 MB of enwik8. The model processes data in chunks (up to 4,095 bytes + a beginning-of-text token = 4,096 tokens) with no memory across chunks. Compression comparators at matched chunking: DEFLATE, LZMA2, bzip2 ≈ 3.6 bits/byte each; PPMd via stdin per-chunk = 3.11 bits/byte. So the hand-built transformer beat conventional compressors on this text.

## Takeaway (author's own caveat)

"I wouldn't use this method to make a chatbot: for language, training wins by a lot, and this doesn't compete. It would have been ridiculous even two years ago to ask anyone to set 100 million parameters by hand." The result is a probe of what an optimizer contributes vs. what agent prior-knowledge + hand-designed circuits can achieve without training.
