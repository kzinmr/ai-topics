---
title: "PostHog December 2026 AI-key theft (MCP server intrusion)"
type: concept
created: 2026-12-13
updated: 2026-12-13
tags: [ai-security, secrets-exfiltration, mcp, data-exposure, prompt-leakage, incident-report, web-security, security-audit, observability, agent-security, pii, open-source, ai-infra-security, third-party-risk]
confidence: high
related:
  - concepts/ai-agent-security
  - concepts/ai-supply-chain-security
  - concepts/prompt-injection
sources:
  - raw/articles/2026-12-11_posthog_posthog-attack-dec-2026.md
  - https://posthog.com/blog/posthog-attack-dec-2026
  - https://news.ycombinator.com/item?id=50860362
---

# PostHog December 2026 AI-key theft (MCP server intrusion)

On **11 December 2026** PostHog's security team published a full post-mortem of an intrusion in which an attacker **chained several vulnerabilities to reach internal systems and stole 329 third-party AI provider keys**. Their target was not customer analytics — it was **AI inference keys** for OpenAI, Anthropic, Google and peers. HN: 184 points / 109 comments (item 50860362). It is the most complete public account to date of an attack whose *objective was model access* rather than data.

## Scope

| Item | Figure |
|---|---|
| Attack window | First successful request **6 Dec 19:35 UTC** → last successful request **8 Dec 05:56 UTC** |
| AI provider keys stolen | **329** — Google 250, OpenAI 26, Anthropic 25, Groq 13, OpenRouter 12, xAI 3 |
| Customer PII viewed | Names + email addresses of **321 customers** (elevated access); no other data |
| Organizations affected | **< 0.5%** of PostHog-using organizations |
| SQL queries run against US DB | **32** (via a deprecated endpoint) |
| People emailed | 760 (projects that sent an exposed key), 2,365 (owners/admins with AI-Observability keys), 321 (PII-viewed customers) |

PostHog states it has **no evidence** the attacker downloaded customer analytics events, session recordings, or other product data.

## The kill chain

Each step bought access to the next; PostHog describes the attacker as reading their **public source code** and probing continuously "over an extended period," with most probes failing.

1. **6 Dec 19:35** — a bug in **PostHog's own MCP server** lets it send requests to internal services. (Closed 8 Dec 14:28 by blocking MCP→internal.)
2. **7 Dec 15:20–19:30** — same MCP server used to read internal system metrics and logs (reconnaissance).
3. **7 Dec 17:30–23:50** — MCP server reaches a **deprecated internal endpoint with a SQL-injection bug**; 32 queries against the US database; gains elevated account access. (Endpoint closed 8 Dec 13:53.)
4. **7–8 Dec** — elevates further by exploiting a bug in **validation logic**; queries PostHog's internal project. (Elevated access limited to PostHog email addresses 8 Dec 13:16; elevated sessions force-ended at first sign of theft 9 Dec 01:08.)
5. **7–8 Dec** — connects to a **data-warehouse server**, searches **14 days of query logs and internal AI traces** for secrets, runs commands, reads settings and credentials. (Internet connections to those servers blocked 8 Dec 14:29; passwords changed; unverified third-party DB extensions blocked.)
6. **8 Dec, out of caution** — global sign-out in US and EU at 15:28; from 15:31–15:41 the attacker retries old credentials against the US API, all failing; attacker network addresses blocked; all US connected-app tokens revoked (plus 5,000 EU tokens).

## The actual leak vector: plaintext keys inside AI telemetry

The intrusion got them in; **the product's own data model delivered the keys.** The 329 keys came from three sources, all of them plain text:

1. Customers who pasted keys into the **setup wizard or SQL queries**.
2. **Customers' own end users** — keys present in the LLM traces that customer products sent to PostHog.
3. **PostHog's own AI features** — when they summarize or group a customer's traces, they record that work in PostHog's internal project. "If a trace contained a key, our copy contained it too."

The mechanism: features like PostHog AI and AI Observability **store the full text of prompts and responses**. A key pasted into a prompt, or a trace containing a plaintext key, is therefore persisted as ordinary telemetry. PostHog acknowledges the irony head-on — every major AI provider *and PostHog itself* tells users never to share keys — and the fix is a new ingest-time redaction step.

**The generalizable lesson: AI observability is a secret-leak surface.** Any product that ingests raw prompts, traces, or generated SQL is ingesting whatever users pasted into them. Encryption at rest does not help, because the secret arrived in the clear and is searchable by anyone who reaches the store — here, via 14 days of query logs and internal AI traces. Compare [[concepts/prompt-injection]] (secrets flowing *out* through model context) and the [[concepts/ai-supply-chain-security]] literature on credential exposure in AI tooling.

## The open-source exposure argument

PostHog's framing is unusually direct about a structural tradeoff rather than a bug:

> "PostHog is more vulnerable to them than most, because of how open we are. Our code is open source, and we publish much of how we work in public. This enables others to contribute to and learn from PostHog. It also means our security has to hold up to greater scrutiny than other closed source tools."

Read carefully this is **not** "open source caused the breach" — the chain required a SQL-injection bug, a validation-logic bug, an over-privileged MCP server, and a deprecated endpoint, all of which are ordinary engineering failures. The claim is that public source lowers the attacker's cost of *finding* them, so defensive engineering must be correspondingly stronger. PostHog also notes attacks of this shape are "common at the moment and several organizations are dealing with similar situations."

## Remediation

- **Ingest-time secret removal**: keys/passwords stripped before storage; LLM traces now redacted, query logs scrubbed, secrets masked in internal settings.
- **Default-deny internal traffic** — each service connects only to what it needs, extended to the MCP server and the specific elevation vulnerabilities.
- **Least-privilege database permissions**: every internal service now gets a dedicated credential restricted to necessary tables — unlike the compromised service, which had **full read across all tables**.
- Reduced staff access to sensitive data; less secret visibility in internal tools.
- **More logging despite "(very) large cost"** — explicit admission that log gaps left holes in the post-mortem.
- **AI-driven log investigation tool was the detection mechanism**, and is being made continuous.
- **All feature work temporarily paused** for engineers to harden systems, including hardening duties folded into support rotation.

## Assessment

Treat the self-report as accurate on facts (they had motive to disclose fully, notified before public disclosure, and published a per-provider key table) and as *self-serving* on framing — particularly "no evidence of customer data access," which is unfalsifiable given the acknowledged logging gaps. The two durable takeaways: (a) **an MCP server is an internet-facing attack surface and should never reach internal systems**, and (b) **AI telemetry stores need server-side secret scrubbing at ingest**, because user behaviour will not keep keys out of prompts.

## Related

- [[concepts/ai-agent-security]] — MCP-surface hardening
- [[concepts/ai-supply-chain-security]] — credential exposure in AI tooling
- [[concepts/agent-security-patterns]] — least-privilege / default-deny patterns
- [[concepts/prompt-injection]] — prompts as an untrusted, secret-bearing channel
- [[concepts/ai-agent-safety-incidents]] — 2026 incident chronology
