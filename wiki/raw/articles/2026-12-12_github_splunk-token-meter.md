---
title: "splunk/token-meter — local-first AI coding agent usage & cost dashboard"
source: "GitHub (Splunk open source)"
url: "https://github.com/splunk/token-meter"
scraped: "2026-12-15T22:41:00+00:00"
lastmod: "2026-12-15T00:00:00Z"
type: "github-repo"
---

# splunk/token-meter

**Source**: [https://github.com/splunk/token-meter](https://github.com/splunk/token-meter) · Site: [splunk.github.io/token-meter](https://splunk.github.io/token-meter/)
**Tweet**: [@ptkbhv](https://x.com/ptkbhv), 2026-12-12 15:47 UTC — "5/ It's open source and runs on your machine. No API keys. Get started in a minute. Works on Claude, Codex, Cursor, OpenCode, Kiro, Pi, Antigravity and Grok." (part of a thread; Pratik is a contributor/promoter — the repo lives under the **splunk** org)

## Metadata (scraped from GitHub HTML)

- **Description**: "Open-source, local-first AI coding agent usage and cost dashboard for Claude Code, Codex, Cursor, OpenCode, Grok, Kiro, and Pi."
- **Stars 168 · Forks 46 · 388 commits · 12 open issues · 5 open PRs · MIT license**
- Topics: `agentic-ai`, `agents`, `ai-coding-agents`, `anthropic`, `claude-code`, `codex`, `cost-tracking`, `cursor`, `grok`, `kiro`, `llm-observability`, `opencode`, `pi-coding-agent`, `token-optimization`, `token-tracker`, `tokenomics`
- Repo layout is itself an agent-tooling artifact: `.agents/`, `.claude/`, `.codex/`, `agent-skills/`, `AGENTS.md`, `CLAUDE.md`, `agent-toolchain.lock.yaml`, `token_meter_mcp.py` (an MCP server), `meter.py`, `dashboard/`, `menubar/`, `specs/`, `performance.html`.

## Design principles (from README)

> "Token Meter is an open-source, local-first usage and cost insights dashboard for AI coding agents. It shows token usage, estimated cost, context pressure, time, and tool activity for Claude, Codex, Cursor, OpenCode, Kiro, Pi, Antigravity, Grok, and Freehand in one place. **Local only. Python standard library; no telemetry; no provider API keys required.** The dashboard and API run on loopback. **Honest numbers. Estimates are labelled; missing evidence stays unavailable, never zero.**"

Install: `git clone` + `./token-meter/scripts/install` (starts local server + native companion, enables autostart; `--backend-only` skips the tray). Windows is beta (WinGet bootstrap, no admin required). Dashboard at `http://127.0.0.1:8722`, browser signed in via `scripts/open-dashboard`; data is visible only to the account that runs Token Meter — other accounts on the same machine see a locked page. Platforms: macOS (menu bar), Linux (AppIndicator tray), Windows beta (notification area).

## "Things your bill won't tell you" — the numbers that make it interesting

All figures are **from one engineer's laptop, estimated at public list prices** (the README says so itself; "Yours will differ"). Author-claimed, not independently verified.

- **6% of tokens were 55% of the dollars.**
- On **Claude Opus 5.5, cache writes cost 25× as much as cache reads**.
- **83,907 tokens of tool definitions** were loaded into prompts and **never called**.
- **Subagent runs fell from $6.04 to $0.96 each in a month**, by giving them short, narrowly scoped tasks.
- Cutting **xhigh reasoning from 70% to 22% of spend** helped lift **output per dollar 73% in three months**.

Companion post: "Five levers that move your coding-agent bill."

## Assessment

Token Meter is the local-first answer to the "which coding agent is actually costing me what" question that per-vendor consoles don't answer: one dashboard across eight-plus harnesses, no cloud, no keys, and a deliberate epistemics rule (labelled estimates, `unavailable` instead of `0`). The cache-write/cache-read 25× asymmetry and the dead tool-definition weight are the kind of session-level findings that only a loopback-side observer can surface, because provider billing pages do not attribute spend to tool schemas or subagent fan-out.
