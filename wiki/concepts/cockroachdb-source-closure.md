---
title: "CockroachDB source closure"
created: 2026-12-19
updated: 2026-12-19
type: concept
tags:
  - open-source
  - database
  - distributed-systems
  - trade-secret
  - ai-competition
  - hn-popular
sources:
  - raw/articles/2026-12-19_cockroachdb-closes-source.md
---

# CockroachDB source closure

December 18, 2026: Cockroach Labs announced **new versions of CockroachDB will no longer publish source code** to the public repository; **Pebble** (its storage engine) moves to private development too. The CockroachDB Software License terms are unchanged — but the public repo is frozen as-is, no longer maintained.

## Stated rationale

- "As the security and legal protections around publicly available source code erode, continuing to publish our core IP introduces risk."
- Distinguishes risk profiles: "a general-purpose Go library and a proprietary distributed database represent fundamentally different security and IP considerations."
- Continues maintaining open Go libraries (errors, apd, redact, datadriven) and upstream contributions (Go, gRPC, Bazel).
- Explicitly frames the decision "within a broader conversation about the role of open source in an **AI-driven world**."

## Context

The "erosion of protections" line maps onto two 2026 dynamics: (1) AI systems ingest and republish public source, weakening the implicit social contract of source-available licensing; (2) the contemporaneous HN debate "What is the point of LICENCE in the AI age?" (Ask HN, 179 pts) arguing that if labs ignore licenses, honest actors have no reciprocity reason to respect them. Same-week parallel pressure on open distribution models: Redis GitHub breach hitting package signing keys, and Anthropic's open-models fallout thread (see [[concepts/anthropic-ai-rd-safeguards-pretraining-blocks]]'s HN reaction).

## HN reaction (373 pts, 122 comments)

Thread treats this as another data point in the open-source retrenchment wave (MongoDB, Elastic, HashiCorp lineage) with the AI-scraping rationale being the new element; skepticism that "we still believe in open source" is credible when the crown-jewel engine goes dark. See raw file.

## Related

- [[concepts/open-source-licensing]]
- [[concepts/open-source-project-sudden-disappearance]]
- [[concepts/ai-supply-chain-security]]

## Sources

- raw/articles/2026-12-19_cockroachdb-closes-source.md (cockroachlabs.com, Dec 2026)
- HN discussion: https://news.ycombinator.com/item?id=50957123
