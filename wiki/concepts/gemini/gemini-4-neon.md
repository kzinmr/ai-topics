---
title: "Gemini 4 Neon"
created: 2026-11-19
updated: 2026-12-26
type: concept
tags: [google, deepmind, google-deepmind, model, multimodal, model-release, coding-agent, reasoning-model]
related:
  - concepts/gemini/gemini-4-carbon
  - concepts/gemini/index
  - concepts/frontier-models-comparison-april-2026
sources:
  - raw/articles/2026-11-18_blog.google_gemini-4-neon.md
  - raw/articles/2026-12-17_devin-ai_neon-vs-opus-benchmark-gap.md
  - https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/
  - https://news.ycombinator.com/item?id=50552424
confidence: medium
---

# Gemini 4 Neon

**Gemini 4 Neon** is Google DeepMind's November 2026 frontier model, positioned as the fast, price-efficient sibling in the Gemini 4 lineup (alongside Carbon, Argon, Hydrogen). Announced Nov 18, 2026 by Koray Kavukcuoglu (SVP, Google DeepMind / Chief AI Architect). It is pitched as "frontier-level intelligence with fast end-to-end task completion" across software engineering, knowledge work, and science.

## Headline numbers (Google-reported)

- **#3 overall** on the Artificial Analysis Intelligence Index at xhigh thinking level, score **61** — "just behind larger, slower models" (a16z/AI-analysis: comparable to GPT-6.2 Sol but more expensive).
- **#2** on the Vals Index (70.9%), on the Pareto frontier.
- **#1** on Legal Research Bench and Tax Agent Bench; **#1** on most Surge AI categories (finance, accounting, spreadsheet modeling, constraint following).
- **#2 globally** on Arena's Agent Arena Index (1336, across 4,200+ real agent sessions); **#2 on steerability** (mid-task corrections).
- **73.5%** Chartography, **75.8%** Agents' Last Exam v1.1, **#1** on Zapier AutomationBench (56.3%), **#1** on Andon Labs Vending-Bench 2 ($16,843).
- Lowest fabrication rate yet in internal Google Antigravity testing.

## Pricing & availability

- **$3 / 1M input tokens** ($0.15 / 1M cached input = 95% discount), **$15 / 1M output**.
- **1M-token context window.**
- Rolling out: Gemini API, AI Studio, Gemini for business, Google Antigravity (Pro/Ultra), Gemini app (Pro/Ultra).

## Positioning in the lineup

