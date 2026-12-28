# Frontier AI arrives in laptop-sized open models ~11 months later — Epoch AI data insight

Source: https://epoch.ai/data-insights/laptop-open-models-eci-gap
HN: https://news.ycombinator.com/item?id=51062875 (1,183 pts, Dec 27 2026)
Author: Avery Yen (Epoch AI), published Dec 22, 2026
Fetched: 2026-12-28 (active-crawl)
Type: article

## Summary

Epoch AI data insight: since January 2024, the most capable open-weight models small enough to fit on a
48GB MacBook Pro (<40B parameters) took **11.2 months on average** (90% CI: 9.8–12.2) to match frontier
models' capabilities as measured by the Epoch Capabilities Index (ECI).

## Key data (as of Dec 21, 2026 ECI refit)

Record-setting open-weight models <40B on ECI (selected):
- phi-3-small 7.4B (Microsoft, Apr 2024) — 116.1
- Phi-4 (Dec 2024) — 129.7; QwQ-32B (Mar 2025) — 136.4; Qwen3-32B — 136.7
- Qwen3.5-35B-A3B (Feb 2026) — 143.9; Gemma 4 31B IT (Apr 2026) — 145.9
- Qwen3.6 27B — 146.7; Qwen 3.8 27B (Aug 2026) — 150.7
- Inkling 2 Mini (Thinking Machines, Nov 20, 2026, 26.4B) — 151.0
- **Muse Glimmer 1.5 (Meta AI, Dec 18, 2026, 30B) — 156.3** (record; near Claude Opus 4.6 / Gemini 3.1 Pro of Feb 2026)

Record-setting frontier: GPT-6.3 Astra (Dec 11, 2026) — 174.8; GPT-Ada (Dec 21, 2026) — 177.4.

Trend slopes: frontier **17.2 ECI pts/year** (90% CI 16.6–17.8); <40B open models **~13.5 pts/year**
(90% CI 10.9–14.9). Point-in-time gap widened from **6.3 months (Jan 2024) → 16.2 months (Dec 2026)**.
Extrapolation: laptop-sized open model matching Claude Fable 5 (~mid-2027, 90% CI May–Nov 2027).

Point-in-time benchmark lags (Dec 21, 2026, last-crossing convention):
| Benchmark | Best <40B model | Lag | Matched frontier model |
|---|---|---|---|
| Terminal-Bench 4.1 | Muse Glimmer 1.5 | 6.4 mo | Claude Opus 4.8 (May 2026) |
| FrontierCode 2.0 | Muse Glimmer 1.5 | 5.0 mo | GPT-5.6 Terra (Jul 2026)* |
| CritPt v2 | Qwen4 35B-A3B | 6.7 mo | GPT-5 (Aug 2025)* |
| SimpleQA Verified | Qwen4 35B-A3B | 28.5 mo | Claude 3 Opus (Feb 2024) |

(*) lower bound — no published scores for several frontier models of the period.

**Knowledge ≠ capability**: across 29 published open-weight models on SimpleQA Verified, log(total params)
explains ~73% of score variance (r=0.86, R²=0.73); release date explains virtually none (R²=0.02). Best small
model today: 12.9%, just above Feb-2024 frontier (Claude 3 Opus, 12.6%), well below Aug-2024 GPT-4o jump (26.0%).

Enabling innovations cited: multi-token prediction; offloaded n-gram lookup tables (SSD/system RAM);
sparse & linear attention (256K-token context on laptop); layer looping (inference-time compute without more
memory); MoE. Since Jan 2026 only Google Gemma, Alibaba Qwen, Thinking Machines Inkling Mini, and Meta
Muse Glimmer have topped the <40B category.

Epoch ran a coding-agent task with the three top-scoring models on a 48GB MacBook Pro (≥256K-token context)
to confirm practical usability.

## HN discussion highlights (item 51062875)

- Methodology: averaging since Jan 2024 hides the widening recent gap; entrope's back-of-envelope: raw gap
  177.4 − 156.3 = 21.1 pts at 13.5 pts/yr ≈ **18.75 months**, not 11.2.
- layer8: gap increasing as long as laptop RAM configs stay flat; danans: laptop = stand-in for
  "resource-constrained hardware", most deploys will be mid-range servers.
- tensegrist: agentic performance and abstract reasoning caught up; world knowledge seems a function of
  size/perplexity floor — possible hard limit. Counters (brap, scotty79): would prefer 30B with zero world
  knowledge that reasons + searches.
- tylermw field report: Glimmer 1.5 identified Baltimore's Washington Monument from a low-detail watercolor,
  no tools, reasoning traces resembling frontier models a year ago.

## Wiki gap assessment

Already covered: concepts/epoch-laptop-open-model-gap.md (created 2026-12-27 by blog-ingest).
This run adds only: GPT-Ada (177.4) frontier record note + cross-link from concepts/openai/openai-voyager-gpt-ada.
