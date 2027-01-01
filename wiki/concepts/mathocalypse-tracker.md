---
title: "Mathocalypse Tracker"
created: 2026-12-18
updated: 2027-01-01
type: concept
tags:
  - mathematics
  - ai-in-science
  - ai-discovery
  - formal-verification
  - forecasting
confidence: medium
sources:
  - raw/articles/2026-12-18_defensesindepth.bio_mathocalypse-tracker--0e7dd37f.md
  - raw/newsletters/2026-12-31-the-time-you-didn-t-hear--body.md
---

# Mathocalypse Tracker

The **Mathocalypse Tracker** (defensesindepth.bio/mathocalypse-tracker, HN 50945279, 171 pts, posted 2026-12-18) is a live-updating scoreboard of the **100 most-studied open mathematics problems as of January 2026**, recording which have been solved during 2026 — the empirical instrument behind the "quantifying the mathocalypse" debate that followed the Alpöge–Claude and AlphaProof-style results.

## Methodology

- **Ranking**: problems ranked by count of 1996–2025 zbMATH papers mentioning them in title/abstract, with recent papers weighted higher (half weight per decade of age). Four unnamed problems (e.g. resolution of singularities) were added by having an AI model read candidate paper abstracts — practical only over a fixed window.
- **"Solved" definition**: a public proof, disproof, or other resolution, dated to the first public release. Announcements without a public proof are shown with a dashed outline and **not counted** — the same "verification, not generation" standard the wiki applies to the Alpöge claims.
- **Attribution taxonomy** (the page's most-discussed feature):
  - *AI* — a model found the proof without a person steering the mathematics;
  - *Human + AI* — people directed the work, a model contributed a substantive part;
  - *Human* — no AI contribution to the mathematics.
  Boundaries are fuzzy; each entry follows what the authors themselves report. A diagonally split square marks two independent proofs. Proofs are also typed as written (manuscript) vs formal (machine-checked).

## Why it matters

- It turns the "is AI actually collapsing open problems?" argument from vibes into a counted series, with per-problem attribution — the natural follow-up to [[events/2026-11-20-alpoge-riemann-hypothesis-claude]] and the Dec-17 announcement of [[concepts/claude-conjectures-anthropic|Claude Conjectures]].
- HN discussion captured both poles: optimism that the real explosion comes when frontier models are broadly released and thousands of researchers swarm the list (jrflo); suspicion that labs keep the best capability internal — one commenter asserted Anthropic has "filed patents on the most commercially promising findings" of the conjectures program, immediately challenged for a source and left unverified (**rumor, low confidence**). Others counter that for math the labs treat it as "an evaluation benchmark," not a patent farm.

## Related Pages

- [[concepts/claude-conjectures-anthropic]] — same-week Anthropic discovery-generation announcement
- [[concepts/ai-mathematics-theorem-proving]] — the broader AI-theorem-proving landscape
- [[events/2026-11-20-alpoge-riemann-hypothesis-claude]] — the flagship contested claim this tracker's standards would apply to
- [[concepts/physical-superintelligence-aaronson-ambainis]] — internal-model proof of a 2008 TCS conjecture

## Sources

- Raw: `raw/articles/2026-12-18_defensesindepth.bio_mathocalypse-tracker--0e7dd37f.md` (fetched 2026-12-18)
- HN: https://news.ycombinator.com/item?id=50945279 (171 pts)
- Dec 2026 media context (cited in Dean Ball's year-end essay, Dec 31): Quanta Magazine, "The AI Avalanche Continues to Sweep Over Math" (Dec 11, 2026, quantamagazine.org); Washington Post, "the year that AI broke mathematics" (Dec 29, 2026); Hexagon preprint arXiv:2612.11685; OpenAI "Preserving human understanding"; Anthropic "building a C compiler" and "automated alignment researchers" posts. Raw: `raw/newsletters/2026-12-31-the-time-you-didn-t-hear--body.md`
