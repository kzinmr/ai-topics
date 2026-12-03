---
title: "Amazon Ergo — Interconnects Podcast #21 reaction"
type: concept
created: 2026-12-03
updated: 2026-12-03
tags: [open-weight, model-economics, us-china-ai-race, podcast]
sources: ["raw/newsletters/2026-12-02-podcast-21-amazon-s-ergo-open-model-us-china-gap-check-in-escalating-geopolitics.md"]
related: ["[[concepts/amazon-ergo]]", "[[entities/nathan-lambert]]", "[[concepts/open-weight-vs-closed-llm-gap]]"]
---

# Amazon Ergo — Interconnects Podcast #21 reaction

Nathan Lambert's ([[entities/nathan-lambert]]) Interconnects Podcast #21 (Dec 2, 2026, 50:30, monthly reaction format with **Florian Brand**) covering [[concepts/amazon-ergo]]: "Amazon's Ergo Open Model, US-China Gap Check-In, Escalating Geopolitics, and 2027 RSI Predictions."

## Segment map (from the episode's own timestamps)

| Time | Segment |
|------|---------|
| 00:00 | Amazon Ergo and American open-weights |
| 09:56 | Jensen's blip and the remote access loophole |
| 13:02 | Forecasting the US open-closed model gap |
| 19:00 | Should US data companies sell to China? |
| 27:24 | Frontier evals, PostTrainBench, and RSI limits |

## Ergo positioning (Artificial Analysis v5)

Lambert's numbers: Ergo scores **~38 on Artificial Analysis v5** — above **Inkling 2 Small** (Thinking Machines, Nov 5 2026, previously the top US open model, "GLM 5.3 level"), below **Kimi K3.1 Pro** (low 40s, and a much bigger model), above **GLM 5.3** (low 30s). "This is the best a US open-weight model has been in a while." Fairly standard architecture, ~**1 trillion parameters**.

Lambert's framing: NVIDIA is *trying to commoditize open models*, and Amazon — with its own chips — is doing the same; "It's just shocking when the system is working a bit." The Amazon CEO said on the earnings call that customers want a good open model and worry about long-term China dependency, yet "this model totally came out of nowhere."

## The six-month gap claim (the episode's headline finding)

Against the previous closed frontier model (**GPT-5.5**, released ~June 2026), Ergo is **six months behind** — "six months is closer than usual for US models." Per the Interconnects dashboard's best-closed vs best-US vs best-China plot, **Chinese open-weights have been running 4–6 months behind closed, US open-weights 8–9 months**. With Ergo, "this is **the first time that an American open-weight model is ballpark for the time behind that the Chinese open-weight models have been**." Lambert: "this could be a very big change" — potentially the point where the US open-model ecosystem finally "got their act together."

Default forecast going forward: closed frontier stays ~6 months ahead of best US open, and best Chinese open flips to a month or two behind. Expects OpenAI/Anthropic/Gemini in tight three-way competition with at least two pushing the frontier at any time (currently names Anthropic and Gemini, OpenAI not ruled out).

## License split across the open-model ecosystem

Lambert maps a philosophical split on both sides of the Pacific:

- **Truly-open licenses (MIT / OpenMDW / Apache)**: NVIDIA Nemotron, Thinking Machines (Inkling 2 Small/Mini, "very good licenses, very compelling performance", own clean post-training pipeline, Inkling 2 Mini cheap enough for a free tier on Tinker), Reflection AI (Apache, with Beam).
- **Revenue-share licenses (hyperscale)**: Amazon (Ergo), Meta Muse — on the US side.
- **China shifting to revenue share**: Kimi and Zhipu; **DeepSeek is the exception** ("Isn't DeepSeek not revenue share yet?" — "the exceptions prove the rule").

On Ergo's revenue-share clause specifically: if the funnel is in-AWS, it's "a defensive gate" to route open-model users through Amazon's front door rather than being undercut by **Baseten/Fireworks** on open-weight serving — different in kind from Meta (cloud business complicates everything) and from Kimi/Zhipu (revenue-share as existential funding for the next models). "The business case is so muddled." Open question he wants lab intel on: whether the revenue-share model actually works for them, i.e. transient or lasting.

## NVIDIA Nemotron 4 Super pre-announcement

At NVIDIA GTC (days before recording), NVIDIA **pre-announced Nemotron 4 Super for Q1 2027**: "Nobody wants their foundation model to be pre-announced because the pressure is really on, but that's the world we live in." Lambert is "cautiously very optimistic."

## Pacing / safety read (transcript detail)

On the labs' "pacing" framing: what they ship is resource-to-safety contributions plus fixing known failures — he quotes Anthropic's *Pacing the Frontier* letter v2 ("clean all of our RL environments for two weeks before we train on them") and responds: "Isn't this just capabilities work? This is just how you make your model better… I guess you could call this pacing the frontier, but it also helps with your long-term alignment strategy." He does not think current-model mitigations address longest-term alignment risk, but does think mega-lawsuit liability is driving real fixes.

Brand's internal-vs-public usage observation: lab blog posts on internal agent usage track public releases almost exactly (OpenAI's internal usage picked up at GPT-5.5), so "there doesn't seem to be a big lag between the internal and the public model" — be cautious assessing internal capabilities from the outside.

## Referenced links (from the episode's link block)

Amazon Ergo announcement / HF / Artificial Analysis; Amazon AGI lab shutdown (Jul 24 2026); Thinking Machines Inkling 2 Small (Nov 5 2026); NVIDIA Nemotron 4 Super (Dec 1 2026); OpenMDW license (Aug 31 2026); Reflection AI Beam (Oct 5 2026); ChinaTalk on the remote access loophole (Nov 17/24 2026); The Information on NVIDIA vetting neocloud customer lists (Nov 29 2026).
Episode lives at Interconnects (robotic.co Substack, post_id 227568972). Body recovered 2026-12-03 via open.substack.com full-HTML fetch (the email digest preserved only tracking/app-link URLs).

## See Also

- [[concepts/amazon-ergo]]
- [[entities/nathan-lambert]]
- [[concepts/open-weight-vs-closed-llm-gap]]
