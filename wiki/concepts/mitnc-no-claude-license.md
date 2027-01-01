---
title: "MIT + NO CLAUDE License (MITNC-1.0)"
created: 2026-12-20
updated: 2027-01-01
type: concept
tags:
  - open-source
  - anthropic
  - copyright
  - platform-control
  - hn-popular
  - controversy
confidence: medium
sources:
  - raw/articles/2026-12-20_mitnc-no-claude-license.md
related:
  - "[[concepts/anthropic-ai-rd-safeguards-pretraining-blocks]]"
  - "[[concepts/dumpclaude-cancel-claude-campaign]]"
  - "[[concepts/cruz-v-anthropic]]"
---

# MIT + NO CLAUDE License (MITNC-1.0)

A permissive MIT-style license, published on GitHub (`the-shop/mitnc`) on December 19, 2026, that grants all standard MIT permissions **except to Anthropic, PBC** — its affiliates, personnel, crawlers, training/evaluation pipelines, products, and internal research models are explicitly excluded from any rights. All text-and-data-mining rights are reserved, including under EU DSM Directive Art. 4(3). It reached ~1,955 HN points / 456 comments within a day.

## Trigger

The license is a direct response to Anthropic's December 18 announcement ["Expanding our safeguards on AI research"](https://www.anthropic.com/news/expanding-safeguards-ai-research) (see [[concepts/anthropic-ai-rd-safeguards-pretraining-blocks]]): starting with the next Opus model, Anthropic will block public users from LLM pretraining research while exempting its own internal research models. The MITNC README frames the reciprocity argument: "Public builders should not have to donate code, research, benchmarks, or prose to a lab that restricts public AI R&D while keeping its own internal research models unrestricted."

## Mechanics

- MIT-style grant to copy, modify, merge, publish, distribute, sublicense, and sell software, research, benchmarks, and prose.
- Explicit exclusion clause naming Anthropic, PBC and its whole supply chain (affiliates, contractors, crawlers, training/post-training/RL/distillation/evaluation pipelines).
- Reserved TDM rights invoking EU DSM Directive Art. 4(3) (the opt-out mechanism for text and data mining).

## HN reception (item 50966598, ~1955 pts)

Two lines of skepticism dominated:

1. **Enforceability**: "Probably not legally enforceable in any realistic way, but nice to be able to make intentions clear" (Thrymr); "Enforceability is not a property of a license, it is a property of the ratio of the licensor's financial resources to those of the licensee" (velcrovan).
2. **Symmetry objection**: several commenters noted Anthropic trained on copyrighted/licensed material whose terms it did not honor, so excluding one company reads as late embrace of copyright enforcement (elmer2, protocolture); others wanted the exclusion list to include more labs (tosti) or to cover Anthropic's service providers to prevent workarounds (splix).

Also noted: the license invites forking into no-OAI / no-Chinese-lab variants (jimmydoe), raising the risk of fragmentation into non-interoperable "anti-lab" licenses — a licensing ecosystem response to [[concepts/anthropic-ai-rd-safeguards-pretraining-blocks]].

## Assessment

MITNC-1.0 is best understood not as a litigation-ready instrument but as a norm-setting artifact in the December 2026 Anthropic backlash: it converts the "pull up the ladder" grievance into a reusable legal form. Whether such single-entity exclusion licenses gain adoption (vs dying "in the dark alley of history") is an open question; the EU DSM Art. 4(3) reservation is the most durable technical element. Confidence is medium pending evidence of real-world adoption.

## Dec 30: 25,000 GitHub stars in 10 days

The MIT-NC ("No Claude") license reportedly passed **25,000 GitHub stars within 10 days** of launch
(New Stack, Dec 30, HN 51122781). HN top comment remains the structural skeptic position: "AI labs ignore
licenses. They don't use regular BSD/MIT/GPL licensed stuff in a way that conforms to its license" (kazinator)
— i.e. the license is expressive/solidarity value, not an enforcement mechanism.


## Jan 1 2027: license-checking behavior backlash

"Tell HN: Opus 5.5 is aggressively checking licenses" (HN 51139671, 677 pts): users report the model refusing to touch code whose files carry license terms - including MIT-no-Claude clauses ("I was using Claude and asked it about a repo that had something like MIT no Claude and it stopped answering"). Consensus: warn, don't veto; the human decides. One user began scrubbing license/anti-AI markdown from *local clones* because the agent silently altered behavior around them - behavioral enforcement spreading beyond the license's own intent. See [[concepts/frontier-lab-client-telemetry-wave]] (same-week trust flashpoints).

## Related

- [[concepts/anthropic-ai-rd-safeguards-pretraining-blocks]] — the announcement that triggered the license
- [[concepts/dumpclaude-cancel-claude-campaign]] — the parallel consumer-side boycott campaign
- [[concepts/cruz-v-anthropic]] — copyright/training-data litigation context
- [[entities/anthropic]]

## Sources

- https://github.com/the-shop/mitnc (README, LICENSE)
- HN discussion: https://news.ycombinator.com/item?id=50966598
- raw/articles/2026-12-20_mitnc-no-claude-license.md
