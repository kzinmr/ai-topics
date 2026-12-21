---
title: "Lance Martin (@rlancemartin)"
created: 2026-05-23
updated: 2026-12-21
type: entity
tags:
  - person
  - anthropic
  - claude-code
  - ai-agents
  - agent-runtime
  - sandbox
  - developer-experience
  - developer-tooling
sources:
  - raw/articles/2026-05-19_cloudflare_claude-managed-agents.md
  - raw/articles/2026-05-19_modal_claude-managed-agents-sandboxes.md
  - raw/articles/2026-05-19_vercel_claude-managed-agents-sandbox.md
  - raw/articles/2026-05-19_daytona_claude-managed-agents.md
  - raw/articles/2026-06-09_rlancemartin_designing-loops-with-fable-5.md
  - https://github.com/anthropics/skills/tree/main/skills/claude-api
  - https://github.com/anthropics/claude-cookbooks/tree/main/managed_agents/self_hosted_sandboxes
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5
  - raw/articles/claude.dev--automating-eval-design-and-hillclimbing--2026-09-28.md
  - raw/articles/claude.dev--building-effective-agent-automations--2026-10-08.md
  - raw/articles/2026-12-08_claude.dev_unhobbling-agent-harnesses.md
---

# Lance Martin (@rlancemartin)

**Lance Martin** is a Developer Relations and Developer Experience engineer at [[entities/anthropic|Anthropic]], where he works at the intersection of Claude Code, Claude Managed Agents, and Anthropic's agent platform. He is the public-facing technical voice for Anthropic's self-hosted sandbox initiative, authoring integration guides, cookbook examples, and X threads that bridge product engineering with the developer community. He also maintains the broader `claude-api` skill in Anthropic's official skills repository.

## Overview

Lance Martin holds a unique dual role at Anthropic: he serves as both an **Applied AI researcher** (Member of Technical Staff, authoring foundational work on context engineering and agent design patterns) and a **developer experience engineer** responsible for making Anthropic's agent platform accessible to external developers. His X account (@rlancemartin) functions as an informal developer relations channel, where he announces SDK updates, shares architecture decisions behind Claude Managed Agents, and demonstrates self-hosted sandbox patterns.

His most visible work in May 2026 centers on the launch of **Claude Managed Agents self-hosted sandboxes** — a platform that lets developers run the Claude agent loop on Anthropic's infrastructure while executing code in sandboxes on Cloudflare, Modal, Vercel, or Daytona. Martin authored the `claude-api` skill that provides SDK patterns and orchestration examples for this architecture.

## Core Ideas

### "Decouple the Brain from the Hands"

Martin has been the primary evangelist for Anthropic's core architectural insight behind Claude Managed Agents: **separating the agent reasoning loop** ("brain," running on Anthropic's side) from **code execution and tool calls** ("hands," running in developer-controlled sandboxes). This pattern gives enterprise teams the security, observability, and customization they need while preserving Anthropic's performance-optimized agent harness (prompt caching, compaction, session management).

### Self-Hosted Sandboxes as the Default Pattern

His May 19, 2026 X thread announced updates to the `claude-api` skill for self-hosted sandboxes, positioning them as the **recommended production deployment model** for Claude Managed Agents. Martin argued that self-hosted environments provide:

- **Security boundaries**: Credentials never enter the sandbox (brokered at proxy/firewall level)
- **Infrastructure control**: Teams choose their sandbox provider (Cloudflare, Modal, Vercel, Daytona) based on scale, GPU needs, and security posture
- **Observability**: Full access to sandbox logs, metrics, and SSH sessions
- **Customizability**: Custom sandbox images, tools, and network policies

### Skills as Developer Onboarding Surface

Martin maintains the `claude-api` skill — a modular package in Anthropic's skills repository that provides SDK patterns in Python, TypeScript, Go, Java, Ruby, PHP, C#, and curl. The skill embodies his DevRel philosophy: **provide working code in the developer's language of choice** rather than abstract documentation. The `claude-api` skill ships with `SKILL.md` documentation and shared orchestration patterns that work across all self-hosted sandbox providers.

### Automating Eval Design and Hillclimbing (Sep 2026)

