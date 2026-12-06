---
title: "StepFun Step 5"
type: entity
created: 2026-12-06
updated: 2026-12-06
tags: [model, model-release, long-context, tool-calling, prompt-caching, reasoning, china, us-china-ai-race, together-ai, token-economics, benchmark]
sources:
  - raw/articles/together.ai--blog-step-5-api--1a959a97.md
  - https://www.together.ai/blog/step-5-api
confidence: medium
---

# StepFun Step 5

**Step 5** is the flagship agentic model from **StepFun**, a Chinese frontier-lab, described by StepFun as an upgraded version of its previous flagship shaped by developer feedback on **Step 5 Preview**. It is notable for a **1M-token context window** at low price points, and for StepFun's own claim that it improved benchmark scores while *cutting* output tokens per task by roughly half — a token-efficiency story rather than a pure capability story.

First documented in this wiki from Together AI's December 2026 serverless-inference guide, which mixes StepFun's self-reported evaluation numbers with Together's own independent endpoint measurements.

## Model card

| Property | Value |
|---|---|
| Model string (Together) | `stepfun-ai/Step-5` |
| Context window | 1M tokens (1,048,576) |
| Input modalities | Text, image |
| Output modality | Text |
| Function calling | Supported (standard `tools` parameter) |
| Streaming | Supported (`stream=True`) — `reasoning_content` deltas arrive before `content` deltas |
| Runs on | Together Serverless Inference (also OpenAI-SDK-compatible at `https://api.together.ai/v1`) |
| Reasoning exposure | Reply carries a separate `reasoning_content` field; reasoning tokens are counted inside `completion_tokens` |

## Pricing (Together AI serverless, December 2026)

| Token type | Price per 1M tokens |
|---|---|
| Input | $1.00 |
| Cached input | $0.10 |
| Output | $2.70 |

Prompt caching is **automatic** — a request whose leading tokens match an earlier request has that shared prefix billed at the cached rate. Practical consequence: reference material belongs at the *start* of a prompt and the question at the *end*. Cache entries typically last about an hour, and caching is best-effort.

Worked examples from the guide (2,000 output tokens, reasoning included, in each row):

| Job | Input | Output | Cost |
|---|---|---|---|
| One request | 10,000 | 2,000 | $0.0154 |
| 1,000 requests of that size | 10,000,000 | 2,000,000 | $15.40 |
| 200,000-token document, first read | 200,000 | 2,000 | $0.2054 |
| Same document, new question (~95% cached) | 200,000 (190,000 cached) | 2,000 | $0.0344 |
| 1M-token prompt | 1,000,000 | 2,000 | $1.0054 |

## Together's independent endpoint measurements

Beyond the rate card, Together published measured behaviour, which is the more useful part of the source:

- **Prompt-cache hit behaviour.** Nine request series, each opening with a ~39,000-token request whose reference text was new to the endpoint, followed by follow-ups that reused the same reference text and ended with a short question, sent 3–11 seconds apart. Across **60 follow-ups, 52 read about 95% of their input tokens from cache**. The eight zero-cache reads were all first- or second-follow-ups in their series; **all 45 requests from the third follow-up onward read from cache**. Cache entries expire after roughly an hour, so the failure mode is a cold prefix, not a broken feature.
- **Long-context retrieval at near-max cost.** A single request with **894,064 input tokens** of reference text, one fact planted in the middle and the question at the end, returned the fact in 48 output tokens for **$0.8942** (of which $0.8941 was input). This is a useful cost anchor for "one deep read of a 1M-token corpus".
- **Tool-calling reliability.** A `run_sql` function-calling loop run **20 times**: in 19 runs the first reply was a complete join-and-total `run_sql` call, and the loop terminated on the second model call with a text answer. In the remaining run Step 5 answered in text immediately.
- **`reasoning_content` is not always populated.** Present in **13 of the 19** tool-call replies; null in the other six. Note the billing trap: reasoning sent back in the message history is billed as input on later calls.
- **Image input.** Given a screenshot of a project board, Step 5 returned the four column titles left-to-right (`To Do`, `In Progress`, `Review`, `Done`).

## Step 5 vs Step 5 Preview (StepFun's own evaluations)

| Evaluation | Step 5 Preview | Step 5 | Change in output tokens per task |
|---|---|---|---|
| Artificial Analysis Intelligence Index (index score) | 29 | 40 | 53% fewer |
| Terminal-Bench 4.1 (task success rate) | 33.8% | 44.4% | 63% fewer |
| DeepSWE (mini-swe-agent harness, official DeepSWE settings) | 62.0% | 74.8% | 45% fewer |

**Caveat on provenance.** The scores and per-task token figures are StepFun's own, from its announcement, not independently rerun by Together. The DeepSWE row at least specifies its harness (mini-swe-agent under official DeepSWE settings), which makes it checkable. The combination "higher score *and* fewer tokens per task" is the claim to treat skeptically — see [[concepts/ai-benchmarks/benchmaxxing]] and [[concepts/token-economics]].

## Assessment

Step 5's significance in the wiki is twofold. First, as a **Chinese frontier model with an openly documented API surface**: 1M context, $1.00/$0.10/$2.70 per 1M, function calling and vision on a mainstream US inference platform. That placement is itself an [[concepts/us-china-ai-competition]] data point — a Chinese flagship being served and independently benchmarked on Together's serverless fleet. Second, as a **token-efficiency release**: StepFun's headline is not a capability leap but ~45–63% fewer output tokens per task at higher scores, which is the axis on which mid-tier labs increasingly compete (see [[concepts/token-economics]]).

Confidence is **medium** because the capability claims are vendor-reported. The independently measured facts (cache-hit distribution, 894,064-token request cost, 19/20 tool-call success) are high confidence — Together ran them against `stepfun-ai/Step-5` on December 5, 2026 and published the returned token counts.

## Open questions

- Whether StepFun's 29→40 Intelligence Index jump survives independent evaluation (Artificial Analysis does not appear to have published a Step 5 row in this source).
- Whether the "output tokens per task" reductions reproduce outside StepFun's own harness configurations.
- How Step 5 compares to other 1M-context budget models on the same agentic tasks rather than against its own predecessor.

## Related

- [[concepts/token-economics]] — pricing/caching structure that dominates Step 5's practical cost
- [[concepts/us-china-ai-competition]] — Chinese frontier model distribution on US inference platforms
- [[concepts/ai-benchmarks/benchmaxxing]] — vendor-reported benchmark caveats
- [[entities/together-ai]] — serverless platform hosting the model and running the measurements

## Sources

- [StepFun Step 5 API: pricing, context window and code](https://www.together.ai/blog/step-5-api) — Together AI Blog, December 2026
- Raw: `raw/articles/together.ai--blog-step-5-api--1a959a97.md`
