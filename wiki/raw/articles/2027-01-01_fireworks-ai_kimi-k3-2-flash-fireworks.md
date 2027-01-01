---
title: "Kimi K3.2 Flash on Fireworks: Moonshot AI’s first Flash model"
source: "Fireworks AI Blog"
url: "https://fireworks.ai/blog/kimi-k3-2-flash-fireworks"
scraped: "2027-01-01T06:00:55.235080+00:00"
lastmod: "2026-12-30T20:19:06.000Z"
type: "sitemap"
---

# Kimi K3.2 Flash on Fireworks: Moonshot AI’s first Flash model

**Source**: [https://fireworks.ai/blog/kimi-k3-2-flash-fireworks](https://fireworks.ai/blog/kimi-k3-2-flash-fireworks)

Open in lightbox
Kimi K3.2 Flash,
Moonshot AI’s first Flash model
, is now available on Fireworks serverless. It can read text and screenshots together in a 1M-token context window and call tools. Moonshot built it for document processing, real-time assistants and browser use. It also pairs with Kimi K3.1 Pro on coding tasks, with Flash exploring the codebase and running tests while Pro plans and reviews changes.
Kimi K3.2 Flash is on the score-cost Pareto frontier for four of the nine
Specialized Intelligence Index
benchmarks we ran. On those boards, no model scores higher for less. The clearest case is Harvey’s LAB: Contracts, where it finished first, just ahead of Gemini 4 Carbon at less than a quarter of the cost per attempt ($1.02 vs. $4.68). On Sierra’s τ³-Banking, Flash came within 0.9 points of Kimi K3.1 Pro at about a fifth of the cost per trial ($0.20 vs. $0.95). It also outscored Kimi K3 on eight of the nine benchmarks, cost less on all nine and cost less than a fifth as much on six.
On the Standard tier, Kimi K3.2 Flash costs $0.30 per million uncached input tokens, $0.006 per million cached input tokens and $1.20 per million output tokens. Priority is also available.
Kimi K3.2 Flash ranks first on contracts and second on banking
We used Harvey’s evaluation harness for LAB: Contracts and averaged two judges’ scores across 50 tasks with three attempts each. We ran Redline Bench and τ³-Banking at maximum reasoning effort and priced the tokens each run used at Fireworks Standard rates.
First of 29 on
Harvey’s LAB: Contracts
. Agents draft and revise contracts to meet a set of requirements. Flash passed 89.6% of individual checks and had an all-pass rate of 14.7%, just ahead of Gemini 4 Carbon (14.0%). Flash cost $1.02 per attempt to Carbon’s $4.68.
Fourth of 27 on
Crosby’s Redline Bench
. Agents negotiate a contract over four rounds of tracked changes and comments. Flash scored 57.7% at $0.57 per task, and every model ahead of it cost more. It also beat Kimi K3.1 Pro (49.4% at $1.42). Results cover 139 of 140 tasks.
Second of 34 on
Sierra’s τ³-Banking
, behind only Kimi K3.1 Pro. Agents use tools to resolve customer requests while following bank policy. Across 388 trials, Flash scored 62.4% at $0.20 per trial, compared with 63.3% at $0.95 for Pro.
Kimi K3.1 Pro kept a wider lead on
Epiq’s CorporateBench
, where agents answer questions across company emails, calendars and meeting notes. Pro scored 78.4% to Flash’s 72.6%. Flash hit the 30-minute limit on 30 of 128 tasks, earning a zero on each.
Open in lightbox
Results are from Fireworks’
Specialized Intelligence Index
runs on the Fireworks serverless deployment of Kimi K3.2 Flash as of December 29, 2026.
Validated against Moonshot AI’s reference scores
We ran each of the five launch benchmarks three times on our platform. All five averages were within 0.6 percentage points of Moonshot AI’s reference scores.
Benchmark
Kimi K3.2 Flash on Fireworks
Moonshot AI reference
MMMU Pro
83.60%
83.60%
OCRBench
86.80%
87.10%
ToolCall
98.57%
98.00%
BEAM 1M
42.83%
42.68%
DeepSWE
78.89%
79.1–79.4%
Start building today
Get started
with Kimi K3.2 Flash on Fireworks serverless. Use the model ID
accounts/fireworks/models/kimi-k3p2-flash
.
Kimi K3.2 Flash on Fireworks is Zero Data Retention (ZDR) certified. It’s also available in
Nexus
, so your team can use it in Claude Code, Codex and more with per-user budgets and spend tracked by model. An Ultra-fast tier for Kimi K3.2 Flash is coming soon.
See
Fireworks pricing
for current Standard and Priority rates.
Talk to experts
Model release
Inference
Benchmarks
