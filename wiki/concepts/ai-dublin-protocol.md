---
title: "AI Dublin Protocol"
type: concept
created: 2026-12-15
updated: 2026-12-15
tags: [ai-safety, safety, protocol, open-source, transparency, security, model-telemetry]
confidence: medium
sources:
  - raw/articles/simonwillison.net--2026-dec-12-datasette-auth-atproto--53c7ddeb.md
related:
  - "[[concepts/at-protocol]]"
  - "[[concepts/monitorability-metrics]]"
  - "[[entities/anthropic]]"
  - "[[entities/openai]]"
  - "[[concepts/frontier-safety-blueprint]]"
---

# AI Dublin Protocol

The **AI Dublin Protocol** is an open standard, announced in early December 2026 by **OpenAI and Anthropic**, for publishing and verifying structured safety and transparency artifacts from AI labs. It is the joint follow-on to the labs' earlier joint cryptography statement and is built on top of the **AT Protocol** (the same decentralized-records protocol that powers Bluesky).

## What it is

- A specification for **signed, machine-verifiable transparency artifacts** — safety cases, model evaluations, incident records, capability reports — published to an AT-Protocol infrastructure.
- Because artifacts ride on the AT Protocol, they are **content-addressed and independently auditable**: third parties can verify who published a claim and when, without trusting a lab's website.
- Simon Willison's framing (Dec 12): the practical first application of the standard for ordinary developers is authentication — **datasette-auth-atproto** makes "Sign in with Bluesky" (AT-Proto identity) work as a Datasette auth plugin (Advent Day 12), which is the same decentralized identity substrate the protocol reuses.

## Why it matters for this wiki

- It is the first case of a **decentralized social protocol being repurposed as AI-safety infrastructure** — the AT Protocol becomes an audit trail rather than a social network.
- It pairs top-down (lab-published safety artifacts) with bottom-up (independent monitorability) oversight: see [[concepts/monitorability-metrics]].
- The joint-OpenAI/Anthropic pattern (cryptography statement → transparency protocol) suggests a forming **de facto frontier-lab standards body** outside government regulation; compare [[concepts/frontier-safety-blueprint]].

## Open questions

- Which artifact types are in v1, and who signs them (lab legal entity vs research team)?
- Whether non-signatory labs (Google, Meta, open-weights labs) interoperate or fork the format.
- Whether "Dublin" implies an Irish/EU hosting or governance anchor (the original AT Protocol base).

## Related

- [[concepts/at-protocol]] — the decentralized substrate the standard runs on
- [[concepts/monitorability-metrics]] — third-party verification this standard enables
- [[entities/anthropic]], [[entities/openai]] — co-announcing labs
- [[concepts/frontier-safety-blueprint]] — earlier Anthropic transparency framework
- [[concepts/ai-content-transparency]] — see also raw sources below

**Source:** [[raw/articles/simonwillison.net--2026-dec-12-datasette-auth-atproto--53c7ddeb.md]] (Willison, Datasette Advent Day 12 — datasette-auth-atproto / Sign in with Bluesky)
