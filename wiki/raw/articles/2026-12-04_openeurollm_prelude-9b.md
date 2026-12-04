---
title: "Prelude 9B: the first open model from OpenEuroLLM"
source: https://openeurollm.eu/blog/prelude-announcement
author: OpenEuroLLM consortium
published: 2026-12-03
fetched: 2026-12-04
type: article
sha256: 8252f6803e0772708400169585cda7faf47ffe415f9b93c45554ce934eb91fdf
---

Prelude 9B: the first open model from OpenEuroLLM

We're proud to announce Prelude 9B, the first official model from the OpenEuroLLM consortium: a dense, text-only base model and the opening note of a new model family.

Fully open, end to end. This release includes the base model, pre-anneal and post-anneal checkpoints (instruct pending), intermediate checkpoints, the training data, the training configuration and code, W&B training logs, and evaluation results — all under Apache 2.0.

Built on Leonardo. Prelude closely follows the Qwen 3 architecture (36 layers, dense decoder-only, untied embeddings, RoPE, WSD). It was trained on the European supercomputer Leonardo (CINECA) with 1,024 GPUs on approximately 10 trillion tokens, with a 256k SentencePiece BPE tokenizer we trained ourselves for European languages (a 128k variant is also available). It was trained with a context length of 4K which was extended to support 256k tokens.

A European data mix. The training data spans 35 languages with a strong European flavour, drawn from DCLM, Nemotron-CC, FinePDFs, HPLT 3.0, MultiSynt/MT, Starcoder, Olmo-mix, MegaMath and FineMath. The top-level mix is 80% English, math and code.

## HN discussion highlights (item 50749376, 914pts, 234c)

[maxloh] Always glad to see another fully open source LLM. This release includes the base model, pre-anneal and post-anneal checkpoints (instruct pending), intermediate checkpoints, the training data, the training configuration and code, W&B training logs, and evaluation results — all under Apache 2.0.
[drtz] My first thought was "I hate that 'open weights' has somehow become 'open source' in the press". Prelude 9B model is truly open, end-to-end, though! We need so much more of this.
[riedel] One needs to wait for the post-training, instruction or even aligned versions. I am fearing they too much focussed on the European multilingual part in pre-training, ignoring trends to put instruction, reasoning and tool use also already into pretraining.
[dofm] A small open LLM that is competent in every European language would be a huge deal. Europe has 24 official languages; once you consider dialects you're possibly into the hundreds.
[InvisibleUp] I appreciate that I can look at the data used for this and be confident it's clear of any legal landmines. Really puts a damper on the whole "theft" argument.
[hencq] I would love to see the equivalent of the Linux kernel emerge for LLMs: a fully open source LLM that gets contributions to make it world class.
[Loquebantur] The training data is arguably the most important point: it's not just some old scrape of Wikipedia. LLMs merely compress the data they're fed. Garbage in, garbage out.
[teaearlgraycold] We need a Wikipedia-style training data corpus for an open LLM. A web UI that lets you quickly pull up parts of the corpus so you can see why a model behaves a certain way.
[anonymousDan] We need an equivalent of GPL for the data. If you train on it, you need to open source your model. Otherwise closed labs will just take the data and augment it with proprietary data.
[nl] This is what Olmo did up to 32B and what Marin is doing now up to 500B. https://allenai.org/olmo https://github.com/marin-community/marin
