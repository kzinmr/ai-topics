---
title: "Workday — Jev as autocomplete for actions"
type: entity
created: 2026-11-29
updated: 2026-11-29
tags:
  - company
  - enterprise-ai
  - system-one
  - model-routing
confidence: medium
sources:
  - raw/articles/youtube.com--watch-2026-nov-28-ai-engineer-autocomplete-for-actions-system-one--5hhlNHRV.md
---

# Workday

Enterprise HR and finance SaaS vendor. In this wiki it appears as a **System One / decision-model
deployment case** via Scott Roberts's AI Engineer talk (2026-11-28), "Autocomplete for Actions: System One
from the UI to the DB."

> **Confidence note**: single-source (one 12-minute conference talk by one Workday engineer). Scale figures
> are vendor-reported; the framing is exploratory ("how we're experimenting"), not a shipped-product
> announcement.

## Scale context

Roberts cites **11,000+ customer organizations** using Workday tools. He partitions the workload into two
categories that map directly onto the System-1/System-2 distinction:

1. **Quick actions** — "I want to see my pay. I want to ask for a day off."
2. **Deep analysis** — "dive into a ton of data, weed through it, figure out what's going on."

## The agentic-loop critique

Workday is wrapping agentic workflows around both categories, and Roberts's core complaint is about the
vanilla loop (user request → decide → run tools → judge → repeat): **every hop is an LLM call**, which is
both *too much* and *the wrong tool*:

- **Too much intelligence** — each step pays for slow, deliberate, expensive System-2 thought.
- **Wrong tool** — "LLMs are a hammer looking for a nail." What those steps need is "fast, smart, easy to
  use, generalized, and very, very cheap."

His reduction of the decision model to product terms: from a code perspective a
[[concepts/system-one-models|Jev]]-like model is **"really just a conditional — if this happens, this
should happen"**, and the engineering work is choosing *which* conditionals are worth exploring. Hence the
title: **autocomplete for actions**, applied "from the UI to the DB."

## Why this case matters for the category

Most System-One evidence in this wiki is benchmark or clone-replication evidence. Workday's is the
*volume* argument: at 11k orgs, the binding constraint on agentic HR/finance workflows is **per-step
latency and unit cost across millions of routine actions**, which is where a purpose-built single-pass
decision model beats a prefill trick wrapped in bespoke serving code (see the "no moat" debate in
[[concepts/system-one-models#The skeptic's counter: this is one LLM trick, not a moat]]). Paired with the
same-talk [[entities/zoominfo]] case (judging), the two talks give the category its clearest production
before/after: **decision models for the loop's own steps, decision models for verifying the loop.**

## Related

- [[concepts/system-one-models]] — the model class; see the Workday section
- [[entities/zoominfo]] — the sibling AI Engineer deployment (judging)
- [[concepts/model-routing]] — routing decisions to cheaper models
- [[entities/ai-engineer-youtube]] — the AI Engineer channel hosting both talks

## Sources

- Autocomplete for Actions: System One from the UI to the DB — Scott Roberts, Workday (AI Engineer, 2026-11-28): https://www.youtube.com/watch?v=5hhlNHRVxB4
