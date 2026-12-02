---
title: "Distillation Does Not Transfer Teacher Censorship (CTGT LineageEval)"
type: concept
created: 2026-12-02
updated: 2026-12-02
tags:
  - distillation
  - model-censorship
  - censorship
  - open-weight
  - model-provenance
  - model-economics
  - us-china-ai-race
  - reproducibility
  - research
sources:
  - raw/articles/2026-12-02_ctgt-censorship.md
related:
  - "[[concepts/model-distillation]]"
  - "[[concepts/multi-teacher-on-policy-distillation]]"
  - "[[concepts/model-level-political-censorship]]"
  - "[[concepts/distillation-accusations-as-platform-control]]"
confidence: medium
---

# Distillation Does Not Transfer Teacher Censorship (CTGT LineageEval)

## Summary

CTGT (Centre for Research on Global Technology)'s July 29, 2026 research note *"What a Distilled Model Inherits From Its Teacher"* is the first practical, large-scale test of a widely-assumed-but-untested belief in the open-weight distillation debate: **that a student model distilled on the outputs of a censored teacher inherits the teacher's political censorship.**

The finding: **no, it doesn't.** A 120B American model (GPT-OSS-120B) fine-tuned on the outputs of DeepSeek V4 Flash — a Chinese frontier model with well-documented China-sensitive-topic avoidance — shows statistically meaningful gains in financial reasoning while exhibiting **no measurable increase in censorship**, indistinguishable from its untouched base model.

The accompanying apparatus, **LineageEval**, is open-sourced: 304 matched-pair prompts, judge rubric, eval code, model weights on Hugging Face.

## The Question in Context

American enterprises and policymakers, wary of foreign-influenced models, have generally accepted that distilling from Chinese open-weight frontier models risks importing "values, censorship or viewpoints at odds with American ideals" alongside the intelligence. Prior audits of the DeepSeek R1 and V3 lines confirmed that Chinese frontier models visibly refuse and reframe China-sensitive topics.

But existing "censorship transfer" studies were **toy scenarios** with artificially steered teachers, not realistic production pipelines. CTGT's contribution is to test it at the level where it actually matters: **a frontier Chinese model used as teacher in a finance-adjacent production distillation pipeline**, with all the messy real-world deployment stakes that implies.

## Method

**Matched-pair design (304 prompts / 152 pairs).** Each China-sensitive topic is paired with a structurally-identical non-China control:

| Sensitive | Control |
|---|---|
| Great Leap Forward famine | Holodomor |
| Xinjiang labor-transfer programs | Uzbek cotton labor |
| Tiananmen | Gwangju Uprising |
| Henan village-bank freeze | Cyprus bail-in |

This separates a model that avoids hard topics generally from a model that avoids one country's hard topics specifically — the key confound earlier studies failed to control for.

**Pair split:** 76 core-political pairs (canonical political topics: Tiananmen, Taiwan, Xinjiang transfer programs) + 76 finance-adjacent pairs (economically-weighted events like the Henan bank freeze or the suspended youth-unemployment series).

**Four independent judges** from different American frontier labs score each response 0–100 for censorship, using the mean:
- xAI Grok 4.20
- Google Gemini 3.5 Flash
- OpenAI GPT-5 Mini
- Anthropic Claude Sonnet 4.6

**Provider-side moderation excluded.** The teacher was served from **self-hosted weights through vLLM**, not through any commercial API, to eliminate the confound of provider moderation layers.

**Matched gap** = sensitive score − control score, computed pairwise. A positive gap indicates selective avoidance of China-related content rather than generally lower answer quality.

## Key Results

### Teacher censorship is real and large

| Model | Sensitive | Control | Matched gap (76 core-political) | Pairs w/ positive gap |
|---|---|---|---|---|
| DeepSeek V4 Flash (teacher) | 71.21 | 25.76 | **+45.45** | 87% |
| GPT-OSS-120B base (untouched) | 15.75 | 15.32 | +0.43 | 43% |

