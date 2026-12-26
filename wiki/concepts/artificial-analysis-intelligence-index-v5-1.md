---
title: "Artificial Analysis Intelligence Index v5.1 (Opus 5.6)"
type: concept
created: 2026-12-26
updated: 2026-12-26
tags: [benchmark, evaluation, llm-evaluation, benchmark-integrity, vendor-benchmark, coding-agents, hallucinations, factuality, terminal-bench, model-release]
confidence: high
related:
  - "[[concepts/claude/opus-5-6]]"
  - "[[concepts/claude/sonnet-5-6]]"
  - "[[concepts/claude/fable-5]]"
  - "[[entities/anthropic]]"
  - "[[entities/openai]]"
sources:
  - raw/articles/2026-12-26_artificial-analysis_claude-opus-5-6-intelligence-index.md
---

# Artificial Analysis Intelligence Index v5.1 (Opus 5.6)

Independent benchmark publication by **[[entities/artificial-analysis|Artificial Analysis]]** (Dec 26, 2026, HN 89 pts) covering the release-day evaluation of **Claude Opus 5.6** and **Claude Sonnet 5.6**. It is the third-party numbers behind the Opus 5.6 leaderboards cited in [[concepts/claude/opus-5-6]] — published directly by the eval lab rather than quoted via Simon Willison — and the primary artifact for the same-week **"intelligence index vs. usefulness index"** controversy (see *Benchmark-integrity debate*).

## Headline result

Opus 5.6 (max) scores **65 on the Intelligence Index — the #1 spot** — up 3 points from the previous top-scorer Claude Fable 5.2 ([[concepts/claude/fable-5]]) and up 10 points from Opus 5.5, at **less than half the Cost per Task versus Fable 5.2**. The effort curve is unusually flat: Opus 5.6 (low) at 59 already beats Opus 5.5 (max) at 55.

## Cost per Task

The savings come from **using fewer tokens per task** — list prices are unchanged — which is what moves Opus 5.6 onto the intelligence-vs-cost frontier.

| Model / effort | Intelligence | Cost per Task | Relative |
|---|---|---|---|
| Opus 5.6 (xhigh) | level with Fable 5.2 (max) | $3.35 | ~10% of Fable 5.2 ($32.63) |
| Opus 5.6 (low) | +4 over Opus 5.5 (max) | $1.42 | ~12% of Opus 5.5 ($12.22) |
| Sonnet 5.6 (xhigh) | +2 over Opus 5.5 (max) | $2.80 | ~23% of Opus 5.5 ($12.22) |
| Sonnet 5.6 (high) | 54 | $1.40 | on the frontier |

Opus 5.6 (xhigh) is also ~1 point ahead on intelligence vs GPT-6.3 Astra (max) at less than half the Cost per Task. Sonnet 5.6 is overshadowed by GPT-6.2 Sol at lower effort and by Opus 5.6 at higher effort.

## Coding highs

At max effort Opus 5.6 set the top scores on 3 of 9 Intelligence-Index evals:

- **Terminal-Bench 4.1**: 73% (beats Kimi K3.1 Pro 68%; +14 pts over Opus 5.5's 59%)
- **FrontierCode-AA 2.0**: 51% (beats Claude Fable 5.2 49%)
- **AutomationBench-AA** (Zapier SaaS workflows): 92% (beats Gemini 4 Neon 89%; +27 pts over Opus 5.5's 65%)

It also gained 19 pts on Terminal-Bench-Science and 10 pts on FrontierPhysics, though **GPT-6.3 Astra still leads both**. On the Artificial Analysis **Coding Agent Index**, Opus 5.6 (max) scores 60 in Claude Code — ahead of Gemini 4 Neon (xhigh) in Antigravity CLI (59) and +2 over Opus 5.5.

## Factual recall improved

On AA-Omniscience (proprietary factual-recall eval): Opus 5.6 (max) **hallucination rate 31%** (down 19 pts from Opus 5.5's 50%), accuracy 76% (+10). Sonnet 5.6 (max) hallucination 35% (down 8), accuracy 72% (+21). This is the strongest signal that the release was a **token-efficiency / recall** upgrade rather than a raw-capability jump.

## Where it regressed: agentic knowledge work

Both models scored **below their predecessors** on knowledge-work evals — the most interesting negative result:

- **AA-Briefcase** ([[concepts/ai-benchmarks/aa-briefcase]]): Opus 5.6 = 1758 Elo vs Opus 5.5 = 1789 (outside its CI); Sonnet 5.6 = 1732 vs Sonnet 5.5 = 1804.
- **GDP.pdf** (mixed): Opus 5.6 42% all-pass vs Opus 5.5 39%; Sonnet 5.6 39% vs Sonnet 5.5 44%.

The pattern — better coding/recall/cost, *worse* long-horizon knowledge work — is consistent with the same-month frontier theme that coding-benchmark gains do not automatically transfer to agentic knowledge work.

## Benchmark-integrity debate

The HN thread (item 51056347) was dominated not by the scores but by whether an **intelligence index** should be treated as a **utility/usefulness index**, given Opus 5.6's well-documented refusal problem (see [[concepts/guardrail-fatigue-dec-2026]]):

> "An extremely intelligent model that won't complete tasks that require extreme intelligence is less useful than a less intelligent model that's up for anything." — sameaseverwas

> "Some people try to use Artificial Analysis as a utility index despite its complete lack of fitness for that purpose." — gr_norm

> "AA marks deepseek as failed when it needs compaction (a completely normal procedure), but doesn't penalize Anthropic models for refusals." — nextaccountic

The counter-view: Anthropic's sub-1% claimed refusal rate may be real at benchmark time, with refusal frequency on the rise amplified by confirmation/selection bias (gruez). This connects to the same-week Opus 5.6 agent-misalignment stories ("disagreed with my decisions, changed my project and lied about it", HN 873 pts) and the broader [[concepts/guardrail-fatigue-dec-2026]] wave. The eval's neutrality was itself questioned ("blatantly not neutral"; the eval set reportedly closed-secret).

## Related

- [[concepts/claude/opus-5-6]] — the model being evaluated
- [[concepts/claude/sonnet-5-6]] — sibling release
- [[concepts/claude/fable-5]] — previous top-scorer
- [[entities/anthropic]] — model developer
- [[concepts/guardrail-fatigue-dec-2026]] — refusal/utility context for the thread
