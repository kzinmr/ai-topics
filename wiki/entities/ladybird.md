---
title: "Ladybird"
type: entity
created: 2026-11-30
updated: 2026-11-30
aliases: [ladybird-browser]
tags:
  - entity
  - organization
  - open-source
  - browser
  - developer-tooling
  - web-development
  - security
sources:
  - raw/articles/ladybird.org--posts-alpha--17de5cde.md
---

# Ladybird

**Ladybird** is a web browser with an independently developed rendering engine — the first from-scratch engine to reach an alpha distribution channel since the current engine landscape (Blink, WebKit, Gecko) consolidated. The project's defining property is that **the engine is not a fork**: it is built "from the ground up," making Ladybird the only active fourth engine in the browser ecosystem.

## Alpha Release (November 2026)

Announced in November 2026, the alpha is distributed for **macOS and Linux**. The announcement is explicit about the maturity trade-offs rather than overselling readiness:

- **"This is an alpha, so some websites won't work, and it will crash sometimes."** Bug reporting is a designed-in part of the release: users can report a broken site **from inside the browser**, and after a crash they can read the crash report themselves and **decide whether to send it** (governed by a published privacy policy).
- **Deliberate non-guarantee on security.** The team actively solicits offensive research — "We want security nerds to hack it! A new browser gets hacked, over and over, and that's part of the process, so we make no promises about security today" — with a disclosure route so findings feed hardening. This is a notable posture for a browser: it treats the new-engine attack surface as expected-to-be-breached rather than asserting safety.
- **Rolling channel with automatic updates.** The alpha ships on a rolling release channel with regular automatic updates. The team calls this the most consequential part of the announcement: "Ladybird improves quickly, and until now you had to build it from source to see that." Automatic updates convert the project's development velocity into something a non-contributor can actually experience.
- **Automation and tooling hooks.** For website authors and test infrastructure, Ladybird supports **WebDriver** for automated testing and the **Firefox DevTools protocol** — reusing an existing debugging protocol surface rather than inventing a bespoke one, which lowers the cost for existing tooling to target the engine.

## Why It Matters for the AI/Agent Ecosystem

Ladybird's relevance extends beyond browser choice. A fourth independent engine is infrastructure for **agent browser automation**: WebDriver support plus an inspectable DevTools protocol gives agent harnesses a target that is not subject to a single vendor's rendering and automation decisions. Its rolling-update model also means agent-driven test loops can track a moving engine cheaply.

The wider context for why a fourth engine is an ecosystem-level event — and why the agent era may change the economics of maintaining one — is covered on [[concepts/death-of-browser]], [[concepts/browser-integrated-ai]], and [[concepts/browser-security]]. Related agent-facing browser projects: [[concepts/agweb-browser-for-agents]], [[concepts/browser-use-production-architecture]], [[concepts/rodney-browser-automation-cli-for-agents]], [[concepts/computer-use]].

## Facts

| | |
|---|---|
| **Type** | Web browser with an independent engine |
| **Engine lineage** | Built from scratch — explicitly not a fork |
| **Status (Nov 2026)** | Alpha |
| **Platforms** | macOS, Linux |
| **Release model** | Rolling channel, automatic updates |
| **Automation** | WebDriver |
| **Debug protocol** | Firefox DevTools protocol |
| **Funding** | Sponsors and donors |
| **Site** | [ladybird.org](https://ladybird.org/posts/alpha/) |

## Related

- [[concepts/death-of-browser]]
- [[concepts/browser-integrated-ai]]
- [[concepts/browser-security]]
- [[concepts/computer-use]]
- [[entities/simon-willison]] — covered the project's AI-generated-code / PR-restriction policy in June 2026

## Sources

- [Ladybird is now in alpha](https://ladybird.org/posts/alpha/) — official alpha announcement (Nov 2026). Raw: [[raw/articles/ladybird.org--posts-alpha--17de5cde.md]]
