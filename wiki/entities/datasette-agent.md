---
title: "Datasette Agent"
type: entity
tags:
  - entity
  - ai-agents
  - product
  - tool
  - sqlite
  - model
  - plugins
  - data-science
  - developer-tooling
status: active
description: "Extensible AI assistant for Datasette/SQLite by Simon Willison. Launched May 2026. Conversational interface for querying databases, generating charts, and building plugins. Powered by the LLM Python library."
created: 2026-05-22
updated: 2026-11-16
sources:
  - raw/articles/simonwillison.net--2026-may-21-datasette-agent--9fcb051d.md
  - raw/articles/simonwillison.net--2026-may-21-datasette-agent-2--8297d2dd.md
  - raw/articles/datasette-io--2026-jun-12-datasette-agent--release.md
  - raw/articles/simonw-substack--2025-jul-08-datasette-agent--precursor.md
  - raw/articles/simonwillison.net--2026-oct-31-datasette-llm--d7ef0b33.md
  - raw/articles/simonwillison.net--2026-nov-15-datasette-agent--00814a21.md
  - raw/articles/simonwillison.net--2026-nov-15-datasette-apps--d02e796b.md
  - raw/articles/simonwillison-net-2026-dec-8-the-datasette-json-api--dfd26292.md
related: []
---

# Datasette Agent

## Overview

**Datasette Agent** is an extensible AI assistant for [[concepts/datasette]] and SQLite, announced by Simon Willison on May 14, 2026 (0.1a1) and publicly launched on May 21, 2026 (0.1a3). It represents the convergence of Willison's **LLM** Python library (3+ years of development) and **Datasette**, providing a conversational interface for querying structured data stored in Datasette instances.

