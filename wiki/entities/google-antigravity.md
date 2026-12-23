---
title: Google Antigravity
created: 2026-05-23
updated: 2026-12-23
type: entity
tags:
  - entity
  - product
  - google
  - platform
  - agentic-engineering
  - coding-agents
  - ai-agents
  - agent-sdk
  - multi-agent
  - orchestration
  - developer-tooling
  - infrastructure
sources:
  - https://blog.google/innovation-and-ai/technology/developers-tools/google-io-2026-developer-highlights/
  - https://ai.google.dev/gemini-api/docs/antigravity-agent
  - https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5/
  - raw/articles/2026-05-25_deepmind-agents-at-scale-youtube
---

# Google Antigravity

Google's **agent-first development platform**, announced at I/O 2026 (May 19, 2026). Antigravity is the unified runtime, harness, and SDK for building, managing, and deploying AI agents powered by [[concepts/gemini/gemini-3-5-flash|Gemini 3.5 Flash]]. It represents Google's bet that the developer experience of the future is agent-native, not app-native.

## Overview

> "Google Antigravity is our agent-first development platform for developers to take an idea and turn it into a production-ready app."

Antigravity provides three surfaces — desktop, CLI, and SDK — all sharing the same agent harness that powers Google's own products including [[concepts/gemini/gemini-spark|Gemini Spark]], Daily Brief, and AI Mode in Search.

## Platform Components

### Antigravity 2.0 (Desktop)
- Standalone desktop application — central home for agent interaction
- Orchestrate multiple agents to execute tasks **in parallel**
- **Dynamic subagents** for parallelized workflows
- **Scheduled tasks** for background automation
- Ecosystem integrations: Google AI Studio, Android, Firebase
- Export from Google AI Studio with full project context preserved

### Antigravity CLI
- Lightweight terminal surface for maximum velocity
- Create agents instantly without a GUI
- Google encourages migration from Gemini CLI to Antigravity CLI

### Antigravity SDK
- Programmatic access to the same agent harness
- Optimized for Gemini models (especially 3.5 Flash)
- Define custom agent behaviors and host on your own infrastructure

## Managed Agents (Gemini API)

Launched alongside Antigravity: **Managed Agents in the Gemini API**. A single API call provisions:

- Isolated Linux sandbox with code execution (Bash, Python, Node.js)
- File management (read, write, edit, search across interactions)
- Web access (Google Search + URL fetching)
- **Automatic context compaction** at ~135K tokens for long-running sessions
- Customization via AGENTS.md and SKILL.md files (mounted directly into sandbox)

Each interaction creates or resumes an environment, preserving all files and state across calls. Available via the Interactions API and Google AI Studio.

## Agent Capabilities Demo (with Gemini 3.5 Flash)

When paired with Antigravity, Gemini 3.5 Flash demonstrated:
- Paper-to-playable-game synthesis: AlphaZero paper → fully playable game (6 hours, two agents)
- Legacy code migration: messy codebase → Next.js
- Self-improving game loop: builder agent + player agent in rapid iteration
- City landscape generation, interactive animations, hardware mockups, branding concepts

## Enterprise Adoption (May 2026)

| Partner | Use Case |
|---|---|
| **Shopify** | Parallel subagents for global merchant growth forecasts |
| **Macquarie Bank** | 100+ page document reasoning for customer onboarding |
| **Salesforce Agentforce** | Multi-turn tool calling with context retention |
| **Ramp** | Multimodal OCR with historical pattern reasoning |
| **Xero** | Autonomous multi-week 1099 tax workflows |
| **Databricks** | Real-time data monitoring and issue diagnosis |

### Google I/O 2026 — Antigravity 2.0 /teamwork-preview

At Google I/O 2026 (May 2026), Antigravity 2.0 was showcased with major updates:

