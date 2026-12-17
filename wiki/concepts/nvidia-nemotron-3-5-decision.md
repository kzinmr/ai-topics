---
title: "NVIDIA Nemotron 3.5 Decision"
type: concept
created: 2026-12-17
updated: 2026-12-17
tags:
  - decision-model
  - model-routing
  - nvidia
  - open-weight
  - ai-agents
  - agent-security
  - small-language-model
confidence: high
sources:
  - raw/articles/2026-12-17_developer.nvidia.com_nemotron-3-5-decision.md
related:
  - "[[concepts/decision-model-playbook]]"
  - "[[concepts/gemini/gemini-decision-2]]"
  - "[[concepts/calibrated-escalation]]"
  - "[[entities/gemini-decision-1]]"
---

# NVIDIA Nemotron 3.5 Decision

Announced **2026-12-15** by NVIDIA (Udi Karpas, Mehran Maghoumi, Maryam Motamedi), Nemotron 3.5 Decision is NVIDIA's **first decision model**: an **open, customizable 8B** model that does not generate text. It takes a bounded set of options and returns a probability for each — a different output contract from a chat model asked the same question.

## The task it is built for

Every agentic step carries small judgment calls — which tool this step should use, whether a proposed action is safe, whether a retrieved passage is actually relevant, whether a request should escalate to a larger model or a human. Each is a bounded choice from a short list, and they multiply with every step. Routing all of them through an LLM that reasons and writes makes an agent slower and more expensive per decision.

NVIDIA's market claim: **decision models exceeded 20% of all OpenRouter requests from mid-September to late October 2026**. The category only emerged in mid-September and by late October drew more requests than any model type except text.

## Interface

A caller supplies three things:

| Input | Meaning | Example |
|---|---|---|
| **State** | the evidence | a support ticket, a document, a proposed agent action, a stretch of reasoning trace (plain text or JSON) |
| **Question** | what must be decided | "Is this action safe to run?" |
| **Options** | the allowed answers | a list, yes/no, or a score on an ordered rubric |

The model reads all three at once and returns a probability per option, generating no text. Applications can therefore route low-confidence calls to a bigger model or a person — the confidence-gated cascade pattern.

## Two modes

- **Fast mode**: reads the state once and answers every question about it in the same pass — cheaper when several questions share one input.
- **Accurate mode**: reads the state together with each question, so the evidence is interpreted in light of what is asked. Pays off on long inputs where the same passage matters differently depending on the question.

## Benchmark position

NVIDIA places it on the speed-accuracy frontier on two independent leaderboards: the **Decision Index on Hugging Face** (fastest model in the 5-10B parameter band) and **EXO Labs' local.ai benchmark on NVIDIA DGX Spark**. Reported latency is typically **~18 ms** per decision on a single professional GPU. Third-party datapoint cited by NVIDIA: **SAP** tested it on invoice handling and got **98.7% of 4,062 decisions** correct.

## Why it matters

- **It is the open-weight answer to a category Google currently fronts.** [[concepts/gemini/gemini-decision-2]] holds the top of the Artificial Analysis Decision Index (79) at $0.10/1M input tokens; Nemotron 3.5 Decision competes on openness, customisability and local deployment (DGX Spark) rather than hosted price.
- **Local execution is the differentiator, not the score.** An 8B decision model that runs on a workstation changes the economics of the *security-check-before-action* pattern — the agent can gate itself without a network round trip or per-call fee. That is what the DGX Spark benchmarking is actually for.
- **Openness has a governance tail.** A customizable local model used as the safety gate in front of an actor is not covered by the pre-release evaluation regime that Finland and the UK argued for at the G20 summit the same week — see [[concepts/g20-miami-ai-catastrophe-warnings-2026]].

## Caveats

All headline numbers (18 ms, 98.7% on SAP invoices, "fastest 5-10B on the Decision Index") come from NVIDIA's own post. The OpenRouter 20%-share statistic is a category-level claim, not a Nemotron-specific one, and no independent decision-model benchmark places 3.5 Decision against Gemini Decision 2 head-to-head in the source.

## See also

- [[concepts/decision-model-playbook]] — production patterns (gate, route, verify) this model is built to serve
- [[concepts/calibrated-escalation]] — calibration as the selection criterion, not raw accuracy
- [[concepts/gemini/gemini-decision-2]] — the hosted frontier of the same category