Martin published **"Automating eval design and hillclimbing with Claude"** on the claude.dev blog (2026-09-28), extending the `claude-api` skill with two new commands: `/claude-api build-eval` (build an evaluation inside your codebase via a guided interview workflow) and `/claude-api hillclimb` (iteratively improve an application against the eval, one patch at a time, with a held-out test set to catch overfitting).

Key principles from the article:

- **Four elements of a good eval**: tasks mirror production distribution; performance improves with stronger models and higher effort; "passable" headroom remains at the frontier (top model well below 100%); low run-to-run variance (stable grader, clean environment state).
- **Adversarial sampling**: don't pick cases because today's model fails them (you sample one model's failure fingerprint); pick cases a human judged hard, plus real failures from production traffic/bug reports — but don't blindly trust user traffic, which skews easy.
- **Grader design**: cheapest sufficient grader — programmatic checks for constrained outputs, LLM-as-judge with checkable-claim rubrics (not 1–5 scales) for open-ended outputs; judge model ≠ tested model; pairwise comparison with randomized order when a baseline exists; always read a sample of scored transcripts before trusting the evaluator.
- **Hillclimb overfitting defenses**: split train/test (train may be read by the hillclimber, test never seen), never paste failure transcripts into prompts, keep answers structurally out of the model's reach (reward-hacking guard). If train improves while test stays flat, the skill suspects overfitting and reverts the patch.
- **Where to hillclimb**: cheap-to-iterate, attributable, well-scoped surfaces — prompts, skill descriptions, tool descriptions, model/effort/API parameters. Cost is a strong universal objective even on saturated evals.

The article links to Anthropic's "Demystifying evals for AI agents" engineering post. Martin later replied to [[entities/hamel-husain|Hamel Husain]]'s feedback (Sep 29) saying he would update the skill accordingly, and pointed to the evals directory of the skill: [github.com/anthropics/skills/tree/main/skills/claude-api/shared/evals](https://github.com/anthropics/skills/tree/main/skills/claude-api/shared/evals).

Raw: [[raw/articles/claude.dev--automating-eval-design-and-hillclimbing--2026-09-28]]

### Unhobbling Agent Harnesses (Dec 2026)

Martin published **"Unhobbling agent harnesses"** on the claude.dev blog (2026-12-08), the harness-side application of his Bitter-Lesson thesis: harnesses must *balance adding structure with getting out of Claude's way*, and the "goldilocks zone" of structure shifts from model to model. As Claude gets more capable, structure that once patched a limitation becomes an anti-pattern that adds cost with no performance. He introduced two commands in the `claude-api` skill to find and fix them — `harness-audit` and `prompt-audit` — and on **2026-12-21** announced their Claude Code / API variants:

> *"/doctor prompt-audit" — find instructions that Opus 5.6 and Sonnet 5.6 don't need anymore. "/claude-api prompt-audit" or "harness-audit" — do the same for agents built w/ the API.*

Three anti-pattern families, each quantified on a support-desk benchmark:

1. **Patching a gap Claude no longer has** — verification rituals (Opus 5+ self-check → *"double-check your work"* instructions now raise cost ~23%), redundant per-step reviewers (~89% cost, no accuracy gain; move to a single completion check via `/goal` or dynamic workflows), and reasoning scaffolds (interleaved thinking is native from Claude 4; asking Opus 5.5 to write out reasoning can even get a request *declined*).
2. **Telling Claude how to solve problems** — fixed process guidance (Claude Code removed >80% of its system prompt for Opus 5 / Fable 5 with no coding-eval loss), narrow tools that become a ceiling (give general tools — the FLT team got a SQL database, not a messaging tool), and mis-calibrated sub-agents (mandating delegation to a specialist raised cost ~55%; a single agent managing its own context often beat a pre-defined specialist team).
3. **Hiding/distorting resource signals** — Claude can't plan around a limit it can't see; surface time/budget/difficulty rather than masking them.

This is the operational counterpart to his earlier work: the Reduce/Offload/Isolate playbook ([[concepts/reduce-offload-isolate]]) and the Harness Tax ([[concepts/harness-tax]]) say *what* to strip; this post ships the `prompt-audit`/`harness-audit` tooling to actually find it, with benchmark numbers on the cost of leaving it in.

Raw: [[raw/articles/2026-12-08_claude.dev_unhobbling-agent-harnesses]]

### Context Engineering for Production Agents

Co-author of Anthropic's "Effective Context Engineering for AI Agents" (see [[entities/lance-martin|full profile]]), Martin's context engineering framework — the **Write/Select/Compress/Isolate taxonomy** — directly informs his work on Managed Agents. Self-hosted sandboxes embody the "Isolate" strategy: physically separating execution context from reasoning context.

### Designing Loops with Fable 5 (June 2026)

Martin's June 9, 2026 X article "Designing loops with Fable 5" articulates two core patterns for maximizing Claude Fable 5's capabilities:

1. **Self-correction loops**: Using `/goal` in Claude Code and Outcomes in Claude Managed Agents as primitives that provide environment feedback for model hillclimbing. Fable 5 excels at self-correcting when given well-designed goals or rubrics.

2. **Memory as outer loop**: Memory spans across sessions — Claude writes to memory during a session and retrieves it in future sessions. Fable 5 demonstrates superior memory progression: fail → investigate → verify → distill → consult.

Key findings from his experiments:
- **Parameter Golf benchmark**: Fable 5 improved the training pipeline ~6x more than Opus 4.7, betting on larger structural changes and showing resilience through regressions.
- **Verifier sub-agent**: A verifier sub-agent outperforms self-critique because grading happens in an independent context window.
- **Memory progression**: Fable 5 achieves up to 73% verification coverage (vs Opus 4.7's 7-33%) and distills learnings into general rules for future tasks.

## Key Work

### claude-api Skill (2026) & Sonnet 5 Migration

Anthropic's official skill for building applications with the Claude Agents API. Maintained by Martin, it provides:

- SDK code snippets in 8 languages
- Full orchestration examples for self-hosted sandbox environments
- Shared patterns for polling-based and webhook-based control planes
- An `SKILL.md` guide that Claude Code itself can read to assist developers
- **Sonnet 5 migration support**: Martin tweeted about the `/claude-api` skill in Claude Code, which includes migration guidance for moving to Claude Sonnet 5. The skill provides updated SDK patterns and API references aligned with the [Sonnet 5 prompting guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5).

**Repository**: [github.com/anthropics/skills/tree/main/skills/claude-api](https://github.com/anthropics/skills/tree/main/skills/claude-api)

### Self-Hosted Sandbox Cookbooks (May 2026)

Martin authored the reference implementations in Anthropic's managed agents cookbook repository, demonstrating the full self-hosted sandbox architecture:

- **Control plane patterns**: Polling-based (long-poll Anthropic's work queue) and webhook-based (FastAPI/Express receiver triggered by session events)
- **Sandbox runner patterns**: In-sandbox tool dispatchers that attach to the session event stream
- **Provider-specific examples**: Cloudflare Workers control plane, Modal Python sandboxes, Vercel Next.js functions, Daytona orchestrators
- **Credential brokering**: Environment key scoping and firewall-level injection patterns

**Repository**: [github.com/anthropics/claude-cookbooks/tree/main/managed_agents/self_hosted_sandboxes](https://github.com/anthropics/claude-cookbooks/tree/main/managed_agents/self_hosted_sandboxes)

### Sandbox Partner Launch (May 19, 2026)

Martin announced and detailed the four sandbox partnerships:

| Provider | Sandbox Technology | Key Differentiator |
|----------|-------------------|-------------------|
| **Cloudflare** | Dual: microVMs + V8 isolates | Extreme scale (10K+ concurrent), built-in browser/email |
| **Modal** | Firecracker microVMs + GPUs | 100K concurrent, H100 GPUs, burst pricing |
| **Vercel** | Firecracker microVMs | Firewall-level credential brokering, TypeScript-native |
| **Daytona** | Docker containers | Full container ownership, 30-day lifecycle |

### Building Effective Agent Automations (Oct 2026)

With CJ Avilla, Martin published **"Building effective agent automations"** on the claude.dev blog (2026-10-08): a reference implementation of scheduled background agents on Claude Managed Agents (beta) that read sources (Slack, GitHub) on a cron schedule and post a "daily brief" to Slack, plus a Claude Code onboarding command (`/claude-api managed-agents-onboard`). The article's value is its six failure-mode rules for deployed automations: (1) read from per-source bookmarks, not fixed time windows; (2) report a failed source read as unreadable, never as a quiet day; (3) re-check every item's live status right before posting ("assert it or drop it"); (4) count a post as sent only on destination confirmation, then update ledger/bookmarks; (5) re-read preferences every run from a memory store the agent can't edit (two-store split: read-only `preferences` vs read-write `state`); (6) read-only credentials wherever possible plus a spend cap that *pauses* (rather than fails) a runaway run. See [[raw/articles/claude.dev--building-effective-agent-automations--2026-10-08]] and [[concepts/managed-agents]].

### Anthropic "Dreaming" & Fable 5.2 FLT talks (Nov 2026)

On **2026-11-11** Martin announced he would present two Anthropic developments: (1) how
**dreaming** corrects, updates, and creates agent memory representations, walking through
examples from [[concepts/components-of-agent-memory]] (the Anthropic research post on the
components of agent memory); and (2) how **Fable 5.2's 1,000-agent team formalized
Fermat's Last Theorem** ([[concepts/fable-5-2-1000-agent-flt-formalization]]). Consistent
with his ongoing agent-memory/context-engineering DevRel thread.

Raw: [[raw/articles/anthropic.com--the-components-of-agent-memory-anthropic--90b9a347]],
[[raw/articles/claude.dev--safely-scaling-multi-agent-teams-with-claude-fable--5b21667c]]

## Anthropic Messages API Python → Rust migration (Nov 28, 2026)

On 2026-11-28 Martin shared a new Anthropic engineering post he contributed to, **"Migrating our Messages API to Rust"** (`raw/articles/2026-11-28_anthropic_migrating-messages-api-to-rust.md`): the production Messages API — the primary path to Claude for customers, Claude Code and Cowork, with traffic up ~1,800× from early 2024 to fall 2026 — was rewritten from Python to Rust for CPU efficiency. Claude wrote a first version of the core request path in about a week, but the hard part was the *inverse* of the usual generator–verifier gap: in a live system there is no reliable pre-existing definition of "correct" that covers the edge cases customers depend on. Their answer was to **turn the production Python API itself into the oracle/verifier**: set up verification loops that diffed Rust against production's observable behavior and let a team of agents fix diffs until parity (complicated by a moving-target Python API, Claude's nondeterministic outputs, and unreadable customer requests). This is the live-systems counterpart to the FLT formalization work — both rely on a *reliable verifier* as the load-bearing primitive. See [[concepts/formal-verification-llm-agents]] ("generator–verifier gap" framing).

## X Activity Themes

Lance Martin's X presence (@rlancemartin) centers on:

1. **Claude Managed Agents architecture** — Deep dives into session lifecycle, work queues, polling vs webhook, credential brokering
2. **Self-hosted sandbox patterns** — Comparing Cloudflare isolates vs Firecracker microVMs vs Docker containers
3. **SDK and skill announcements** — New language support in `claude-api`, cookbook updates, breaking changes
4. **Context engineering** — Writing about prompt caching, compaction strategies, and agent memory design
5. **Developer advocacy** — Amplifying community projects built on Claude Agents API, sharing enterprise adoption stories
6. **Agent platform philosophy** — The "brain/hands" separation, why self-hosted is the default, and the future of agent infrastructure

## Related People/Entities

- [[entities/lance-martin]] — His broader research profile (context engineering, agent design patterns)
- [[entities/anthropic]] — His organization and employer
- [[concepts/anthropic/managed-agents]] — The platform he evangelizes and documents
- [[entities/claude-code]] — The coding agent central to his DevRel work
- [[entities/cloudflare-sandbox]] — Cloudflare sandbox integration for Managed Agents
- [[entities/modal-sandbox]] — Modal sandbox integration for Managed Agents
- [[entities/vercel-sandbox]] — Vercel sandbox integration for Managed Agents
- [[entities/daytona-sandbox]] — Daytona sandbox integration for Managed Agents
- [[entities/cat-wu]] — Head of Product at Anthropic, Claude Code product strategy
- [[concepts/context-engineering|Context Engineering]] — The concept he co-developed