**Key URLs**: [agent.datasette.io](https://agent.datasette.io) (live demo) | [GitHub](https://github.com/simonw/datasette-agent) | [#datasette-agent Discord](https://discord.gg/datasette)

## How It Works

Datasette Agent provides a chat-based interface where users ask natural-language questions about their data. The agent:

1. Interprets the question
2. Generates appropriate SQL queries against the connected SQLite/Datasette databases
3. Executes queries and returns results in natural language
4. With plugins, can generate charts, visualizations, and more

### Technical Pipeline (5 Steps)

Per the June 2026 release announcement, the internal pipeline is:

1. **Schema introspection** — examines table names, column types, foreign keys, indexes
2. **LLM-powered SQL generation** — sends schema context + user question to the LLM (OpenAI, Anthropic, or Ollama) to generate a candidate SQL query
3. **Sandboxed execution** — runs in a read-only transaction with configurable query timeout and row limits; never writes to the database
4. **Iterative refinement** — if the query fails or returns unexpected results, retries up to a configurable limit
5. **Result interpretation** — raw results are passed back to the LLM for a natural-language summary

### Example

From the demo, when asked "when did Simon most recently see a pelican?", the agent generated:

```sql
SELECT title, commentary, created
FROM blog_beat
WHERE beat_type = 'sighting'
AND (title LIKE '%pelican%' OR commentary LIKE '%pelican%')
ORDER BY created DESC
LIMIT 5
```

And correctly responded: "The most recent sighting of a pelican by Simon was recorded on May 20, 2026."

### Live Demo

The [agent.datasette.io](https://agent.datasette.io) demo runs on **Gemini 3.1 Flash-Lite** — chosen for being cheap, fast, and capable of writing reliable SQLite queries. It includes example databases such as WRI's global-power-plants and a Datasette backup of Simon Willison's blog.

## API & Query History

- **Chat interface**: `/agent` page in the Datasette UI
- **JSON API**: `POST /-/agent/ask` for programmatic access
- **Query audit log**: every generated SQL query and its results are logged to a `_agent_queries` table
- **Safety guardrails**: read-only execution, row limits, query timeouts, optional approval step (shows SQL before running)
- **DuckDB support**: works with SQLite natively and attached DuckDB databases via `datasette-duckdb`

## Historical Evolution

The project has roots going back to mid-2025:

| Date | Milestone | Key Difference |
|------|-----------|----------------|
| Jul 2025 | `datasette-llm-agent` (Substack post) | Claude-only, tool-use based (list_tables/get_schema/execute_sql/sample_data) |
| May 2026 | `datasette-agent` 0.1a1–0.1a3 (public launch) | Multi-model (OpenAI/Anthropic/Ollama), plugin architecture, LLM library integration |

The earlier prototype (`datasette-llm-agent`) used Anthropic's tool-use API with 4 hardcoded tools. The current `datasette-agent` uses a schema-introspection + SQL-generation pipeline that is model-agnostic and benefits from 3+ years of the [[concepts/llm-python-library|LLM Python library]] development.

## Plugin Architecture

Datasette Agent follows Datasette's plugin model. Three plugins shipped at launch:

| Plugin | Version | Description |
|--------|---------|-------------|
| **datasette-agent-charts** | 0.1a2 | Generates charts from query results |
| **datasette-agent** | 0.1a3 | Core conversational agent |
| **datasette-agent-sprites** | 0.1a0 | Sprite/visual generation |

Plugins can be built using [[entities/claude-code]] or [[entities/openai-codex]] — both are reported to be "excellent at writing plugins" when pointed at the datasette-agent repo for reference.

## Local Model Support

Datasette Agent works with local open-weight models via LM Studio on Mac:

```bash
uvx --prerelease=allow \
  --with datasette-agent --with llm-lmstudio \
  datasette --internal internal.db --root \
  -s plugins.datasette-llm.default_model lmstudio/google/gemma-4-26b-a4b \
  data.db
```

The open-weight models released in the past six months (as of May 2026) are increasingly capable of reliable tool calls and SQL generation required by Datasette Agent.

## Relationship to LLM Library

Datasette Agent has already informed the **LLM 0.32a0 refactor**, a major rework of the LLM Python library. Willison plans to extract "LLM agent" abstractions from Datasette Agent into the core LLM library.

## Future Plans

- **Claude Artifacts-style plugin**: Willison's own take on interactive artifacts within Datasette
- **Personal AI assistant (Claw-like)**: Building a personal AI assistant around data imported from different parts of digital life, revisiting the Dogsheep family of tools
- **Datasette Cloud integration**: Rolling out to Datasette Cloud users
- **Additional plugins**: More prototype plugins beyond the initial three

## Datasette JSON API & scoped API keys (Dec 8, 2026)

Datasette Advent Day 8 introduced (via a video walkthrough) the **Datasette 1.0 alpha JSON API** for both *reading* and *modifying* data programmatically. The security-relevant addition is a new **API-key interface**: data modifications require an API key, and the new flow lets you mint a key that can act on your behalf using **all or only a subset of your account's permissions** — scoped, least-privilege machine credentials rather than an all-or-nothing token. This is the authorization substrate that makes write-access safe to hand to agents and scripts, complementing the `POST /-/agent/ask` read endpoint (see API & Query History) and the broader agent-facing surface of Datasette. It also connects to dbshare.town-style publishing (see [[concepts/at-protocol]]) where Datasette Lite reads content-addressed SQLite blobs from a decentralized PDS.

Source: raw/articles/simonwillison-net-2026-dec-8-the-datasette-json-api--dfd26292.md

### Sandboxed code execution on Fly Sprites (Advent Day 15, Dec 15, 2026)

Willison published the sandboxing leg of Datasette Advent: **`datasette-agent-sandbox` 0.1a0** (a plugin that defines the sandbox interface Datasette Agent uses for executing model-written code) and **`datasette-agent-sandbox-sprites` 0.1a0** (a backend that runs that code inside **Fly Sprites**, Fly.io's on-demand disposable micro-VMs). The split keeps the execution substrate pluggable — a self-hosted backend and a rented-VM backend can sit behind the same interface — and is the small-OSS counterpart to the managed-sandbox vendors (see [[concepts/agent-sandbox-patterns]], which classifies this as the managed-SaaS form of "isolate the tool").

Shipped the same day: **`datasette-secrets` 0.3a1**, the encrypted per-user secrets store that supplies credentials a sandboxed agent must never hold. Releasing the two together makes the control-plane / zero-secret split explicit inside a plugin architecture rather than a bespoke service. Also in the same window: **datasette 1.0a49** (Dec 16) — column-to-table extraction, a new API explorer, and a permission-check debugger that records the 200 most recent permission checks and marks checks "used" when they gate a real user action, with a new `request_permission_checks()` hook for plugins.

Source: raw/articles/simonwillison.net--2026-dec-15-datasette-secrets--91774060.md · raw/articles/simonwillison.net--2026-dec-16-datasette--800a7211.md (Fly Sprites posts: simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/, …/datasette-agent-sandbox/, …/datasette-agent-sandbox-sprites/ — not yet scraped)

## Related

- [[entities/datasette-llm-limits]] — Datasette LLM Limits
- [[concepts/datasette]] — Datasette (the underlying platform)
- [[concepts/sqlite]] — SQLite
- [[concepts/llm-python-library]] — Simon Willison's LLM Python library
- [[concepts/ai-agents]] — AI agents concept
- [[concepts/tool-use]] — Tool use in AI agents

### Jump to Menu Integration (0.1a4)
The latest release takes advantage of Datasette 1.0a30's new `makeJumpSections()` JavaScript plugin hook. Pressing `/` in Datasette now shows a "Start a new agent chat" option in the Jump to menu, providing instant access to the AI agent from anywhere in the Datasette interface.

### Zero-config default model (datasette-llm 0.1a9, 2026-10-31)
While bigger Datasette Agent upgrades are in the pipeline, the underlying `datasette-llm` plugin shipped 0.1a9 with a small UX improvement: it now picks up the **default model used by the LLM library**, so Datasette Agent can be started without explicitly configuring a default model — `uvx --with datasette-agent datasette content.db --internal internal.db` is now sufficient. Previously a model also had to be specified with `-s plugins.datasette-agent.default_model gpt-6-astra`. ^[raw/articles/simonwillison.net--2026-oct-31-datasette-llm--d7ef0b33.md]


### GitHub AuthUsers sign into [agent.datasette.io](https://agent.datasette.io) using their GitHub account.

### Homepage agent prompt with hash-mentions (0.6a0, 2026-11-15)
Datasette Agent 0.6a0 is an accumulated small-fixes release whose headline change moves the agent to the front door: an **agent prompt now sits directly on the Datasette homepage**, and it accepts **hash-mentions of tables and queries** — a question can be scoped to specific data inline (mentioning a table or stored query the way you would @-mention a colleague) instead of describing it in prose. It shipped the same day as `datasette-apps` 0.4a0, which reports an app's supported URL schemes back to Datasette Agent so the agent can author apps that deep-link to each other via `#fragments`.
^[raw/articles/simonwillison.net--2026-nov-15-datasette-agent--00814a21.md]
^[raw/articles/simonwillison.net--2026-nov-15-datasette-apps--d02e796b.md]


## Ecosystem Context
datasette-agent is part of the Datasette plugin ecosystem, alongside:
- **[[entities/datasette|Datasette]]** — The open-source multi-tool for exploring and publishing data (SQLite-backed)
- **datasette-fixtures** — Plugin for test fixture databases (0.1a0, May 2026)
- **datasette-llm-limits** — LLM rate limiting for Datasette

