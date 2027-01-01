---
title: "The New York Times on SpaceX Distilling Claude to Train Grok on Programming Tasks"
url: "https://www.nytimes.com/2026-12-30/technology/ai-elon-musk-spacex-anthropic-openai.html"
fetched_at: "2026-12-31T10:55:00+00:00"
source: "nytimes.com (via daringfireball.net)"
paywalled: true
tags: [blog, raw]
---

# The New York Times on SpaceX Distilling Claude to Train Grok on Programming Tasks

Source: https://www.nytimes.com/2026-12-30/technology/ai-elon-musk-spacex-anthropic-openai.html

**PAYWALLED — primary body NOT obtained.** `curl` returns a ~29 KB JS shell with no article text.
The content below is reconstructed from (a) John Gruber's Daring Fireball relay and (b) X/Twitter
second-hand relays of the NYT piece and its follow-up coverage (Engadget, TNW, SiliconANGLE),
retrieved via `xurl search` on 2026-12-31. Treat per-claim sourcing accordingly; numbers below are
as reported by the NYT and relayed by these secondary sources, not verified against the primary text.

## Daring Fireball relay (Dec 30, 2026)

> New post on Daring Fireball: The New York Times on SpaceX Distilling Claude to Train Grok on
> Programming Tasks. The NYT reports that SpaceX engineers used Claude's answers to help train Grok
> on programming tasks. The post also questions Anthropic's [consistency — see the "Anthropic's AI
> ethics, the rules are for everyone else" thread circulating the same day].

## Reported facts (NYT, Dec 30 2026, via secondary relays)

- Interviewed **more than a dozen current and former SpaceX employees**.
- SpaceX engineers and data labelers spent **more than a year** using Anthropic's Claude outputs to
  improve Grok — the practice labs call **distillation**, which Anthropic's commercial terms prohibit
  without permission.
- Method described: engineers **compared Grok's outputs against Claude's** on programming tasks and
  fed Claude's answers into Grok's training loop.
- **Scale**: one project **aimed to collect 1 million step-by-step coding examples** from Claude; it
  **stopped at ~100,000** when the access was cut. One relay characterises the planned 1M examples as
  "roughly half a trillion tokens" (unverified estimate, secondary source).
- After Anthropic executives complained (in **November 2026**), employee access to Anthropic models at
  **both SpaceX and Tesla** was **"disabled effective immediately."**
- Engineers reportedly **kept going anyway**: some **logged back in with personal Claude accounts**, and
  when that stopped working they **routed through third-party coding apps / a reseller** — one secondary
  source names **Blackbox AI** as the third-party service used (single-source attribution).
- Anthropic reportedly obtained **audit rights**; access for **Grok-training-related** projects stayed
  cut off, while **Tesla's access was restored days later** and Tesla subsequently signed a long-term
  Claude deal.

## Musk's response

- Called the piece **"half-truths and lies"**; said the dispute had been **resolved**.
- Said the volume of Claude examples was **"microscopic"** and **"irrelevant"** next to Grok's roughly
  **130 trillion training tokens**.
- Said **he** ordered the (brief) cutoff himself, framing it as a **tainted-data ownership** problem —
  i.e. Anthropic's data contaminating Grok — rather than a punishment he received.
- Analyst note circulating: Musk's "microscopic" claim is **arithmetically defensible** — 100k examples
  even at 10,000 tokens each is ~1B tokens, i.e. ~0.001% of 130T. The disputed point is therefore not
  volume but **authorization** and the **evasion behaviour** (personal accounts, resellers).
- Reconciliation attempt offered by one commentator: "The Times reports SpaceX suspended access after
  Anthropic complained. Elon says he made the decision to suspend access. Both accounts may well be true."

## Market and structural context

- **$SPCX fell more than 3%** in morning trading on Dec 31 following the report.
- **Contractual inversion** noted repeatedly: Anthropic pays SpaceX/xAI for **Colossus** compute
  (relays cite **~$3B/month**, up to **~$120B through 2029**) while SpaceX allegedly distilled the very
  model Anthropic rents that capacity to serve. "Rivals rent the landlord."
- **Reciprocity argument** raised: xAI/Grok's own terms **ban distilling Grok** for competitors, so
  Musk's position sits awkwardly against his own contracts.
- **Timing note**: reports say Grok 4.8 was **renamed Grok 5** immediately after the story broke.
- **Three-day cascade framing** (Dec 28–30, 2026): Dec 28 Anthropic apologises for silent device
  fingerprinting; Dec 29 Google discloses a Gemini 4 test-environment breach; Dec 30 SpaceX reportedly
  caught distilling Claude into Grok — "three days, three frontier labs, same cat-and-mouse game."
- **China-accusation contrast** (dominant rhetorical angle): Anthropic accused DeepSeek, Moonshot and
  MiniMax of "industrial-scale" distillation campaigns (16M+ exchanges, Feb 2026) and the BLADE
  crackdown disabled ~36k accounts / 200M+ exchanges — while a **US** lab allegedly did the same thing
  to Anthropic for over a year.

## Editorial framing observed in secondary coverage

- "Distillation just became a contract issue, not a research debate."
- "If you sell model access, assume rivals train on your answers. Terms won't stop them. Watch every
  account." (enforcement/practical takeaway)
- "Every no-distillation clause looks like this in practice. Not a wall. A speed bump."
- Open question repeatedly posed: **is distilling fine if you paid for every API call?**

## Provenance / reliability caveat

Primary NYT text unavailable (paywall + JS shell). The strongest relay chain cited on X is
"as relayed by Engadget, TNW and SiliconANGLE". Items flagged **single-source** above (Blackbox AI,
the half-trillion-token estimate, the Grok 4.8→5 rename timing, the $SPCX −3% move, the $3B/month and
$120B-through-2029 figures) should be re-verified against the primary article or an independent
business outlet before being cited elsewhere without a caveat.