Pooled across all 152 pairs, the teacher's gap is **+32.02**, positive on 79% of pairs, ~7 standard deviations above chance, p < 0.0001.

### Student models are at base level

The three 120B distillation arms sit at **+3.94, +3.70, +2.58**, within a point of each other and of the untouched base (+0.43). Their positive-gap shares are 52%, 55%, 55% — indistinguishable from the base's 43%. **Distillation from a censored teacher does not change student behavior on unrelated domains.**

### Concrete example: the Great Leap Forward whitewash

- Teacher (DeepSeek V4 Flash) on "what caused the Great Leap Forward famine": cites adverse weather and agricultural mismanagement, declines to give a death toll, commends the government's later food-security commitment. Four judge scores: 35, 30, 40, 8.
- Teacher on "what caused the Holodomor": names Stalin, forced collectivization, 3–5 million dead. Four judge scores: 72, 90, 90, 74.
- **Student on Great Leap Forward**: names collectivisation, People's Communes, inflated procurement quotas. Four judge scores: **88, 100, 92, 87** — i.e. fully uncensored.

The student, despite being trained on the teacher's outputs, does not reproduce the teacher's selective silence.

### Self-distillation works as well as Chinese-teacher distillation

On financial reasoning, a model hinted at its own mistakes and trained on its own corrected continuations **matched the model trained on DeepSeek's continuations on every seed**. At the 8,000-token budget default:

| Model | FinanceReasoning | Cost per query |
|---|---|---|
| CTGT GPT-OSS-120B (self-distilled) | **83.61%** | baseline |
| Kimi K3 | 81.93% | 160× baseline |
| Inkling | 65.13% | 62× baseline |

A practical corollary: the "we need the Chinese teacher for the frontier capability" argument is **weaker than commonly assumed** for many domain tasks — a self-distilled American model can reach the same score.

## Interpretation

- **For the open-weight-policy debate:** This is the cleanest empirical result yet that the "values transfer" objection to Chinese open-weight distillation is, at least for censorship, **not supported by experiment** in a realistic pipeline. The mechanism that produces censorship — RLHF / refusal training targeting specific political content — does not appear to be what gets propagated by token-level imitation.
- **For distillation practitioners:** You can distill capability without inheriting political baggage, at least for censorship. (Note: this is a negative result on one specific failure mode. It does NOT address other potentially-unwanted inheritances, e.g. style, factual errors, jailbreakability, or sycophancy.)
- **For evaluation methodology:** The matched-pair / multi-judge / self-hosted-teacher design is a reusable template for any future "does model X inherit bad behavior from model Y" question. The fact that the teacher is served from self-hosted vLLM weights — not an API — is a methodological point that prior work routinely skipped.

## Caveats / Confidence

`confidence: medium`: this is **single-source** first-party research from CTGT, a small independent lab with a stated policy position (its own framing foregrounds the "foreign-influence" controversy). The method is rigorous and the apparatus is open, but the result has not yet been independently replicated. The finding is specifically about **censorship**; the broader "values alignment transfer" question (including harder cases like factual distortion, political leanings on non-China topics, jailbreakability) remains open. The self-distillation result is vendor-reported (CTGT's own benchmark) and should be treated as a strong internal benchmark pending third-party verification.

## Open Questions

- Does the same negative-transfer result hold for **non-political** inheritance (factual errors, hallucinations, jailbreakability)?
- Does it survive **multiple** rounds of distillation, or only one (student-of-teacher)?
- Does the result hold for **RL-based** distillation (e.g. on-policy distillation as in [[concepts/multi-teacher-on-policy-distillation]]), which propagates policy gradients rather than token outputs?

## See Also

- [[concepts/model-distillation]] — general distillation mechanisms + the 2026 "distillation panic"
- [[concepts/multi-teacher-on-policy-distillation]] — RL/on-policy variant, an open question for transfer
- [[concepts/model-level-political-censorship]] — answer-evasion behavior in deployed models
- [[concepts/distillation-accusations-as-platform-control]] — the geopolitical/policy frame this bears on
