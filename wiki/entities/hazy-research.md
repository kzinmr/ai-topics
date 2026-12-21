---
title: "Hazy Research"
created: 2026-12-06
updated: 2026-12-22
type: entity
tags:
  - research-lab
  - stanford
  - ai-research
  - llm-internals
  - open-source
aliases: ["Hazy", "hazyresearch"]
sources:
  - raw/articles/2026-12-06_hazyresearch_platos-key.md
  - https://hazyresearch.stanford.edu
  - https://cs.stanford.edu/people/chrismre/
related:
  - concepts/dspy
  - concepts/cross-llm-representation-transfer
  - concepts/mechanistic-interpretability
---

# Hazy Research

**Hazy Research** is the Stanford University research group led by **Christopher Ré** (professor of Computer Science, Stanford AI Lab / CRFM / Machine Learning Group), working on the next generation of AI systems at the intersection of AI systems, data management, and the empirical study of large language models. Publications and blog posts appear at [hazyresearch.stanford.edu](https://hazyresearch.stanford.edu).

## Leadership: Christopher Ré

Ré is a professor in the Stanford AI Lab, the Center for Research on Foundation Models (CRFM), and the Machine Learning Group. His stated lab goal is as much about people as papers: over a dozen group members have gone on to start their own professorships, and students and collaborators have co-founded numerous companies and investment firms with him. His students run the [MLSys Podcast](https://mlsys.stanford.edu).

Major project lines under his umbrella:

- **Declarative LM programming lineage** — Snorkel (weak supervision) → DSPy ([[concepts/dspy]], built with Omar Khattab and the Databricks/Optimizer lineage).
- **ThunderKittens & friends** — the lab's "opinionated take on building AI kernels": fast attention/GPU kernels on NVIDIA; **ParallelKittens** extends to multi-GPU, **HipKittens** ports the work to AMD. ThunderKittens 2.0 (Feb 2026) delivered even faster kernels.
- **Intelligence per Watt** — measuring AI/foundation-model efficiency, building on **Minions** (hybrid cloud + on-device collaboration) and **OpenJarvis** (Jon Saad-Falcon, Avanika Narayan et al.'s open local-AI stack; retrospective May 2026).
- **Evo & biological sequence models** — Evo (with Brian Hie and the Arc Institute) made the cover of *Science*; Evo 2 extends to all domains of life in *Nature*, building on Hyena/HyenaDNA.

## Research focus areas

- **LLM internals & factual recall** — how facts are stored and retrieved; the MLPs-as-Hebbian-memories line ("Stuffing MLPs Full of Facts", Dec 2025; "MLPs are Hebbian Memories", Jul 2026) and **dark memories** — facts stored but not spontaneously recallable.
- **Cross-model representation geometry** — the **Plato's Key** result (see below) testing the Platonic Representation Hypothesis functionally.
- **Decoding & generation** — Next-Concept Modeling: fast, parallel coarse-to-fine text generation (Oct 2026, with Azalia Mirhoseini's group).
- **Agentic systems theory** — "What Does Information Theory Say About Designing Agentic Systems?" (Dec 2025, with Scott Linderman, Dan Biderman).
- **Systems taste in AI engineering** — "Retire the Abstractions" (Aug 2026, Stuart Sul & Chris Ré).

## Notable work: Plato's Key (Nov 2026)

A rotation + single global scale, fit in closed form on fewer than 5,000 facts, lets one LLM use another LLM's hidden states — demonstrated on factual recall across 12 base LLMs (1.5B–27B, 8 families), with 99% accuracy retention under A→B→C chaining and donor keys unlocking "dark memories". Full write-up: [[concepts/cross-llm-representation-transfer]]. Authors: Vivien Cheng, Jerry Liu, Morris Yau, Yasa Baig, Stuart Sul, Chris Ré. Surfaced on Hacker News 2026-12-06 (HN 50780294).

## Notable people (current & recent)

- **Christopher Ré** — PI.
- **Jerry Liu** — PhD student; lead/co-author on Plato's Key and the MLP fact-storing series.
- **Stuart Sul** — ThunderKittens 2.0, Plato's Key, "Retire the Abstractions".
- **Jon Saad-Falcon** — Minions / OpenJarvis lead (co-advised with Azalia Mirhoseini).
- **Avanika Narayan** — Minions/OpenJarvis, agentic information theory.
- **Hermann Kumbong** — Next-Concept Modeling (co-advised with Mirhoseini).
- **Simran Arora** — ThunderKittens lineage (alumnus).
- **Omar Khattab** — alumnus; DSPy creator ([[concepts/dspy]]).
- **Roberto Garcia, Ronny Junkins, Owen Dugan** — MLP/Hebbian fact-storing series.

## Related

- [[concepts/mechanistic-interpretability]] — the interpretability framing of factual recall
- [[concepts/dspy]] — Stanford/Declarative-LM lineage (Snorkel → DSPy)
- [[concepts/cross-llm-representation-transfer]] — the Plato's Key result
- [[entities/omar-khattab]] — DSPy created by an alumnus of the group

## Sources

- [Hazy Research blog](https://hazyresearch.stanford.edu) — scraped 2026-12-22
- [Christopher Ré — Stanford](https://cs.stanford.edu/people/chrismre/) — scraped 2026-12-22
- [[raw/articles/2026-12-06_hazyresearch_platos-key]] — Plato's Key post
