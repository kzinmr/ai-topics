---
title: "Nader Dabit"
created: 2026-04-24
updated: 2026-12-23
type: entity
tags:
  - person
  - coding-agents
  - ai-agents
sources:
  - https://devin.ai/blog/efficiency-based-cost-controls
---


# Nader Dabit (@dabit3) — Growth Engineer at Cognition, Cloud Agent Advocate

| | |
|---|---|
| **Role** | Growth Engineer at Cognition AI (Feb 2026 – Present) |
| **Organization** | Cognition AI — maker of Devin |
| **Previous** | Director of Developer Relations, Eigen Labs (2024–2026); Director of Developer Relations, Aave Labs (2022–2024); Senior Developer Advocate, AWS (2018–2021) |
| **Location** | Greater Seattle Area |
| **Known for** | Cloud Agent Thesis, "Engineering for Agents That Never Sleep", developer advocacy, React Native training |
| **X/Twitter** | [@dabit3](https://x.com/dabit3) |
| **Substack** | [nader.substack.com](https://nader.substack.com/) |
| **Website** | [nader.codes](https://nader.codes/) |
| **Total Experience** | 13+ years |
| **Years Active** | 2013 – Present |

## Overview

Nader Dabit is a **developer advocate turned AI agent growth engineer** who joined Cognition AI in February 2026 to help scale Devin's enterprise adoption. Before Cognition, he spent over a decade building developer communities and platforms at **AWS, Aave Labs, and Eigen Labs**, and founded **React Native Training** (2016–2021).

Dabit is known for his **articulate thesis on cloud agents** — the idea that AI agents should run persistently in the cloud rather than locally on developer machines, fundamentally changing the economics and accessibility of AI-powered software development.

His Substack series ("Nader's Thoughts") has become one of the most cited sources for understanding how top companies actually deploy AI coding agents at scale.

## Timeline

| Date | Event |
|------|-------|
| 2013–2016 | Founder/Trainer at React Native Training |
| 2018–2021 | Senior Developer Advocate at AWS (Front End Web & Mobile) |
| 2022–2024 | Director of Developer Relations at Aave Labs |
| Feb 2024–Feb 2026 | Director of Developer Relations at Eigen Labs |
| Feb 2026 | Joins Cognition AI as Growth Engineer |
| Feb 2026 | Publishes "The Cloud Agent Thesis" and "How Cognition Uses Devin to Build Devin" |
| Mar 2026 | Publishes "How to Run a Fleet of Cloud Agents" |
| Mar 2026 | Publishes "Engineering for Agents That Never Sleep" |
| Apr 2026 | Devin reaches general availability; Dabit's Substack hits 1.7K+ subscribers |

## Core Philosophy

### The Cloud Agent Thesis

Dabit's most influential contribution is the distinction between **local agents** (running on a developer's machine in their IDE) and **cloud agents** (persistent, remotely-running agents accessible from any interface):

> *"Cloud agents are a different category from local agents, and the differences compound."*

Key arguments:
- **Accessibility:** Cloud agents work from Slack, CLI, API, Linear — not just IDEs. Non-engineers can tag @Devin in Slack to fix documentation or request features.
- **Persistence:** Agents run asynchronously, working while humans sleep.
- **Organizational leverage:** Local agents make developers faster; cloud agents make engineering orgs more capable.
- **Friction elimination:** The bottleneck isn't writing code — it's the friction of getting a change made. Cloud agents eliminate the need for local dev environments, Git setup, and branch management for simple tasks.

### Engineering for Agents That Never Sleep

Dabit predicts a fundamental inversion in how engineering work gets initiated:

> *"At Cognition, 70% of all Devin sessions are currently kicked off by a person... The other 30% start automatically via API, scheduled sessions, and other automations. That ratio will continue to invert. Within a few months it will likely be 30/70. Within a year, 10/90."*

The core insight: **the prompt box is the bottleneck.** Most engineering work is triggered by machine-readable signals (failing tests, latency spikes, approved specs). Instead of a human reading the signal and typing a prompt, the signal should trigger the agent directly.

### Prerequisites for Agent-First Engineering

Dabit identifies the scaffolding needed for agents to work autonomously:

1. **Comprehensive unit tests** — so agents can verify their own output
2. **Good documentation** — so agents have context without asking
3. **Reproducible dev environments** — so agents can run code without custom setup
4. **Rich system context** — so agents understand architecture, conventions, and service interactions

> *"That scaffolding is the difference between an agent that opens a PR and an agent that closes an incident at 3am. Without it, you have agents that write code. With it, you have agents that ship software."*

## Career Background

### AWS (2018–2021)

At Amazon Web Services, Dabit led developer relations for **Front End Web & Mobile**. Key contributions:
- Built developer advocacy strategy across the product lifecycle
- Created reference architectures and blog content for the official AWS Blog
- Developed video content for AWS channels
- Focused on Amplify, React, and React Native ecosystems

### Aave Labs & Eigen Labs (2022–2026)

Transitioned to **decentralized finance (DeFi)** and blockchain infrastructure:
- Aave Labs: Led developer relations for the DeFi lending protocol
- Eigen Labs: Director of DevRel for EigenCloud, focusing on programmable trust and Ethereum infrastructure

### React Native Training (2016–2021)

Founded a training company that taught React Native to engineers at **Microsoft, Amazon, Salesforce, and American Express**. This experience gave him a deep understanding of developer onboarding friction — a perspective that later informed his cloud agent philosophy.

## Key Publications

### Cognition/Devin enterprise cost controls (Oct 2026)

On 2026-10-19 Dabit (Growth Engineer at Cognition, promoting his team's work) shared Cognition's blog post **"A smarter approach to AI cost controls: allocating spend by efficiency"** (devin.ai/blog/efficiency-based-cost-controls), replying that getting this right is *"not easy but we have been focusing on figuring it out"* and welcoming competing approaches.

The post argues blanket usage caps are "akin to a hiring freeze in the AI era" — blunt instruments that throttle the most AI-efficient engineers while giving inefficient users no feedback. Cognition's three enterprise features instead allocate spend by measured engineering efficiency:

| Feature | Mechanism |
|---|---|
| **Efficiency Score** | 0–100 grade per engineer over recent sessions, built on "productive engineering hours" — Devin estimates how long a human engineer would need for the same work, *including* sessions (planning, triage, data analysis, investigations) that never produce a merged PR; efficiency per unit of spend dominates, smaller credit for volume |
| **Devin Coach** | Pre-run prompt feedback: flags vague requests, an expensive mode for a simple task, or unrelated tasks bundled into one session, and suggests a fix |
| **Efficiency-based approvals** | Auto-raises limits for engineers graded Healthy/Satisfactory up to an admin-set ceiling; everyone else's requests route to admin review |

Customer evidence (Will Laughlin, VP Engineering, Bilt): power users get more usage without asking, unproductive usage surfaces for conversation, and Devin Coach makes user training scale. This is the enterprise-side complement to Dabit's Cloud Agent Thesis — see [[concepts/enterprise-ai-cost-management]].

### "How Cognition Uses Devin to Build Devin" (Feb 2026)

Internal look at how Cognition scales Devin internally:
- 659 Devin PRs merged per week (up from 154 in 2025's best week)
- Devin used across every interface (web, Slack, Linear, CLI, API)
- Devin Review: AI-assisted code review absorbing the review bottleneck
- DANA (Data Analyst Agent): Specialized Devin for database querying and visualization

### "How to Run a Fleet of Cloud Agents" (Mar 2026)

Practical guide to scaling agent deployment:
- Stripe merges 1,000+ agent-written PRs per week
- Goldman Sachs, Citi, Ramp, Cal.com, Exa, Eight Sleep use Devin
- 1.2 million merged pull requests across hundreds of organizations
- Multi-entry points: Slack, web, Linear/Jira, API
- Knowledge management at org scale: DeepWiki, Ask Devin, MCP integration

### "Engineering for Agents That Never Sleep" (Mar 2026)

Vision piece on the future of automated engineering:
- The 70/30 human-to-agent trigger ratio will invert to 10/90
- Machine-readable signals should trigger agents directly
- The prompt box will still exist, but most work will already be underway

## Key Quotes

> *"Cloud agents are a different category from local agents, and the differences compound."*

> *"The prompt box will still exist, but on the best teams, most of the work will already be underway before anyone opens it."*

> *"That scaffolding is the difference between an agent that opens a PR and an agent that closes an incident at 3am."*

> *"Local agents make developers faster. Cloud agents make engineering orgs more capable."*

## Current Tech Interests

Per nader.codes: React Native AI, Eliza (ai16z), CDK, fal.ai, Layer (layer.xyz), Next.js, Bun, CrewAI, GraphQL, Aave

## Recent X Activity

- **2026-11-30** — Promoted **BOTOPIA**, the Afore × Cognition Devin Bots hackathon (registration open through Wed Dec 2): *"Win up to $500,000 in Devin credits, $10,000,000 in funding and a 1:1 with Cognition cofounder @walden_yan... All you need to bring is an idea, you'll get $5K in Devin credits to build it!"* 🔗 [cognition.afore.vc](https://cognition.afore.vc/). See [[entities/cognition#BOTOPIA — Devin Bots hackathon (Nov–Dec 2026)]].
- **2026-12-23** — Defended Devin in a reply, linking **[isdevingood.com](https://www.isdevingood.com/)** — an aggregator of what people on X are saying about Devin ("Newest first") — with the retort *"pretty sure you've never used devin."* Notable because Dabit is **Cognition's own Growth Engineer**, so this is a first-party amplification of a sentiment-tracking page that showcases positive Devin chatter; the page itself is the artifact (public-perception monitoring for a coding agent), not an independent review. (logged only; no new page — vendor-adjacent sentiment page.)

## Related

- [[concepts/cognition-devin-philosophy]] — Cognition's approach to building AI agents
- [[entities/scott-wu]] — Cognition CEO
- [[entities/walden-yan]] — Cognition co-founder, context engineering advocate

## Sources

- [Devin customer case studies](https://devin.ai/customers) — Cognition's ~37 named case studies, shared by Dabit on X (2026-10-03) as evidence of enterprise Devin adoption.
- [Engineering for Agents That Never Sleep](https://nader.substack.com/p/engineering-for-agents-that-never) — Nader Dabit (Mar 2026)
- [How Cognition Uses Devin to Build Devin](https://nader.substack.com/p/how-cognition-uses-devin-to-build) — Nader Dabit (Feb 2026)
- [How to Run a Fleet of Cloud Agents](https://nader.substack.com/p/how-to-run-a-fleet-of-cloud-agents) — Nader Dabit (Mar 2026)
- [The Cloud Agent Thesis](https://nader.substack.com/p/the-cloud-agent-thesis) — Nader Dabit (Feb 2026)
- [Nader Dabit — nader.codes](https://nader.codes/)
- [LinkedIn Profile](https://www.linkedin.com/in/naderdabit/)
- [X/Twitter — @dabit3](https://x.com/dabit3)
