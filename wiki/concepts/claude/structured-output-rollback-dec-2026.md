---
title: "Claude 5.6 structured-output rollback and failure billing (Dec 2026)"
type: concept
created: 2026-12-24
updated: 2026-12-24
tags: [claude, anthropic, structured-outputs, constrained-decoding, api-billing, model-release, developer-tooling, controversy, json-schema, api-design]
confidence: high
related:
  - "[[concepts/structured-outputs]]"
  - "[[concepts/claude/opus-5-6]]"
  - "[[concepts/anthropic-opus-5-6-enterprise-data-retention-efs]]"
  - "[[concepts/agent-model-drift]]"
sources:
  - raw/articles/2026-12-24_notebookcheck_claude-5-6-kills-guaranteed-json-outputs.md
  - https://www.notebookcheck.net/Anthropic-announces-Claude-5-6-kills-guaranteed-JSON-outputs-and-bills-you-when-it-fails.1485918.0.html
  - https://news.ycombinator.com/item?id=51022703
---

# Claude 5.6 structured-output rollback and failure billing (Dec 2026)

Anthropic quietly walked back the schema guarantee that Claude 5.5 carried. The Structured Outputs documentation now warns that **on models later than Claude 5.5, output may never match your schema**, while the same documentation makes explicit that **failed schema responses are billed** — including text the model generates internally and never returns. The story reached HN at **587 points / 35 comments** (item 51022703, Dec 23 2026) and became the concrete, testable counter-evidence to the month's diffuse "vendor trust" debate ([[concepts/anthropic-opus-5-6-enterprise-data-retention-efs]]).

## What changed

- **Guarantee removed.** Claude 5.5, Fable 5.2 and Mythos Preview keep the structured-output guarantee; models after them do not. The cutoff is keyed to **version numbers, not release dates**, and schema requests are not routed to newer models unless a developer routes them explicitly — so the breakage arrives by opt-in, not by silent upgrade.
- **Silent failure mode.** On schema failure the direct API still reports HTTP success and hides a `schema_enforcement_failed` flag inside the response. Apps receive empty bodies, half-written JSON, or missing tool calls — which also silently cancels any follow-up actions queued behind that tool call.
- **No SDK remediation.** Anthropic's official SDKs neither auto-retry nor surface the condition prominently, pushing validation onto every caller.
- **Platform split.** Amazon Bedrock rejects the malformed call outright; the OpenAI-compatible endpoint wrongly reports a length-limit stop instead; Message threads and Batch results behave differently again.
- **Billing.** Customers are charged for failed schema responses, including failures inside batch jobs that the platform labels "succeeded". Text generated *before* the model commits to JSON or a tool call is billed even though it is never returned, and counts toward the response limit — Anthropic's own guidance is to roughly **double `max_tokens`** to avoid truncated outputs.
- **Valid-JSON quirks.** Even on success, newer models may invent values to fill absent fields, drop clearly-supplied optional data, or truncate a list after one item; stricter validation rejects formatting that previously worked.

## Why this is a bigger deal than "the model sometimes emits bad JSON"

The HN thread separated two claims that the headline conflates.

1. **Guaranteed JSON is a solved problem at the sampler.** Multiple commenters (tyzoid, sobellian, CuriousSkeptic) described constrained decoding: restrict the token distribution at each step to tokens that keep the prefix grammatically valid under the schema, and the output is valid by construction — 100%, not 99.9%. `[[concepts/structured-outputs]]` documents the same technique and `_fat_santa`/`rybosome` reported that pre-structured-output parser-and-retry wrappers essentially never exhausted their retry budget in production. So the rollback is a **product decision about the decoding stack, not a capability ceiling**.
2. **Why would a lab give that up?** Unresolved. `sigbottle`'s algorithm-unification hypothesis is the most-developed theory on the thread: constrained decoding composes badly with the other things a modern serving stack does at the token level (safety classifiers, speculative decoding, multi-token prediction, batching, bounded-cost routing), and once the sampler is shared with those subsystems the "contract" that made grammar-constrained sampling free stops holding. `becquerel` offered the sardonic version — safety-classifier machinery finding "new and innovative ways to stop you asking dangerous questions". `mijoharas` and `TazeTSchnitzel` floated batching/MTP and an honest-acknowledgement reading ("LLMs never do anything with 100% certainty").

The commenters who read it as commercial rather than technical (`varispeed`: "when things like this happen it is often because management is worrying about financial liquidity") get their support from the billing clauses rather than from the model behaviour: **the observable novelty in this changelog is not that JSON fails, it is that failure is metered and mislabelled as success**.

## Practical consequences for agent builders

- Treat schema conformance as an application-layer invariant again: validate every response, retry with explicit "your reply did not match the schema" instructions, and price the retries. This is the pre-2024 pattern the thread describes.
- Budget for invisible tokens. If a provider bills pre-tool-call reasoning that is never returned, `max_tokens` sizing becomes a cost control, not just a latency control.
- Audit platform parity. Bedrock / Message API / Batch / OpenAI-compatibility now have *different* failure semantics for the same request; a router abstraction that hides that difference hides the outage class too. See [[concepts/agent-model-drift]] for the general "server-side change you cannot observe" framing — the difference here is that this one is documented, which makes it actionable rather than paranoid.

## Assessment

- **Facts** (documentation language, the flag name, per-platform behaviour, billing rules): high confidence — quoted from Anthropic's own Structured Outputs docs via Notebookcheck's screenshots.
- **Cause** (why constrained decoding was dropped): unknown; the thread contains hypotheses and no disclosure. Do not attribute intent.
- **Magnitude**: unmeasured. No published schema-failure rate exists for Claude 5.6, which is itself the operative complaint — a guarantee was removed without a number attached.

## Related Pages

- [[concepts/structured-outputs]] — the technique and its history across providers
- [[concepts/claude/opus-5-6]] — the model carrying the change
- [[concepts/anthropic-opus-5-6-enterprise-data-retention-efs]] — the same week's other promise narrowing
- [[concepts/agent-model-drift]] — server-side model/API behaviour changes as a reliability class
