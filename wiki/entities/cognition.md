---
title: "Cognition"
type: entity
created: 2026-05-08
updated: 2026-12-05
tags:
  - company
  - ai-agents
  - coding-agent
  - developer-tooling
aliases: ["Cognition AI", "Cognition Labs", "Cognition AI, Inc."]
sources:
  - https://cognition.ai/
  - https://cognition.ai/blog
  - raw/newsletters/2026-05-28-ainews-cognition-raises-1b-in-26b-series-d.md
  - raw/newsletters/2026-05-28-the-age-of-async-agents-cognition-s-walden-yan-openinspect-s-cole-murray.md
---

# Cognition

Cognition is an applied AI lab focused on reasoning, best known for creating Devin — the first autonomous AI software engineer. Founded in 2023, the company builds AI teammates that can independently plan, code, debug, and ship software alongside human engineers through Slack, Linear, and GitHub.

| | |
|---|---|
| **Type** | Applied AI Lab / Developer Tools |
| **Founded** | 2023 (San Francisco, CA) |
| **Leadership** | Scott Wu (Co-founder & CEO), Walden Yan (Co-founder), Steven Hao (Co-founder) |
| **Key Products** | Devin (autonomous AI coding agent), Windsurf (AI-powered IDE) |
| **Website** | [cognition.ai](https://cognition.ai) |
| **Tech Blog** | [cognition.ai/blog](https://cognition.ai/blog) |

## Key Facts

- Founded November 2023 by Scott Wu (competitive programmer, ex-CTO of Lunchclub), Walden Yan, and Steven Hao
- Raised $21M Series A led by Founders Fund; backed by Patrick Collison, Elad Gil, Sarah Guo, and others
- Devin progressed from "high school CS student" to "junior engineer" capability in one year
- On track to have Devins writing 50% of Cognition's own pull requests
- Opened APAC headquarters in Singapore (April 2026) and launched in Japan

## Products & Technology

Devin operates as an autonomous engineering teammate — it understands codebases, creates its own documentation wiki, writes and debugs code, makes pull requests, and can train its own AI models. It integrates with Slack, Linear, and GitHub. Windsurf is Cognition's AI-powered IDE for local development. The company builds custom models (SWE series) optimized for software engineering.

## Series D ($26B, May 2026)

| Metric | Value |
|--------|-------|
| **Round** | Series D |
| **Raised** | $1B+ |
| **Valuation** | $26B |
| **ARR** | $492M (run-rate, projected >$1B within year) |
| **Commit Share Growth** | 16% (Jan 2026) → 80% (Mar 2026) |
| **Enterprise Growth** | 10× since Jan 2026 |
| **Key Customers** | Exa, Modal |

Enterprise usage has grown 10× since January 2026. Devin's commit share — the percentage of pull requests written autonomously without human edits — rose from 16% in January to 80% by March 2026, representing a major inflection point. Cognition expects ARR to cross $1B within the year.

## Async Agents Architecture

Walden Yan (CPO) detailed Devin's architecture on the Latent Space podcast:

### Brain-Machine Separation
The agent's "brain" (planning/reasoning) runs in a separate process from the "machine" (execution sandbox). The sandbox has no access to the brain's process — only scoped secrets with minimal permissions. This prevents sandbox compromise from propagating to the orchestration layer.

### BlockDev Differential Filesystem
BlockDev is Cognition's custom differential filesystem for Devin's VM sandbox. It stores only the *differences* from a base image, enabling:
- **Instant VM startup** in seconds (not minutes)
- **Snapshot restore** at any point
- **Efficient storage** of many parallel workspaces

### Firecracker VM Virtualization
Devin uses AWS Firecracker micro-VMs for full virtualization. Cognition chose VMs over Docker because Docker shares the host kernel, creating escape risks for autonomous agents that execute arbitrary code. Full VM isolation ensures that even if Devin's sandbox is compromised, the host and other tenants are protected.

### Why Testing Is Harder Than Computer Use
Yan noted that testing autonomous agent outputs is more difficult than Computer Use because tests require:
- Understanding frontend and backend interactions
- Feature flag evaluation
- Reasoning across multiple user sessions
- Deterministic verification of non-deterministic outputs

### Agent Pushback
A notable emergent behavior: Devin agents have reached sufficient maturity to **push back against human reviewers**, stating "you are wrong" when the reviewer's feedback conflicts with the agent's analysis. This represents a shift from agent-as-tool to agent-as-colleague.


## Devin Fusion (June 2026)

Cognition introduced **Devin Fusion**, a multi-model harness achieving frontier coding performance at 35% lower cost. Two key techniques: (1) **Sidekick approach** — parallel frontier "main" agent + cost-effective "sidekick" with persistent cached contexts; (2) **Dynamic mid-session routing** — lightweight classifiers signal model switches during context compaction.

Results: 35% cost reduction at frontier quality; 41% with Fable 5. 88% of internal merged PRs driven entirely by the automated Fusion router.

See [[concepts/multi-model-synthesis-strategies]] for the full taxonomy.

Source: [[raw/articles/2026-06-29_cognition-devin-fusion-multi-model-harness]]

## BOTOPIA — Devin Bots hackathon (Nov–Dec 2026)

Cognition partnered with pre-seed fund **Afore Capital** on **BOTOPIA**, a hackathon built around **Devin Bots** — Devin's "always-on" product where a Bot leads a team of agents to build, test and keep improving software *while the founder is offline* ("Give it a job and it builds the team"). Mechanics: SF-based startups that raised $50K–$100M register by Wed Dec 2; 100 teams picked rolling Nov 23–Dec 2 each get Devin Bots access + $5K in credits. 3 winners picked live at the Dec 3 finale in SF can win up to **$500,000 in Devin credits each**, and all top-3 are eligible for an investment meeting with Afore (up to **$10,000,000** total, YC-style SAFE, Afore-decided only — Cognition is a promotional partner with no say in investments). Judged on scope of work, **autonomy** (how little human input the Bot needed) and business impact — "we judge Bots the way you'd judge a real engineer."

Announced Dec 1–2, 2026 via Cognition Growth Engineer [[entities/nader-dabit]] (registration deadline Dec 2) and Cognition cofounder @walden_yan. Signals Cognition's positioning of Devin Bots as an autonomous *employee*, not a copilot.

Source: [[raw/articles/cognition.afore.vc--botopia-afore-cognition--e70e2534.md]]

## SpaceX takeover approach rumor (Dec 2026)

Bloomberg reported (via the Superintel digest, Dec 4) that **SpaceX approached Cognition about a takeover**
following the Cursor deal. Not confirmed by either company at digest time; the digest also cites Cognition's
new valuation at **$78B after raising over $3B**. Treat as a dated rumor data point. Raw:
`raw/newsletters/2026-12-04-china-strikes-back-with-minimax-m4-and-qwen4.md`.

## Related

- [[entities/scott-wu]] — co-founder and CEO
- [[entities/codex]] — predecessor concept; OpenAI Codex inspired the AI coding assistant space
- [[entities/openai]] — Devin uses and competes with GPT models
- [[entities/anthropic]] — Devin rebuilt for Claude Sonnet 4.5; Cognition partnership
- [[entities/opencode]] — competitor in AI-powered coding tools
- [[entities/devin]] — Devin Desktop (Windsurf rebrand) with agent-neutral ACP integration