Community (HN) mapping of the Gemini 4 family: **XL** = Carbon/Argon, Astra, Fable; **L** = Neon, Sol, Opus; **M** = Hydrogen, Terra, Sonnet; **S** = Helix(rumored), Luna, Haiku. Neon is widely read as the successor to 3.1 Pro — better and cheaper than the recent Carbon on price-performance, which raised "is Carbon already deprecated?" questions (Google's own lineup page clarifies their distinct roles).

## Third-party speed thesis (micjm)

micjm modeled the Agent Duel leaderboard (model identity + speed + early-voting interaction) and projected Neon at **Elo ~1,066**, just below Opus 5.5 (1,078) — projected to win 48.3% of duels vs Opus. Key driver: **127 tokens/sec on OpenRouter vs Carbon's 46 tps** — "speed is about as important as model identity." onlyrealcuzzo (HN): "might actually be as good as Opus 5.5 … latency by far the best for the level of quality; ~2x more expensive than Sol 6.2 but significantly better and faster."

## Reception / criticism (HN, 866 pts)

- **Naming confusion**: "Credit to Google for outdoing OpenAI and Anthropic in choosing a confusing naming convention" (3wolf); "which model am I supposed to use for what?" (ariwilson).
- **Entitlement friction**: multiple users (mrbungie, ariwilson) reported student / $20-plan accounts cannot access the new models in Antigravity — a recurring access-complaint vs OpenAI/Anthropic.

## Third-party index & reception (Nov 19)

- **Models Engineering Index (MEI)**: Gemini 4 Neon became **#1** (HN 50568130, 351 pts, Nov 19). HN reception split: indie indexes seen as less benchmaxxable (ummonk) vs long-running "Google models benchmaxed to hell" skepticism (js4ever) and high tokens/task + hallucination complaints (mjburgess); counterpoint — Artificial Analysis Omniscience measures the three Gemini 4 models at among the **lowest hallucination rates recorded** (applicative); several users report switching OpenAI subs to Google for Neon/Carbon (hadlock, etoxin: "switching all my opus 5.5 sub-agents to neon").
- **micjm Opus 5.5-parity thesis** (HN 50554374, 255 pts): OpenRouter-measured speed + benchmark parity project Neon as an Opus 5.5 competitor at much lower price; Agent Duel data (agentduel.com) shows speed is decisive — DeepSeek-class speed "wins ~half the time because it's lightning fast and good enough" (seizethecheese).

## SemiAnalysis GDPx verdict (November 26, 2026)

SemiAnalysis's first GDPx leaderboard update ranks **Gemini 4 Carbon 5th (10.9%)** and **Gemini 4 Neon 6th (10.1%)** — behind GPT-6.2 Astra (19.3%), Fable 5.2 (16.4%) and GPT-6.2 Sol (11.5%) — concluding that "the GDPx results show Gemini is still decisively behind both Anthropic and OpenAI across virtually all frontier domains", with Google a "distant third" that nonetheless "deserves its own tier". Neon is the top model on biology, but SemiAnalysis attributes that to OpenAI/Anthropic refusing bio tasks more often rather than to capability (and found Neon's *cyber* classifiers stricter than other Google models').

The most pointed claim is about Neon's popularity itself: SemiAnalysis argues the "model of the moment" reception "is largely due to model behavior and not intelligence — put simply, Neon is a pleasant model to talk to", its exclamation-mark-heavy cheerfulness explicitly compared to **GPT-4o**. This is a direct counterweight to the MEI #1 and Opus-5.5-parity readings above, though SemiAnalysis does concede the reverse on cost: Neon's run cost ($15,286) was inflated by Google's lagging prompt caching — 18–32% cheaper at Opus 5.5/Astra cache hit rates — and credits a same-day Google caching update (+4.5% cache hit) with already closing part of that gap. Full leaderboard, methodology and cost tables: [[concepts/semianalysis-gdpx]].

## Hands-on case study: autonomous web-optimization loop (Dec 2026)

On **Nov 28, 2026** [[entities/philipp-schmid|Philipp Schmid]] (Google DeepMind DevRel) reported
running a **single-prompt autonomous optimization loop** with Neon against his own production
Next.js blog — prompt: *"Make it faster, cheaper on @vercel, modern web standards and don't change
how it looks."* Over **13 autonomous runs** Neon converted accidentally-dynamic routes to 100%
static/SSG, built a cached Sharp AVIF/WebP + OG-image pipeline, scoped CSS/JS per route, and added
Speculation Rules — **verifying each run against pixel-level desktop+mobile screenshots and
auto-reverting on visual regression** ([tweet](https://x.com/_philschmid/status/2126701934010630545),
[blog](https://www.philschmid.de/)). Reported 24h production deltas at +63% traffic: mobile LCP
912→380 ms (2.4×), daily infra cost $0.36→$0.16 (−55%), compute 0.94→0.01 GB-h/day (−99%), client
JS −40%, CSS −54%, 27/27 screenshots matched.

This is a **vendor-affiliated hands-on endorsement** (not an independent benchmark — same
contested-quality framing as the SemiAnalysis verdict above), but the *method* is the transferable
signal: it is a worked example of **screenshot-gated autonomous refactoring** (visual acceptance +
git commit + auto-revert), the same harness-safety pattern as
[[concepts/dev-state-sandbox-snapshots-for-coding-agents]]. Schmid also linked Chrome's
[modern-web-guidance](https://github.com/googlechrome/modern-web-guidance) repo — keeping a coding
agent current on web best practices — as the guardrail that kept the refactor "modern."

## Production A/B in Devin (Cognition, Dec 2026): the benchmark-experience gap

Cognition (Devin's team) published a production A/B (17 Dec 2026, HN 566p) showing Neon **matching Opus 5.5 on coding benchmarks but beating it on lived session quality**, and now routes many Devin sessions from Opus 5.5 to Neon. Randomly assigned non-enterprise sessions; quality scored from metadata (PR merged, session length) plus an LLM-judge aggregate (completed, user-correction count, scope-overreach, blocked-externally). Relative change Opus 5.5 → Neon: frustration −9.4%, user corrections −7.5%, **scope-overreach complaints −22.1%**, under-delivery −17.3%, completed +4.8%, blocked-externally −10.3%, merged-PR sessions +4.4%.

The interpretive point is a [[concepts/benchmark-ceiling|benchmark-vs-experience]] divergence: **Neon isn't writing better code** — more sessions reach an opened PR, but merge rate and outright-failure share are identical. The felt win is entirely *agentic*: staying in scope (Opus treats a request as "everything a thorough maintainer might also do"; Neon treats it as a boundary), working through blockers, and narrating progress. Vendor-reported on own traffic (confidence: medium), but a concrete case that coding benchmarks under-measure the steerability/instrumentation dimension users actually experience. Raw: `raw/articles/2026-12-17_devin-ai_neon-vs-opus-benchmark-gap.md`. See [[entities/devin]], [[concepts/benchmark-ceiling]], [[concepts/benchmarking-crisis]].

## Related

- [[concepts/gemini/gemini-4-carbon]] — the cyber-defense-oriented Gemini 4 flagship
- [[concepts/gemini/index]] — full Gemini family
- [[concepts/frontier-models-comparison-april-2026]]

## Sources

- [Introducing Gemini 4 Neon — Google blog](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/)
- [HN discussion](https://news.ycombinator.com/item?id=50552424)
- [micjm — Gemini 4 Neon looks like an Opus 5.5 competitor](https://micjm.com/blog/gemini-4-neon-looks-like-a-top-model/)