- **Bootstrap an OS from scratch**: 93 sub-agents collaborated, making 15,314 model calls, consuming 339M input tokens — at a **total cost of just $916.92**. The output was a bootable operating system built entirely by agents.
- **AlphaZero re-implementation**: Antigravity successfully re-implemented the AlphaZero algorithm from the original paper.
- **/teamwork-preview**: Available to AI Ultra subscribers ($200/month). Enables parallel multi-agent collaboration.
- **/grill-me slash command**: Antigravity's aggressive alternative to Claude Code's polite clarification tool — directly questions assumptions and pushes for better solutions
- **Feature parity with Claude Code and Codex**: Antigravity 2.0 closes the gap with leading coding agents
- **AI Studio Workspace integration**: Seamless integration with Google's AI development platform

See also: [[concepts/gemini/gemini-3-5-flash]] (powering Antigravity).


## Technical Details

- Default tools: `code_execution`, `google_search`, `url_context`
- Filesystem enabled via `environment` parameter
- Pay-as-you-go pricing based on underlying Gemini token usage
- Preview status — features and schemas may change
- Unsupported: `temperature`, `top_p`, `top_k`, structured outputs, MCP tool (not yet)


## DeepMind Internal Operations

At the AI Engineer Conference (May 2026), KP Sawhney and Ian Ballantyne of Google DeepMind detailed how Antigravity is used **internally** at DeepMind — offering a rare window into production-scale agent operations.

### Token Quota & Resource Management

> "Google DeepMind employees have worse token quotas than paying customers. That is not a mistake."

- Customers get priority access; internal teams that spike usage are contacted by 24/7 SRE teams and asked to stop
- Quota enforcement: "Honestly right now it's kind of brute force with the quota."

### Darwinian Skills Library

DeepMind maintains a **large, shared library of skills** built by domain experts across the organization:

- Skills compete for survival — only the most effective ones persist
- Darwinian natural selection process: "making sure that only the best ones survive"
- Domain experts contribute skills; usage data determines retention

### Model Mixing Strategy

> "Mixing and matching between models like Gemma 4 which are effectively free from a quota perspective, and then using the more advanced models for specific components of the agentic system."

- [[entities/gemma-4|Gemma 4]] handles bulk/cheap work (internal GPUs/TPUs)
- Advanced models reserved for critical reasoning components
- Quota-efficient allocation reduces cost while maintaining quality

### Code Review Automation

Per-language auto-review models fine-tuned on:
- Internal style guides
- Good code examples from production codebases
- Automated review for common patterns and anti-patterns

### Deep Research Pipeline Evolution

DeepMind's deep research pipeline is evolving from:
1. **Current**: Passing massive context blobs between pipeline stages
2. **Future**: Shared filesystem collaboration between pipeline components
   > "Why not have the different parts of that pipeline collaborate in a shared file system?"

### Antigravity IDE Features

The internal Antigravity IDE (Visual Studio–like) includes:
- **Built-in agent manager** — spawn multiple agents on different projects
- **Per-agent planning system**, to-do lists, and browser interaction
- **Scratch pad** revealing the agent's reasoning trace for debugging and intervention

### Sources

- [[raw/articles/2026-05-25_deepmind-agents-at-scale-youtube|How Google DeepMind Runs Agents at Scale — AI Engineer Conference (2026-05-24)]]

### Sources (2026-05-27 update)
- [[raw/articles/2026-05-27_antigravity-2-thenewstack|At Google I/O 2026: Antigravity Gets a New Job Description — The New Stack (2026-05-20)]]

## CodeMender: Autonomous Security Remediation

**CodeMender** is an AI code security agent developed by Google DeepMind, announced at I/O 2026 alongside Antigravity 2.0. It autonomously identifies vulnerabilities, recommends precise fixes, securely tests them, and can apply patches across dependent systems — with developer approval.

> "CodeMender is an AI code security agent... It autonomously identifies vulnerabilities within your code. It then recommends precise fixes, securely tests them, and can apply patches and necessary changes across dependent systems, with your approval." — **Thomas Kurian**, CEO of Google Cloud

