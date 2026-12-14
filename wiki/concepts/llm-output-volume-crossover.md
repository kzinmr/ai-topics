---
title: "LLM Output Volume Crossover — AI Outwriting the Human Internet"
created: 2026-12-14
updated: 2026-12-14
type: concept
tags: [ai-economics, token-economics, synthetic-data, ai-slop, inference]
sources:
  - raw/articles/2026-12-14_sid-ai_llm-output-vs-human-text--85dbfcb0f4a8a003.md
  - https://www.sid.ai/research/llm-output-vs-human-text
  - "HN: https://news.ycombinator.com/item?id=50879862 (418p/262c, 2026-12-13)"
confidence: medium
---

# LLM Output Volume Crossover — AI Outwriting the Human Internet

A December 2026 research note from **SID.ai** (the agentic-retrieval startup behind [[concepts/sid-1]]) presents a quantitative case for a claim that had previously circulated as an unsourced viral graph — that **AI-generated text now vastly exceeds all human-written text**. Its headline finding: *as of December 2026, LLMs will likely have generated ~1.7× as many output tokens as humans have ever written across all digital sources*, i.e. roughly **one indexed-public-web's worth of output tokens every 15 days** in 2026.

## The claim and its origin

The note is a direct response to an Elon Musk X post (26 Mar 2026, 23M views) over an ARK Invest chart projecting "AI content will vastly exceed all human content" — a chart with *no sources or rationale*. SID.ai's contribution is to actually do the measurement, and to conclude the viral claim is **directionally correct and, if anything, conservative**.

Four corpora are defined precisely:
- **LLM output tokens** = total tokens processed minus input and cached tokens.
- **Indexed public web** = text reachable from a search-results page.
- **Private digital text** = human-authored text *not* on a SERP (DMs, email, docs, enterprise systems).
- **Human-generated digital text** = the sum of the last two.

## Headline numbers

| Quantity | Estimate | Note |
|---|---|---|
| Global LLM tokens processed 2026 | **200–230Q** | triangulated three ways |
| Output-token share | **~6.5%** | → ~15Q output tokens |
| Total accumulated human digital text | **~8.7Q** | 0.6Q indexed web + 8.1Q private |
| China's share of global tokens | **~2/3** | government-disclosed, sanity-checked |

Implied crossover dates: LLM output tokens in 2026 alone surpassed the **indexed public web's total** by **early February 2026**, and the **entire private-digital-text stock** by **late summer 2026**. If growth holds, the "one web per 15 days" interval falls to **1–2 days by 2028**.

## Methodology (why confidence is capped at medium)

The 200–230Q figure comes from three methods that agree within ~10%:

1. **Top-down**: Anthropic's S-1 reports $16.3B H1-2026 revenue (growing 3.6×/6mo). Assuming 2.4×/6mo for H2 → ~$55B 2026 revenue; at Ramp's observed 61% Anthropic share of token spend → ~$90B global token spend; divided by OpenRouter's $0.40/M blended price → **~226Q**.
2. **Bottom-up**: annualize 10 major providers' disclosed token rates → lower bound **206Q** (OpenAI API only, many reports H1 — so a floor).
3. **Third-party correction**: Goldman Sachs Research 134Q; Azhar & Petrovic (Exponential View) 38Q in Q1 (~160Q annualized) — both scrutinized for known errors.

## The genuinely interesting finding

Beyond the crossover headline, the paper's sharpest observation is a **decoupling**: *most LLM output tokens are not landing in either human-dominated corpus, and may be offsetting their growth.* The indexed public web's apparent growth rate has fallen to its **lowest in a decade** precisely while LLM output exploded — raising the possibility that synthetic text is *displacing* rather than merely adding to the human record. This is the measurable version of the [[concepts/ai-slop]] and [[concepts/synthetic-data]] concerns, and a direct input to the data-flywheel / model-collapse debate.

## Caveats

- **No AI-text stripping from the "human" side.** AI text already sitting on the web / in private corpora inflates the human ledger, which the authors argue makes their crossover dates *conservative* — but the contamination is unquantified and AI-detection at this scale is unreliable.
- **Heavy reliance on vendor-reported and government-disclosed numbers** (Anthropic S-1, OpenRouter pricing, China disclosures). Single-source inputs (e.g. China = 2/3) carry the confidence of their originators. Per standing rules, vendor/partner-reported numbers ⇒ `confidence: medium`.
- **"Output tokens" ≠ "useful/published text."** A token counter cannot distinguish a draft discarded in a sandbox from a page indexed by a search engine — the "every 15 days" framing is about raw generation volume, not net new *durable* public knowledge.
- The 2024-baseline extrapolations for the human corpora are population/connectivity-driven, so errors compound over time.

## Related

- [[concepts/sid-1]] — the same org's RL-trained agentic-retrieval model
- [[concepts/synthetic-data]] — training on AI-generated text, model-collapse risk
- [[concepts/ai-slop]] — low-quality AI content flooding shared corpora
- [[concepts/token-economics]] — token pricing/spend underlying the top-down estimate
- [[concepts/ai-economics]] — the revenue trajectory the estimate leans on
