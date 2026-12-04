---
title: "AI Gateway Production Index"
type: concept
created: 2026-12-04
updated: 2026-12-04
tags: [ai-gateway, inference, model-economics, observability, anthropic, openai, voice, classifiers, model-routing]
confidence: high
sources: ["[[raw/newsletters/2026-12-03-vercel-ai-gateway-production-index-november-2026-FULL]]"]
related: ["[[concepts/token-economics]]", "[[concepts/ai-compute-pricing-paradox]]", "[[concepts/decision-model-playbook]]"]
---

# AI Gateway Production Index

Vercel's monthly public report on real AI traffic through its **AI Gateway**, which routes **more than 100 trillion tokens per month** between production applications and AI labs. It is one of the few large-scale, third-party views of what production AI usage actually looks like across language, decision, voice, image, and video models — the demand-side counterpart to vendor-side benchmark claims. First published August 2026; the November 2026 edition (published December 2026, curated into the wiki via True Positive Weekly #187) is the most detailed snapshot so far.

## November 2026 findings (headline numbers)

**Decision models take 26% of requests but 0.53% of spend.** "Decision models" — models that classify, score, or pick between choices instead of generating text — arrived on AI Gateway in mid-September 2026 and grew in six weeks to roughly one in four gateway requests, at about **1/70th the per-request cost of a language model**. Nearly a third of paid teams used one in October; among teams processing over 10B tokens/month, seven in ten did. About 11% of teams used a decision model **without ever calling a text-generating model**.

- **Concentration**: almost all decision-model volume went to **Jev from TypeSafe AI**, which alone received ~4x Anthropic's total requests. For every $1 spent on Jev, teams spent $64 on Anthropic models.
- As of the report, 15 decision models from 8 vendors were available.
- Adoption scales with volume: ~1 in 5 teams under 10M tokens used one, ~half at 100M–1B, 7 in 10 above 10B. The top 1% of teams by spend use a median of 29 different models; the bottom decile uses one.

**Anthropic wins new teams 2:1.** OpenAI and Anthropic now reach about the same share of paid teams, but **new teams in October picked Anthropic nearly two to one**. OpenAI's share of gateway spend is up two-thirds since December 2026 — i.e., OpenAI retains the heavyweight spend while Anthropic wins net-new adoption.

**Voice up 2.6x since July.** ~11% of paid teams used a voice model in October, up from 4% in July (+161%), driven by both new and existing teams.

**Model churn is extreme.** More than half of language-model requests went to models **less than two months old** (up from under 3 in 10). Within one month of a typical model's peak usage, **three in four teams using it have moved on** — a quantified version of the low-switching-cost thesis.

## Why it matters

- The **generation-vs-judgment split** ("Production AI is splitting into two jobs: generation and judgment") gives hard traffic evidence for the decision-model / router tier sitting beneath chat-style LLM usage, and shows how little of the spend bill that tier accounts for (half a cent per dollar).
- The Anthropic 2:1 new-team figure is a rare independent, traffic-based corroboration of lab-side momentum claims, distinct from benchmark leaderboards.
- Model-churn data supports [[concepts/token-economics]]-adjacent arguments that model-layer switching costs are near zero and distribution/gateway placement is the durable moat.
- Caveat: population is Vercel AI Gateway customers (startup/web-heavy skew), not the whole market; vendor-reported, though Vercel is a neutral intermediary for most of the models listed.

## Related Pages

- [[concepts/decision-model-playbook]] — the playbook for using small models as classifiers/routers
- [[concepts/token-economics]] — pricing and cost dynamics behind the spend split
- [[concepts/ai-compute-pricing-paradox]] — falling prices vs rising spend
- [[concepts/ai-benchmarks/agentx-inferencex]] — supply-side (hardware) performance measurement, complement to this demand-side index
- [[entities/vercel]] — publisher of the index

## Sources

- Raw: [[raw/newsletters/2026-12-03-vercel-ai-gateway-production-index-november-2026-FULL]] (full body, fetched 2026-12-04)
- Original: https://vercel.com/blog/ai-gateway-production-index-november-2026
- Discovered via True Positive Weekly #187 (Andriy Burkov), https://aiweekly.substack.com/p/true-positive-weekly-187-d39
