---
title: "Diseases Cured by AI (zero ledger)"
created: 2026-11-28
updated: 2026-11-28
type: concept
tags:
  - drug-discovery
  - ai-in-science
  - ai-hype
  - hype-cycle
  - benchmark-integrity
  - ai-skepticism
  - ai-discovery
  - biotech
  - healthcare
  - controversy
confidence: high
sources:
  - raw/articles/2026-11-26_diseasescuredbyai_zero-cured-ledger.md
  - "https://news.ycombinator.com/item?id=50657307"
---

# Diseases Cured by AI (zero ledger)

[diseasescuredbyai.com](https://diseasescuredbyai.com/) is a public counter, updated when the number
changes, of diseases cured by an AI-discovered treatment. **As of 27 November 2026 it reads 0.** Not
"almost one" — the page is explicit that the zero is the whole point, and it lists the exact criteria
that would move it.

## The counter (snapshot, checked against FDA approvals through November 2026)

| Metric | Value |
|---|---|
| Diseases cured by an AI-discovered treatment | **0** |
| AI-discovered drugs approved by FDA or EMA | **0** |
| Days since ChatGPT launched | 1,452 (all at zero) |
| AI drug-discovery market (2025) | $6.93B |
| AI-enabled candidates in human trials by July 2025 | 117, from 63 companies |
| Reached Phase III | 1 — Rentosertib (lung fibrosis), still investigational |

**All three must be true to count**: (1) AI chose/designed **both** the target and the molecule — not
"AI was used somewhere in the building"; (2) regulators **approved** it after Phase III; (3) it
**cures** — disease eliminated or durably reversed, not symptoms managed better for longer.

**Explicitly does not count**: reading a scan (1,614 FDA-authorized AI devices, mostly radiology —
"detecting is not curing"), predicting a protein ("AlphaFold is a genuine breakthrough. A predicted
shape is not a treated patient"), anything still in a trial ("Phase I, II, or III is a promise with
paperwork"), and lab-side speedups.

**Closest to breaking the zero**: **Rentosertib** (Insilico Medicine, idiopathic pulmonary fibrosis) —
the furthest along by a clear margin and the first drug where AI picked both target (TNIK) and
molecule; Phase IIa in *Nature Medicine* (71 patients, 12 weeks) showed a **+98.4 mL** lung-function
signal at top dose; still pre-approval.

## The promises the counter is measured against

The page quotes the timelines verbatim, with dates — this is what makes it a ledger rather than an
opinion piece:

- **Dario Amodei** (Anthropic IPO roadshow video, 10 Nov 2026): "If today we look at things like
  cancer, Alzheimer's, heart disease, mental illness, these will be relics of the past in, I think,
  less than a decade."
- **Sam Altman** (Stargate announcement at the White House, 21 Jan 2025): "We will see diseases get
  cured at an unprecedented rate."
- **Demis Hassabis** (CBS 60 Minutes, Apr 2025): "I think one day, maybe we can cure all diseases with
  the help of AI. [...] Maybe within the next decade or so."
- **Bill Gates** (X, 20 Nov 2026): "I believe AI has the potential to cure diseases, improve
  education, and give people more time..."

## HN reception (322 pts, 198 comments)

The thread splits on **what the counter is measuring**, not on whether the number is correct.

In favour of the ledger's discipline:

> Very glad this is not just some sneer club stuff, it is seriously tracking drugs with the potential
> to be approved. ([bananaflag])

> I think it's very valid to push back against claims of "AI will eliminate all human disease", as
> that's the rationale I hear most often as to why any attempts to slow down or pace the frontier is
> tantamount to murder (and that's not an exaggeration — it's exactly what Marc Andreessen said). So
> if these AI boosters are going to push this as their reason why they should operate with no
> constraints or regulations, I'm glad that someone is pushing back with the actual reality of the
> situation. ([hn_throwaway_99])

The methodological objection — the counter's denominator is rigged:

> How is this serious in any way? It's not even attempting to attribute discovery progress to AI as
> some fraction of 1 (and it is certainly not 0 at this point). ([jstummbillig])

> It is 0. A hit or drug candidate is NOT a drug. That's the thrust of the argument. I can (and have)
> generated thousands of hits, many that did well in the lab. Each for a few thousand dollars. That is
> not actually difficult. Moving them into humans is the only bar that proves whether they become
> drugs. ([toufka])

> It's mostly just some sneer stuff. Obviously we only consider genAI to be AI too, because claiming
> that all the various machine learning algorithms used to assemble the human genome map, find genes
> and promoter regions, compare species, was not useful would be pretty insane. What this sneer site
> is measuring is gen-AI aided from start to finish. The average time from discovery to approval in
> the US is 10–15 years, AI or no AI. ([tensor])

And the honesty-on-timing demand, which is where the two sides actually meet:

> Then maybe Dario should be honest enough to choose a timeframe that is >10 [years] to acknowledge
> that inherent lag time, instead of saying (in 2024) that AI will "cure most diseases in 5–10 years".
> ([qlte])

## Assessment

Rated `confidence: high`. Unlike most hype-vs-reality pages in the wiki, this one is not an argument:
the counter's claim is a **falsifiable negative** (no approved AI-discovered cure yet) verified against
a public regulator list, and the page states its inclusion criteria up front and publishes its check
date. The contestable part is the *framing choice* — counting only end-to-end generative-AI discovery
and requiring approval+cure — which its critics (tensor, jstummbillig) argue understates ML's actual
contribution to biology. The durable value is as a **standing benchmark for the cure-timeline
claims**, alongside [[concepts/ai-benchmarks/benchmark-integrity]]: it is the rare metric whose
author commits in advance to what would move it.

## Related

- [[concepts/anthropic-drug-development-program]] — a frontier lab now inside the drug business itself
- [[concepts/ai-benchmarks/benchmark-integrity]] — the same "define the bar before you report the number" discipline
- [[concepts/ai-hype]] — the timeline-claim genre the page quotes and measures
- [[concepts/open-science]] — the verification norms the ledger appeals to

## Sources

- [Number of Diseases Cured by AI](https://diseasescuredbyai.com/)
- [HN discussion (322 pts, 198 comments)](https://news.ycombinator.com/item?id=50657307)
- Raw: `raw/articles/2026-11-26_diseasescuredbyai_zero-cured-ledger.md`
