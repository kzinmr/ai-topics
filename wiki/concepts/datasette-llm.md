---
title: "datasette-llm"
type: concept
created: 2026-05-06
updated: 2026-12-12
status: L1
tags:
  - tool
  - data-science
  - person
sources:
  - https://simonwillison.net/2026/May/5/datasette-llm/
  - raw/articles/simonwillison.net--2026-nov-14-datasette-llm--cbf5757f.md
  - raw/articles/simonwillison.net--2026-dec-5-datasette-llm--5f461180.md
  - raw/articles/simonwillison.net--2026-dec-5-datasette-agent--7c3e91a2.md
---

# datasette-llm 0.1a7

**datasette-llm** is a Datasette plugin by [[entities/simon-willison]] (released May 5, 2026, v0.1a7) that enables natural language querying of SQLite databases through LLM APIs directly within Datasette's web interface.

## Core Features

- **Natural language to SQL translation**: Users can type queries in plain English and get SQL results back
- **Integrated into Datasette UI**: Works as a first-class Datasette plugin, appearing alongside existing query interfaces
- **Multi-provider support**: Works with any LLM provider supported by Simon's [[entities/llm]] CLI tool
- **Alpha stage**: Currently at v0.1a7, indicating active development and API instability

## Architecture

The plugin integrates with Datasette's existing plugin system and uses the LLM library's provider abstraction layer. It sits between Datasette's web UI and the LLM API, translating natural language prompts into SQL queries and displaying results.

## Significance

This represents the continuing convergence of **data tools and LLM interfaces**. Simon Willison's ecosystem (Datasette + LLM CLI + plugins) is becoming a full-stack toolkit for AI-assisted data exploration. The pattern — small, composable plugins that add AI capabilities to existing data infrastructure — mirrors the broader "agentic tooling" trend where LLMs augment rather than replace existing workflows.

## Release history

- **v0.1a7** (2026-05-05) — initial documented release: natural language → SQL via LLM providers.
- **v0.1a11** (2026-11-14) — adds support for **OpenAI-compatible endpoints**: Datasette can now use any LLM that speaks the OpenAI pseudo-standard web protocol. This unlocks fully local stacks — models served by **LM Studio**, **Ollama**, or **llama.cpp** (which just hit v1.0.0) — via a `plugins.datasette-llm.default_model` setting, e.g. `{"model": "lmstudio-qwen", "model_name": "qwen/qwen3.8-27b", "api_base": "http://localhost:1234/v1"}`, run through `uvx --with datasette-agent datasette ...` to get a Datasette Agent instance powered by a local model.
- **v0.2a0** (2026-12-05) — adds a **`datasette llm` sub-command** that exposes all of the standard [[entities/llm]] CLI commands under Datasette. This solves a real installation-shape problem: installing Datasette via **Homebrew** or `uv tool install datasette` puts Datasette on `$PATH` but **not** the `LLM` CLI that `datasette-llm` (and therefore Datasette Agent) pulls in as a dependency — so there was previously no way to configure a provider key. Now `datasette llm keys set openai` works without a separate LLM install. See [release note](https://simonwillison.net/2026/Dec/5/datasette-llm/).


## Datasette Advent Day 9: datasette-llama-server (Dec 2026)

Simon Willison's Datasette Advent series Day 9 (Dec 5–9, 2026 window) shipped **datasette-llama-server 0.1a0**, running local models such as Qwen inside Datasette via an integrated **llama-server** — a packaged alternative to the OpenAI-compatible-endpoint route (LM Studio / Ollama / llama.cpp) already documented in the release history above: instead of pointing `default_model.api_base` at an external server, the plugin manages the llama.cpp server process itself for a fully self-contained local stack.

Adjacent Advent entries in the same series: Day 4 Datasette Agent assistant for SQLite analysis (see [[entities/datasette-agent]]), Day 8 JSON API + scoped API keys (documented in [[entities/datasette-agent]]), Day 10 sqlite-utils migrations + 4.3 (the migration framework itself dates to sqlite-utils 4.0, July 2026 — see [[entities/simon-willison]]).

Source: raw/articles/simonwillison.net--2026-dec-5-datasette-agent--7c3e91a2.md

## Related

- [[entities/datasette]] — Core data exploration platform
- [[entities/llm]] — CLI tool for LLM access (provides provider abstraction)
- [[entities/simon-willison]] — Creator
- [[concepts/agentic-engineering]] — AI-assisted software development patterns

## Sources

- [datasette-llm 0.1a7 release notes](https://simonwillison.net/2026/May/5/datasette-llm/)
- [datasette-llm 0.1a11 — OpenAI-compatible endpoints](https://simonwillison.net/2026/Nov/14/datasette-llm/) (2026-11-14)
- [datasette-llm 0.2a0 — `datasette llm` sub-command](https://simonwillison.net/2026/Dec/5/datasette-llm/) (2026-12-05)
- [Datasette project](https://datasette.io/)

## References

- simonwillison.net--2026-may-5-datasette-llm--9b418a5a
- simonwillison.net--2026-nov-14-datasette-llm--cbf5757f
- simonwillison.net--2026-dec-5-datasette-llm--5f461180
