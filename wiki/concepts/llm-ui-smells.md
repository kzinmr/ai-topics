---
title: "LLM UI Smells"
created: 2026-12-07
updated: 2026-12-07
type: concept
tags:
  - ai-slop
  - vibe-coding
  - content-quality
  - ai-transparency
  - epistemology
sources:
  - raw/articles/2026-12-07_gist_llm-ui-smells.md
  - raw/articles/simonwillison.net--2026-dec-7-llm-ui-smells--3f81e16f.md
  - https://news.ycombinator.com/item?id=50783703
confidence: medium
---

# LLM UI Smells

**LLM UI smells** are the recognizable visual/tell-tale patterns that appear in front-end interfaces generated (or heavily styled) by LLMs — the UI-design analogue of [[concepts/llm-voice|LLM Voice]] in prose. The term was popularized by a gist from **Taylor Finley** ("LLM UI Smells and How to Avoid Them") that hit #2 on Hacker News on December 6, 2026 (~980 points), amplified the next day by Simon Willison, who added his own catalogue. Like text-voice tells ("worth naming", "No X, no Y"), the point is *legibility of authorship*: once you can spot them, LLM-generated interfaces become unmistakable.

## Catalogue of named smells

From Finley's gist and Willison's additions:

- **Monospace "eyebrows" & tactical furniture** — ALL-CAPS mono sub-headings pinned above sections; decorative badges/labels with no informational role.
- **"Fingernail" cards & card inception** — cards with a colored curved top border, and cards nested inside cards.
- **Context leakage in copy** — the model narrating implementation facts it happened to know, e.g. stamping "All files processed locally in your browser" onto any tool that merely uses `<input type="file">` (a copy-level analogue of over-confident claims; cf. [[concepts/ai-slop]]).
- Other recurring tells in the gist: gradient-heavy hero sections, uniform 3-card feature grids, italic serif pull-quotes, emoji-prefixed list items, rounded-everything buttons with glow shadows, and identical card padding everywhere (full list in the raw capture).

## Why it matters

- **Authorship signaling**: Willison frames it as the same epistemic problem as prose tells — by the time a reader needs a detector, trust is already gone (Fowler's LLM-Voice argument, transposed to pixels).
- **Vibe-coding quality signal**: the smells are a cheap proxy for unreviewed AI-generated front-ends in [[concepts/vibe-coding|vibe-coded]] products; they cluster with "looks built, wasn't designed."
- **Design-system erosion**: the tells are mode-collapse toward the modal training distribution of popular dashboards — the visual cousin of [[concepts/model-collapse-of-viewpoints|model collapse]].
- **Actionable avoidance**: Finley's gist is written as a *do-not-do* checklist for prompting — usable as negative constraints in design prompts or lints in code review of agent-written UIs.

## Caveats

Attribution of individual tells to "LLM-ness" is folklore-level, not measured: humans copy the same trends, and LLMs copy humans copying each other. Confidence is medium — the value is as a shared vocabulary for reviewing AI-generated UI, not as a detector.

## Related Pages

- [[concepts/llm-voice]] — the prose-side original (Martin Fowler's bliki term)
- [[concepts/ai-slop]] — the umbrella concept
- [[concepts/vibe-coding]] — the workflow that produces these interfaces
- [[concepts/model-collapse-of-viewpoints]] — distributional homogenization mechanism
- [[concepts/epistemic-transparency]] — reader-side detection practices
