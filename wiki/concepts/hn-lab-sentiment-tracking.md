---
title: "HN lab and model sentiment tracking (Adrian Krebs)"
type: concept
created: 2026-12-24
updated: 2026-12-24
tags: [hacker-news, decision-model, ai-industry, public-perception]
confidence: medium
related:
  - "[[concepts/guardrail-fatigue-dec-2026]]"
  - "[[concepts/anthropic-consumer-defection-wave-dec-2026]]"
  - "[[concepts/anti-llm-sentiment-hobby-programming]]"
  - "[[concepts/agent-identity-and-reputation]]"
sources:
  - raw/articles/2026-12-24_adriankrebs_hn-lab-model-sentiment-tracker.md
  - https://www.adriankrebs.ch/hn-lab-sentiment/
  - https://news.ycombinator.com/item?id=51026332
---

# HN lab and model sentiment tracking (Adrian Krebs)

Adrian Krebs's **HN Lab & Model Sentiment** tracker (Show HN, **452 points / 206 comments**, item 51026332, Dec 23 2026) is the first widely-seen attempt to turn Hacker News commentary about AI labs and their models into a time series. It matters less for its numbers than for being the only instrument in the December 2026 trust debate that produces a *measurement* rather than a thread count.

## Method

- Classification runs on **Jev**, the decision model (multiple-choice classifier, not a generative model) — the same classifier family used for the condescension Elo work on [[concepts/claude/opus-5-6]].
- Author validation: **Jev agreed with Krebs's own labels on 92% of ~100 hand-labelled comments**.
- Dimensions tracked: net sentiment per **lab** and per **model**, plus mention volume, with period filters.

## The findings the thread converged on

| Finding | Evidence / comment |
|---|---|
| **Anthropic's favour dropped** | `zabriel_goss`: "Not surprised to see Anthropic's drop in favor." |
| **Google is comparatively stable** | Same comment — surprised given Gemini's own controversies; `tekacs` attributes the buffer to Google-the-company rather than Google's AI |
| **Labs negative, models positive** | `ac29`: "net sentiment on labs is almost universally negative while net sentiment on models is almost universally positive" — the sharpest single observation on the thread |
| **DeepSeek is the only positively-rated lab** | `mikeayles`, `Ritewut`: "frontier labs are enshittifying and advocating for harmful legislation, so most talk about DeepSeek is in a positive light framing them as a champion for open models. It's less about how good they are and how bad everything else is." |
| **Mistral neutral-to-positive, xAI bottom-adjacent** | `Ritewut` |
| **Mentions have fallen since 2023 for all but DeepSeek** | `vinibarbosa` — "Are we talking less about AI? My personal impression was that we were talking more about it." |
| **The subject shifted from models to executives** | `nancyminusone`: "we're talking less about the AI itself and more about the various dickheads that are running them." `stevage`: model-specific discussion collapsed to "this one is better at x, but I still prefer y". |

The labs-negative / models-positive split and the mentions-decline are two halves of the same reading: **HN's product evaluation has decoupled from its vendor evaluation**, and the volume of model-quality discussion has shrunk while vendor-quality discussion expanded. That is the sentiment signature of a commoditising market with a legitimacy problem.

## Methodological objections on record

- **Judge bias.** `BrokenCogs`: "Maybe OP used Gemini to make this sentiment score and that's why Google looks so favourable." Not a serious objection against a Jev-based pipeline with 92% human agreement, but the right question to ask of any LLM-judged sentiment series — see [[concepts/ai-sycophancy]].
- **Entity disambiguation.** `mikeayles` and `astro1234`: how is "Google the company" separated from "Google's AI"? `astro1234` also caught a real coverage bug — the tracker showed Llama 4's bad reception but nothing for the better-received Spark and Glimmer successors; `hubraumhugo` fixed it same-day ("good point, fixed and updated!").
- **UI/coverage.** `random_cat_8745` found the 12-week filter silently auto-selecting only OpenAI/Anthropic/Google.
- **Sample is HN.** The tracker measures the sentiment of one demographic — professional developers and a large pseudonymous layer — which during this period is *not* the revenue base (see the counter-signals in [[concepts/anthropic-consumer-defection-wave-dec-2026]]: non-programmer usage rising, enthusiast base never the revenue core). A lab can lose this chart and grow.

## Why keep a page for a dashboard

Because it supplies the missing denominator for every "trust collapse" claim in the December cycle, including this wiki's own. Thread volume measures *salience*; the tracker at least attempts *level* and *direction*, with a published agreement rate against human labels and a fixable-coverage history. When reading any December 2026 narrative about Anthropic's reputation, the correct check is whether the claim survives the labs-negative/models-positive split: if a grievance is about behaviour (retention, structured-output billing, pretraining filters, refusals) it lands on the lab line; if it is about capability it lands on the model line, and the two are diverging.

## Related Pages

- [[concepts/guardrail-fatigue-dec-2026]] — the grievance structure the tracker is now measuring
- [[concepts/anthropic-consumer-defection-wave-dec-2026]] — behavioural counterpart
- [[concepts/anti-llm-sentiment-hobby-programming]] — sentiment in adjacent communities
- [[concepts/ai-sycophancy]] — limits of judge-scored series
