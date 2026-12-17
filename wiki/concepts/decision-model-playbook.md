---
title: "Decision Model Playbook (PostHog)"
type: concept
created: 2026-11-18
updated: 2026-12-17
tags: [decision-model, model-routing, ai-agents, developer-tooling, token-economics]
sources:
  - raw/articles/2026-11-09_posthog_not-everything-needs-an-llm.md
confidence: high
related:
  - "[[entities/typesafe-ai]]"
  - "[[concepts/recursive-decision-models]]"
  - "[[concepts/calibrated-escalation]]"
  - "[[entities/gemini-decision-1]]"
---

# Decision Model Playbook (PostHog)

**Decision models** (e.g. Jev by [[entities/typesafe-ai]], Gemini Decision 1, GPT-6 Luna) return *typed answers with calibrated probabilities* to structured questions — Noul (yes/no), Choice, Score — instead of free-form prose. PostHog's engineering team (Jina Yoon, "Not everything needs an LLM", Nov 9 2026, HN 160p) documents the first production playbook for using them.

> Per [[entities/typesafe-ai]]'s marketing (via TypeSafe AI), decision models are **up to 444.6× cheaper and 193.6× faster** than frontier models — a vendor-reported number PostHog cites.

## The four production patterns

1. **Gate expensive LLM calls.** Replay Vision PII scrubbing: two narrow yes/no questions ("names a real person?", "shows contact details/ID?") before any Gemini call — narrow questions cut false flags to ~1/10 of a single question. **98.7% of session summaries skip the LLM entirely** in production. Threshold set by *asymmetric error costs*: 0.4 for PII (false negative = storing personal data is the costly error), 0.85 for the Slack bot's unsolicited-answers (false positive = being annoying is the costly error).
2. **Model routing.** A choice question picks "the cheapest option that will most likely finish the task correctly on the first try" from a list where each model carries a short capability note. Pitfall: **thresholds don't transfer** across model versions or providers — PostHog made them configurable per project and ran judges in shadow mode against hand-labeled data; this pushed them to a model-agnostic internal AI gateway.
3. **Face-value checks after flattening the input.** A decision model can't "rank the top 10 sessions matching a query" — but embeddings can pre-filter, leaving a single-pass match-judgment. Reranking by decision-model probability improved ranking quality ~25% on 20 test queries. Chaining decision models for multi-step reasoning is technically possible but operationally not worth it (an hourly 32-session/12–38k-token job flooded the model server for hours).
4. **Replace overqualified LLMs / deterministic rules.** The SQL chart picker moved from hard rules (date+number+rows → line chart) to a decision model reading the SQL + first three result rows. Boundary case: PR-finding ranking got AUC 0.52 (≈coin flip) from five noul questions — decision models are for judgments too fuzzy for regex but too simple for an LLM, single-pass only.

## Hybrid decision models

Jev's long-context mode is limited (64k tokens/request, 32k/question; raised to 262k opt-in but slower and less accurate). PostHog's in-house answer: **Jeeves**, a *hybrid decision model that reasons before deciding when unsure* — now the default for unnamed-model decision calls at PostHog. Similar variants exist from other developers (e.g. **Kev**).

## Position in the decision-model landscape

- Extends [[concepts/calibrated-escalation]] (Hightouch): calibration — not raw accuracy — is the selection criterion for cascade/gate design; PostHog's threshold-by-error-cost rule is the engineering practice version of that finding.
- Sibling to [[concepts/recursive-decision-models]] (DSPy-optimized classifiers) — both treat System-1 style structured outputs as first-class agent components.
- The three-question API (Noul/Choice/Score) is shared across Jev, GPT-6 Luna, and [[entities/gemini-decision-1]].

## Gemini Decision 2 raises the frontier bar (Dec 2026)

**Gemini Decision 2** (Dec 15, 2026) ties for the top of the Artificial Analysis Decision Index at **79** (+13 over Decision 1) at **120-170 ms** end-to-end, holding the Decision 1 price of $0.10/1M input tokens with zero output fees, and extending native multimodality to video and 256K-token context. The four production patterns in this playbook are unchanged, but the practical bar for the *verification* pattern moved: Google's own pitch for the model is **agentic routing and tool selection** plus **screen-state verification before clicking**, i.e. the decision model as the cheap gate in front of an expensive actor. The reported **30 billion decisions in one month** is the first adoption datum for the category. See [[concepts/gemini/gemini-decision-2]].

Source: `raw/articles/2026-12-16_blog_google_gemini-decision-2.md`

## NVIDIA Nemotron 3.5 Decision — the open-weight 8B entrant (2026-12-17)

Announced **Dec 15, 2026**, NVIDIA's first decision model: an **open, customizable 8B** that generates no text and returns a probability per caller-supplied option (state / question / options interface). Two modes — **fast** (read the state once, answer all questions in one pass) and **accurate** (read state per question, better on long inputs). Reported **~18 ms** per decision on a single professional GPU; fastest 5-10B model on the Hugging Face Decision Index and on EXO Labs' local.ai benchmark on DGX Spark; SAP reported **98.7% correct on 4,062 invoice decisions**.

What it changes for this playbook:

- **The category is now big enough to cite as a traffic share, not a curiosity.** NVIDIA's headline statistic: decision models exceeded **20% of all OpenRouter requests** from mid-September to late October 2026 — second only to text models by late October. This is the adoption datum that turns the four production patterns above from an optimisation into a default routing decision.
- **Open-weight + local execution is the axis of competition, not price.** Gemini Decision 2 holds the hosted price floor at $0.10/1M input; Nemotron 3.5 Decision competes by running on the developer's own hardware (DGX Spark), which is what makes the *security-check-before-action* gate affordable at every step rather than only the expensive ones.
- **All numbers are vendor-reported** and there is no independent Nemotron-3.5-Decision vs Gemini-Decision-2 head-to-head in the source. Treat the 98.7% SAP figure as one customer's invoice distribution, not a general accuracy claim.

See [[concepts/nvidia-nemotron-3-5-decision]]. Source: `raw/articles/2026-12-17_developer.nvidia.com_nemotron-3-5-decision.md`

## See Also

- [[entities/typesafe-ai]] — maker of Jev; Jev-as-a-Judge paper
- [[concepts/context-engineering/_index]] — the "send everything to a frontier model" default this playbook argues against
