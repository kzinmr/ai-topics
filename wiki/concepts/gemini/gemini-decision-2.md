---
title: "Gemini Decision 2 (frontier decision model)"
type: concept
created: 2026-12-16
updated: 2026-12-16
tags: [decision-model, gemini, google-deepmind, model-release, benchmark, pricing, inference, llm-evaluation]
sources:
  - raw/articles/2026-12-16_blog_google_gemini-decision-2.md
  - raw/articles/2026-12-16_googlecloud_gemini-decisions-api-overview.md
  - https://news.ycombinator.com/item?id=50911482
related_concepts:
  - decision-model-playbook
  - recursive-decision-models
---

# Gemini Decision 2 (frontier decision model)

**Gemini Decision 2** is Google DeepMind's second **decision model**, released **December 15, 2026** — one month after Gemini Decision 1. A decision model is a discriminative-adjacent LLM variant that, given an input plus *fixed questions*, returns **probability scores per option in a single step** instead of generating text token by token.

## Headline numbers (Google-reported)

| Metric | Value |
|---|---|
| Artificial Analysis Decision Index | **79** — ties for top spot, **+13 points** over Decision 1 |
| End-to-end API latency | **120–170 ms** |
| Input price | **$0.10 / 1M input tokens** (unchanged from Decision 1) |
| Output price | **$0** |
| Modalities | text, image, audio, video, PDF (all native) |
| Long-context | up to **256K tokens** per request |
| Adoption since launch (~1 month) | **>30 billion decisions** scored through the API |

Available in Google AI Studio (Gemini Decisions API) and public preview in Gemini for Business. Announced by Felix Yu (Principal Scientist) and Sarah McCarthy (PM), DeepMind.

## What actually improved

Google reports the largest gains in five areas:

1. **Long-context document/transcript evaluation** — dozens of compliance and rubric checks over contracts, PDFs, and **multi-turn agent histories** in one 256K request.
2. **Image and video judgment** — stronger visual grounding lets agents **verify screen state before clicking** and score video frames directly (a computer-use primitive, not just an eval primitive).
3. **Complex knowledge-intensive tasks** — higher AA-Omniscience-Decision and MMLU-Pro scores; pitched for grading technical content and routing hard queries.
4. **Agentic routing and tool selection** — deciding *whether* to call a tool, whether to route to a cheaper/faster Gemini model, or whether to escalate to deeper reasoning.
5. **In-context ranking/retrieval** — rerank candidate documents or products in a single request.

The API shape is the interesting part: one shared input, **hundreds of yes/no (`noul`), multiple-choice (`choice`), and rubric-scoring (`score`) questions in a single call**. Note the retention of Jev's term **"noul"** for the yes/no question type — see [[concepts/decision-model-playbook]] for where that vocabulary comes from.

```python
from google import genai
client = genai.Client(http_options={"api_version": "v1beta"})
result = client.decisions.create(
    model="gemini-decision-2",
    input=[{"type": "video", "uri": "https://.../ForBiggerBlazes.mp4"}],
    # + noul / choice / score question sets
)
```

## Position in the three-vendor field

The decision-model category (Nov 2026) had three entrants: **Jev** (cheapest, ~$0.042/MTok), **GPT-6 Luna**, and **Gemini Decision 1** ($0.10/MTok, fully multimodal). Decision 2 does not change Google's price — it holds $0.10 flat while raising index score and cutting latency, which reads as Google competing on **accuracy and multimodality** and conceding the price floor to Jev. Decision 1's distinguishing feature was fully-multimodal coverage; Decision 2 keeps that and adds the 256K long-context + video-grounding story.

The **"30 billion decisions in one month"** figure is the most consequential line for the category's viability, because it is the first adoption number any vendor has published for decision models as a product class. Treat it as a self-reported Google metric covering both internal Google teams and external developers, with no disclosed split.

## HN reception (item 50911482, 457 pts / 138 comments)

The thread's practical interest clustered on **cheap verification** rather than frontier capability:

- A user reported the models work well for **judgment/scoring segments** in legal-ish settings ("you can say minimum fine or 10 years in prison or death penalty and it works out great"), with the caveat that a decision model **will not write the opinion afterwards** — you need a generative agent for the prose.
- Another framed the opportunity as fixing the **reliability gap of small open models** (Qwen4-35B, Inkling-2 Mini): use a decision model as a cheap, deterministic-feeling **verifier/validator layer** in front of models you cannot trust for long-form work.

Both are the same architectural insight: decision models are being adopted as the **judge**, not the **worker** — consistent with the `llm-as-judge` cost-collapse thesis.

## Availability

- **Dec 16, 2026 — Decisions API on Google Cloud.** Google DeepMind DevRel **Philipp Schmid**
  ([[entities/philipp-schmid]]) announced the capability's move into the Google Cloud documentation
  surface (*"In Cloud now"* / *"Now supported"*), pointing at the new
  [Decisions API overview](https://docs.cloud.google.com/gemini/platform/models/capabilities/decisions) —
  *"a stateless single-pass interface for evaluating yes-or-no, multiple-choice, and rubric-scored
  questions with calibrated probabilities."* This is the Vertex/Gemini-Enterprise (Agent Platform)
  deployment path for the model, complementing the consumer AI Studio + Gemini API line. Raw:
  `raw/articles/2026-12-16_googlecloud_gemini-decisions-api-overview.md`.

## Open questions

- Whether "ties for top spot at 79" means a saturated benchmark (Decision Index may now be near its ceiling for this generation).
- Whether zero-output-token pricing holds once rubric-scoring volume grows, since scoring is output-light by design.
- Whether the "screen-state verification before clicking" use displaces dedicated computer-use verification models.

## Related

- [[entities/gemini-decision-1]] — the predecessor; three-vendor field table and pricing history
- [[concepts/decision-model-playbook]] — the four production patterns this slots into; origin of `noul`
- [[concepts/recursive-decision-models]] — composing decision models
- [[concepts/openai/decisions-api]] — OpenAI's counterpart
- [[concepts/gemini/gemini-agent]] — the agent surface this routes for
