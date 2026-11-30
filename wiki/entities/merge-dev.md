---
title: Merge.dev (Merge Agent Handler)
type: entity
created: 2026-05-24
updated: 2026-11-19
tags:
  - entity
  - company
  - mcp
  - developer-tooling
  - ai-agents
sources:
  - https://www.merge.dev/blog/github-mcp-cursor
  - https://www.merge.dev/blog/trello-mcp-cursor
  - raw/articles/merge.dev--blog-github-mcp-cursor--805854f6.md
  - raw/articles/merge.dev--blog-trello-mcp-cursor--46131e27.md
  - raw/articles/merge.dev--blog-mcp-governance-platform--5437a765.md
  - raw/articles/merge.dev--blog-ai-agent-governance--4bf04b32.md
  - raw/articles/merge.dev--blog-gpt-5-6-terra-vs-claude-sonnet-5--9c5002f0.md
---

# Merge.dev (Merge Agent Handler)

> **Merge Agent Handler** is Merge.dev's MCP (Model Context Protocol) server product that connects AI coding agents (Cursor, Claude Code) to third-party SaaS APIs through a centralized OAuth management layer. Provides enterprise-grade access control, audit logging, and token lifecycle management for agent-to-API interactions.

| | |
|---|---|
| **Website** | [merge.dev](https://www.merge.dev) |
| **Product** | Merge Agent Handler |
| **CLI** | `merge-api` (pipx install) |
| **Focus** | MCP servers for SaaS APIs + enterprise governance |

## Overview

Merge Agent Handler bridges AI coding agents and third-party APIs by providing managed MCP servers with centralized authentication. Instead of developers managing personal access tokens and configuring auth state per-project, Merge handles OAuth credentials, token rotation, and access control centrally.

## Core Products

### GitHub MCP Server

Connects Cursor (and other MCP clients) to the GitHub API. Enables agents to:

- **PR inspection**: Fetch real PR diff structures, file changes, hunk data, review threads
- **Issue data**: Retrieve issue schemas including labels, milestones, assignees, timeline events
- **Repository permissions**: Query collaborator lists with role/permission fields
- **Commit metadata**: Pull commit records with author identity, message body, associated PRs
- **Workflow runs**: Fetch CI pipeline results with job-level step outcomes and log URLs
- **Labels & milestones**: Query full label sets and open milestones with IDs

**Setup (4 steps)**: `pipx install merge-api` → `merge login` → `merge connect-cursor` from project root → first tool invocation triggers Magic Link OAuth.

**Why Merge vs self-hosted**: Self-hosted GitHub MCP servers use personal access tokens that carry full account access with no per-agent controls. Merge provides scoped access (e.g., read-only PR monitoring without write/delete), audit logging with timestamps/tool names/inputs, and centralized token rotation.

### Trello MCP Server

Connects Cursor to Trello boards. Enables agents to:

- **Card schemas**: Fetch real card objects with field names, nested member objects, due date formats
- **List IDs**: Query board list structures for card creation targeting
- **Label definitions**: Retrieve full label sets with IDs and color values
- **Member permissions**: Query board member records with role/permission fields
- **Checklist items**: Fetch cards with nested checklist item structures and completion states
- **Webhook events**: Pull real board activity to understand event field structures

## Architecture

Merge Agent Handler uses a CLI-based MCP pattern:

1. `merge-api` CLI installed via pipx
2. `merge login` authenticates against Merge account (central OAuth)
3. `merge connect-cursor` writes a `## Merge CLI` section to `.cursorrules`
4. Cursor's agent calls `merge search-tools` and `merge execute-tool` to reach third-party APIs
5. Merge handles OAuth token storage/refresh — no personal access tokens stored locally

## Enterprise Features

- **Scoped access control**: Per-agent tool permissions (e.g., PR read but never merge/delete)
- **Audit logging**: Every call logged with timestamp, tool name, inputs
- **Multi-user OAuth**: Handles Trello multi-workspace OAuth across users
- **Centralized token rotation**: No per-project auth state management

## Refs (July 2026)

- **MCP Governance Platform Comparison** — Merge's analysis of the MCP governance platform category (AHFE vs Runlayer vs MintMCP). Covers evaluation criteria: SCIM-based provisioning, auditability, comprehensive connector coverage. While Merge's entity page documents its specific MCP products (GitHub MCP, Trello MCP), this post contextualizes them within the broader governance platform landscape.
- **AI Agent Governance Framework** — Overview of AI agent governance concepts: authentication enforcement, tool testing, audit trails, RBAC, rule violation alerts, data leak prevention. Provides the conceptual framework for Merge's specific governance features, complementing the product-focused sections above.
- **Claude Sonnet 5 vs GPT-5.6 Terra Benchmark** — Merge's build-test comparison between Claude Sonnet 5 and GPT-5.6 Terra on coding tasks: Sonnet 5 (136.6s, 17,870 tokens, $0.179) vs GPT-5.6 Terra (60.2s, 10,677 tokens, $0.120 — ~33% cheaper). Quality comparable. Recommendation: Sonnet 5 for agentic/quality-focused work, Terra for speed/cost-sensitive tasks. Comparison primarily serves Merge's product positioning but provides useful real-world benchmark data.

## Context Engineering positioning (Oct 2026)

- **"Context engineering: from individual prompts to company-wide context"** (Oct 12, 2026) — Merge's marketing framing of the context-engineering trend: individual prompting is a personal skill, but enterprises need **unified, governed context** — one place defining "the Salesforce account object," shared across humans, AI tools, and integration flows. Notably, Merge's answer to "how should context grow as you add tools, teams, and agents?" is **"connectors"** — i.e., sold as an integration problem, not a model or orchestration problem. Weakly aligned: the unified-context argument is legit, the connector-as-answer is vendor framing. ^[raw/articles/merge.dev--blog-context-engineering-from-individual-prompts-to-company---ef7a18ab.md]
- **"Bring Meta Muse to work with Merge for Workforce"** (Oct 12, 2026) — Merge lists Meta Muse as supported in its Workforce enterprise layer (40+ unified APIs, 50+ tools). Signals Meta's Muse assistant entering the enterprise-integration race via third-party unified-API vendors. ^[raw/articles/merge.dev--blog-use-meta-muse-with-merge--8806cd32.md]

## Internal AI-engineering practices (November 2026)

Merge published how its own engineering org embeds AI, a useful first-party datapoint on agent-assisted dev workflows at a MCP-gateway vendor:

- **"How Merge empowers its engineers to leverage AI effectively"** (Nov 2026) — a per-engineer **monthly AI budget** allocated across a deliberately short tool menu (Windsurf, Claude Code) so teams can still learn from each other; recurring AI demos at all-hands selected from usage telemetry; an internal "Chainathon" hackathon on chained-LLM/agentic workflows (Claude, n8n, Devin, Merge Agent Handler). Concrete patterns: **custom Claude subagents** with detailed prompts (where to look, how to model, which tests) to automate repetitive Django API field/param additions; **Windsurf auto-PR-review** (analyzes diff, flags missing tests/inconsistent impl/inefficient queries, leaves inline comments); **Devin** triaging nit bugs flagged in a Slack channel via an async workflow (pull repo → set up env → change → PR). ^[raw/articles/merge.dev--blog-empowering-engineers-to-use-ai--69bb2c03.md]
- **"3 AI agent management platforms to consider in 2026"** (Nov 2026) — Merge's competitor framing of the MCP-gateway / agent-management category (Merge Agent Handler vs **Composio** vs **Zapier MCP**): Tool Packs (connector bundles per use case), data-sharing rules with redact/log/block + violation alerts, audit trails, an Evaluation Suite for pre-prod tool-call testing. Cites **Perplexity** (Enterprise Pro) and **Telnyx** (voice agents → Greenhouse/Zendesk/Salesforce MCP servers) as Merge Agent Handler customers. Vendor-authored comparison — treat the Cons of Composio/Zapier claims as competitive framing. ^[raw/articles/merge.dev--blog-ai-agent-management-platform--e677da71.md]

## Related

- [[concepts/model-context-protocol-mcp]] — MCP protocol standard
- [[entities/codex]] — Codex MCP dual support
- [[entities/claude-code]] — Claude Code MCP integration
- [[entities/cursor-ai]] — Cursor IDE

## References

- merge.dev--blog-github-mcp-cursor--805854f6
- merge.dev--blog-trello-mcp-cursor--46131e27
- merge.dev--blog-mcp-governance-platform--5437a765
- merge.dev--blog-ai-agent-governance--4bf04b32
- merge.dev--blog-gpt-5-6-terra-vs-claude-sonnet-5--9c5002f0