- Goes beyond detection to **actual patching**, using Gemini's advanced reasoning
- Integrated into Google's **Agent Platform** as part of **AI Threat Defense**
- A select group can test a **CodeMender API** now; broader availability to follow

## Enterprise Adoption

Early enterprise validation of Antigravity agentic workflows:

| Company | Usage |
|---------|-------|
| **AirAsia Next** | 50%+ of production code generated via Antigravity agentic workflows |
| **Deloitte** | "Governed, autonomous engineering workflows" meeting enterprise security standards |
| **PwC** | "Shift from simple AI code completion to true agent orchestration" |
| **WPP** | Integrated into WPP Open for product development and workflow automation |

## Pricing

New **Google AI Ultra** subscription tier at **$100/month** offers 5× higher usage limits than the AI Pro plan. The existing top-tier AI Ultra plan is $200/month with 20× Pro limits. This positions Google directly against OpenAI's ChatGPT Pro and Anthropic's Claude Max (both $100/month).

## Model Selection (docs, October 2026 snapshot)

Philipp Schmid surfaced the Antigravity **"Choose a model"** documentation (https://antigravity.google/docs/models#select-a-model) on 2026-10-19. The page documents Antigravity's multi-provider, multi-plan model matrix and is available across **Antigravity App, Antigravity CLI, and Antigravity IDE**.

**Model selection mechanics.** Users pick a reasoning model from a selector under the conversation prompt box and choose a **thinking level (Low / Medium / High)** to trade response speed (quick edits) against deeper multi-step reasoning (complex architecture, debugging). The choice persists between messages in a conversation; switching models mid-run does not affect the in-flight turn — the agent finishes with the previously selected model.

**Core reasoning models and plan gating:**

| Model | Free / Plus | AI Pro | AI Ultra | Enterprise |
|---|---|---|---|---|
| **Gemini 4 Argon** (High) | ❌ | ✅ (paid, non-trial) | ✅ | ✅ |
| **Gemini 3.8 Flash** (Medium/Fast) | ✅ | ✅ | ✅ | ✅ |
| **Gemini 3.7 Flash** (Medium/Fast) | ❌ | ❌ | ✅ | ✅ |
| **Gemini 3.6 Flash** (Medium/Fast) | ❌ | ❌ | ✅ | ✅ |
| **Gemini 3.1 Pro** (High) | ❌ | ❌ | ❌ | ✅ |
| **Claude Sonnet 5.5 (Thinking)** | ❌ | ✅ (non-trial) | ✅ | ✅ |
| **Claude Opus 5.5 (Thinking)** | ❌ | ✅ (non-trial) | ✅ | ✅ |
| **Claude Sonnet 4.6 (Thinking)** | ✅ | ✅ | ❌ | ❌ |
| **Claude Opus 4.6 (Thinking)** | ✅ | ✅ | ❌ | ❌ |
| **GPT-OSS 120B (Medium)** | ✅ | ✅ | ✅ | ❌ |

**Additional (non-customizable) stack models.** Antigravity also wires in fixed models for sub-tasks — e.g. **Nano Banana 2** powers the generative image tool (UI mockups, images to populate pages/apps, system and architecture diagrams). These are not user-selectable.

Notable signals: (a) Antigravity is explicitly a **multi-provider frontier harness** — Anthropic Claude and an open-weight GPT-OSS 120B sit alongside DeepMind Gemini; (b) the Claude 4.6 tier and GPT-OSS 120B are marked for **removal on November 2, 2026**, showing rapid third-party model churn on the platform; (c) Google's premium models are gated behind paid Pro (non-trial) and Ultra tiers, while free users keep older Claude models and GPT-OSS.

## November 2026 — /teamwork GA results (Google Research)

On **November 13, 2026** Google Research (Vahab Mirrokni) published results from Antigravity's **`/teamwork`** multi-agent system, now exposed externally alongside `/boost` (HN 204 pts). Teams at Google and partner institutions used Gemini 4 Argon / Carbon / Hydrogen with `/teamwork` to attack problems open for years across information theory, formal verification, molecular structure discovery and kernel optimization, plus production infrastructure gains.

Two design choices address known long-horizon-agent failure modes:
1. **Dedicated falsifiers** — parallel candidate exploration is verified against unmodified ground truth (Lean 4 proof checker, real test suites, execution simulators, web search, hardware counters) rather than model self-assessment.
2. **Context partitioned by construction** — each specialized agent receives only the exact files and tools its step needs; coordinators hand off to fresh successors while critics/auditors challenge, preventing attention dispersion over multi-day tasks.

This is the same "verification + context partition" pattern argued for in [[concepts/formal-verification-llm-agents]] and adjacent to METR-style long-horizon task framing.

Raw: `raw/articles/2026-11-15_google-antigravity-teamwork.md`

## December 2026 — 5M weekly users, Gemini quota resets

Per a secondary market report (Dec 6, 2026; HN 50780801), Google Antigravity reached
**5 million weekly users**, and Google has been **resetting Gemini quotas repeatedly** for
subscribers. `confidence: low` — third-party finance site, not a Google first-party
statement.

User-reported texture from the HN thread:

- **Neon** (the Antigravity-side agent) was described as having *noticeably stronger
  alignment than Opus*: it tries to achieve your goal rather than objecting to details.
  The flip side quoted in the same comment is that Opus "will constantly henpeck and nag
  you about every minor detail it disagrees with".
- Multiple users said the quota resets are frequent enough that a reset happened in
  effectively every week — and that **limits are not transparent**, requiring digging
  through Settings; a third-party taskbar usage extension exists for exactly this reason.
- A competitive note: one commenter cancelled two OpenAI subscriptions after moving to
  the Google AI Pro plan, calling Neon more capable than the OpenAI offering for their
  workload at a lower weekly-quota cost.
- Counterweight: at least one account was **banned outright** ("Services for this account
  are disabled for violation of Terms of Services") after using the CLI alongside a
  third-party harness, with no easy official appeal route. Quota generosity and ToS
  enforcement are being applied at the same time.

Source: raw/articles/2026-12-06_koody_google-antigravity-5m-weekly-users.md

## December 2026 — one-click migration path from Claude Code

Antigravity published an official **["Migrate from Claude Code"](https://antigravity.google/docs/migration/claude-code/)**
docs page describing a **single reversible plugin** that imports an existing Claude Code setup's
**MCP servers, skills, slash commands, subagents, `CLAUDE.md` instructions, and plugins** into
Antigravity in one step. Surfaced via [[entities/philipp-schmid|Philipp Schmid]] (Dec 22, 2026,
framed as "try a new harness or coding agent during the holidays"). The durable fact is the
competitive posture: Antigravity now treats **Anthropic's Claude Code as an explicit, structured
migration source**, mapping each Claude Code artifact type onto its Antigravity equivalent —
lowering switching cost by making an existing Claude Code investment portable rather than
throwaway. Reversibility is the trust-reducing detail (a trial user can undo it).
(official docs page; not scraped separately — captured from the link description + tweet framing).

## Related

- [[concepts/gemini/gemini-3-5-flash|Gemini 3.5 Flash]] — the default model powering Antigravity
- [[concepts/gemini/gemini-spark|Gemini Spark]] — 24/7 personal agent built on Antigravity
- [[concepts/gemini/gemini-enterprise-agent-platform|Gemini Enterprise Agent Platform]]
- [[entities/google-adk|Google ADK 2.0]]
- [[concepts/coding-agents/coding-agents|Coding Agents]]
- [[concepts/agentic-engineering|Agentic Engineering]]
