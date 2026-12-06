---
title: "Loss-Based Pacing (Kaplan response to Pachocki)"
created: 2026-12-06
updated: 2026-12-06
type: concept
tags:
  - ai-safety
  - policy
  - governance
  - ai-governance
  - rsi
  - recursive-self-improvement
  - scaling-laws
  - reinforcement-learning
confidence: high
sources:
  - raw/articles/2026-12-06_anthropic_measuring-capabilities-pacing-frontier.md
---

# Loss-Based Pacing (Kaplan response to Pachocki)

## Overview

In November 2026, **Jakub Pachocki** (OpenAI Chief Scientist) published OpenAI's **pretraining loss trend** going back to GPT-3.5 and proposed that labs individually adopt "common limits" based on loss — committing not to cross a loss threshold until their ability to understand and monitor AI behavior reaches a set milestone. In early December 2026, **Jared Kaplan** (Anthropic co-founder and Chief Science Officer) responded in kind by publishing **Anthropic's own pretraining loss curve** and a detailed analysis of loss as a pacing metric: "Loss is clearly informative, but not sufficient" as a speed limit.

This is the first concrete back-and-forth of the **[[concepts/ai-pacing-framework]]** era played out in public between the two frontier labs' senior scientists, following the July 2026 RSI Pace Letter and Dario Amodei's waiting-period proposal.

## Why loss is attractive for pacing

Pachocki's case (relayed by Kaplan):
1. A wide range of capabilities is broadly described by one number.
2. Loss has stayed informative for years while benchmarks saturate — it may remain meaningful even for superhuman models.
3. New capabilities have historically emerged as loss fell, so loss might warn of untested capabilities.
4. Timing: loss is measurable **before RL begins**, letting labs forecast a model's likely strength before RL (itself potentially risky) runs.

Kaplan adds that loss beats **total training compute** as a pacing metric: algorithmic progress has dominated capability growth, public compute estimates have been too high, and many 2026 Claude models — including frontier-pushing ones — trained with **less than 1e26 FLOPs**. He notes a developer unconstrained internally could conceivably stay on the frontier without ever exceeding 1e26 FLOPs.

## Kaplan's three drawbacks of loss as a limit

1. **Loss is blind to RL.** The arrival of large-scale RL — arguably the most important change in AI research in recent years — is invisible in loss. GPT-4o and o1 share a loss point (~0.904) yet their AECI (Anthropic's internal Epoch Capability Index) scores differ (127 → 142.5); o3's loss (0.902) is barely lower but AECI is 149; GPT-4.5 had *lower* loss (0.876) than o3 yet lower capability (137). A loss-based limit would have blocked GPT-4.5 before o3. Claude 3.5/3.6/3.7 Sonnet similarly share near-identical losses with AECI 130/133/140. METR estimates OpenAI's loss has been falling "roughly 4–10×" faster since early 2026 without comparable capability acceleration.
2. **Gameability (Goodhart).** Low loss on unseen data is a *lower bound* on capability; high loss provides no upper bound. Deliberate cheating is less concerning than *rational* responses: many legitimate training choices raise measured loss without weakening the final model, so a loss cap would incentivize them. Mitigations: embedded external evaluators running short finetunes to find the best achievable loss (Anthropic and OpenAI have already committed to embedded evaluators), loss as one check among several, regulatory scrutiny.
3. **RL substitution.** If pretraining is capped but RL isn't, labs will shift compute into RL — swarms of small, heavily-RL'd models, with some "pretraining" smuggled into RL recipes (which can include plain next-token prediction).

## Capability indices as the complement

The [[entities/epoch-ai]] **Epoch Capability Index (ECI)** / Anthropic's internal **AECI** aggregate many benchmarks into one capability scale and capture progress from pretraining, RL, and beyond. Notably, **the two labs' best released models stayed within ~10 AECI points of each other** despite differently-shaped loss curves — early evidence that loss alone does not determine capability. But ECI is noisier, benchmark-selection-dependent, suffers [[concepts/benchmark-ceiling|benchmark saturation]], is gameable in both directions (contamination vs under-reporting), and a misaligned model could **sandbag** on it. Gaming ECI is likely costlier than gaming loss, though: making loss look worse is effectively free, while making a capability index look worse requires either a weaker product (commercially harmful) or auditable misreporting. Evaluators need access to **internal-only models** precisely because they are the ones that matter for AI R&D acceleration.

## Recommendation

Kaplan concludes any real limit needs **several metrics together plus independent evaluators** running their own tests — loss as one check among several, paired with directly measured capabilities (obtainable early via a small amount of RL or supervised finetuning) and aggregate indices.

## Related

- [[concepts/ai-pacing-framework]] — the umbrella governance concept; this is its measurement layer
- [[concepts/recursive-self-improvement]] — the risk pacing targets ("avoid RSI without human oversight")
- [[concepts/benchmark-ceiling]] — why ECI-family metrics degrade
- [[concepts/reward-hacking-research-agents]] — adjacent metric-gaming literature
- [[entities/anthropic]], [[entities/openai]] — the two labs publishing curves
- [[entities/epoch-ai]] — ECI publisher
