---
title: "Decisions API overview (Gemini platform, Google Cloud)"
source: https://docs.cloud.google.com/gemini/platform/models/capabilities/decisions
type: article
date: 2026-12-16
ingested: 2026-12-16
---

# Decisions API overview — Gemini platform (Google Cloud)

Official Google Cloud documentation for the **Decisions API** on the **Gemini platform** (Vertex /
Gemini Enterprise / Agent Platform surface, distinct from the consumer AI Studio + Gemini API line).

## What it is

> *"a stateless single-pass interface for evaluating yes-or-no, multiple-choice, and rubric-scored
> questions with calibrated probabilities."*

In other words, the Decisions API is the Google Cloud production deployment path for
**frontier decision models** — the class of model that Google formalized with **Gemini Decision 2**
(see `concepts/gemini/gemini-decision-2.md`). Rather than free-form generation, it answers
classification-style questions (binary, multiple-choice, rubric-scored) and returns **calibrated
probabilities**, which is what makes it usable as a cheap routing / gating / scoring primitive inside
an agent harness.

## Why it surfaced (X scan 2026-12-16)

@_philschmid (Philipp Schmid, Google DeepMind AI DevRel) pushed the Cloud availability of the Decisions
API in two replies (*"In Cloud now"* / *"Now supported"*), the same day he amplified the
**Gemini Decision 2** launch blog. Together the posts mark the move of the decision-model capability
from AI Studio / Gemini API into the **Google Cloud** documentation surface:
`docs.cloud.google.com/gemini/platform/models/capabilities/decisions`.

## Related

- `concepts/gemini/gemini-decision-2.md` — the frontier decision model itself.
- `concepts/decision-model-playbook.md` — the decision-model design pattern.
