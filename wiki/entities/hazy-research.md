---
title: "Hazy Research"
created: 2026-12-06
updated: 2026-12-06
type: entity
tags:
  - research-lab
  - stanford
  - ai-research
  - llm-internals
  - open-source
sources:
  - raw/articles/2026-12-06_hazyresearch_platos-key.md
---

# Hazy Research

## Overview

Hazy Research is the Stanford research group led by **Christopher Ré** (professor of Computer Science), focused on the intersection of AI systems, data management, and the empirical study of large language models — published at hazyresearch.stanford.edu.

## Focus areas

- LLM internals and interpretability (e.g. how factual recall is stored and retrieved; "dark memories" — facts stored but not spontaneously recallable)
- Programming-model and systems approaches to LLM applications — the lineage of Snorkel and declarative LM programming ([[concepts/dspy]])
- Cross-model representation geometry

## Notable work

- **"Plato's Key"** (2026-11-25; HN 50780294): a rotation + single global scale, fit in closed form, lets one LLM use another LLM's hidden states — demonstrated on factual recall across 12 base LLMs (1.5B–27B, 8 families). See [[concepts/cross-llm-representation-transfer]]. Authors: Vivien Cheng, Jerry Liu, Morris Yau, Chris Ré.

## Related

- [[concepts/mechanistic-interpretability]]
- [[concepts/dspy]] — related Stanford/Declarative-LM lineage (Snorkel → DSPy, Omar Khattab)
- [[concepts/cross-llm-representation-transfer]] — the Plato's Key result
