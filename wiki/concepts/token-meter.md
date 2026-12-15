---
title: "Token Meter — local-first coding agent cost observability"
type: concept
created: 2026-12-15
updated: 2026-12-15
aliases: ["token-meter", "splunk/token-meter"]
tags:
  - coding-agent
  - token-economics
  - observability
  - local-first
  - agent-tooling
  - developer-tooling
  - open-source
sources:
  - raw/articles/2026-12-12_github_splunk-token-meter.md
  - raw/articles/2026-12-15_pakodas_token-meter-token-optimization-stub.md
---

# Token Meter — local-first coding agent cost observability

**One-line summary**: Splunk's open-source `token-meter` (Dec 2026) is a loopback-only, stdlib-only, key-less dashboard that reads eight-plus coding-agent harnesses from the local filesystem and attributes spend to the mechanisms vendor billing pages never expose — cache writes, dead tool definitions, subagent fan-out, reasoning-effort tiers.

## Why it matters

Every coding-agent cost conversation before 2026 ran on provider-side meters, which answer "how many tokens did I buy" and not "which of my habits cost me the money". The interesting unit of spend for an agent user is not the token but the *decision that minted the token*: a tool schema loaded into a prompt and never called, a subagent given a sprawling brief, a session left on `xhigh` reasoning. Those are invisible in a vendor console.

Token Meter's contribution is architectural rather than algorithmic: put the observer **on the laptop, next to the harness's own session logs**, and cover every harness at once. That makes it the local-first counterpart to [[concepts/ai-observability]] and the practical instrument for the micro-economics half of [[concepts/token-economics]].

## Design decisions worth copying

| Decision | Consequence |
|---|---|
| Local only; dashboard and API bind to loopback (`127.0.0.1:8722`) | No telemetry, no cloud egress of prompt/session metadata — the thing most enterprise pilots actually block |
| **No provider API keys required** | Reads the harness's own on-disk artifacts; works retroactively over history, and cannot be rate-limited |
| **Python standard library only** | Survives the dependency-conflict pathologies that kill most agent tooling; installable where a venv is hostile |
| **"Estimates are labelled; missing evidence stays unavailable, never zero"** | The epistemics rule. A cost dashboard that defaults missing data to `0` silently launders ignorance into a bill — `unavailable` keeps the uncertainty visible |
| Per-OS-account page locking | Multi-user machines don't leak one developer's prompts to another |
| Ships `.claude/`, `.codex/`, `.agents/`, `agent-skills/`, `AGENTS.md`, `CLAUDE.md`, `agent-toolchain.lock.yaml`, `token_meter_mcp.py` | The repo is itself a specimen of agent-native repo hygiene — including a lockfile pinning its own agent toolchain |

Supported harnesses: Claude Code and Claude Desktop (Agent/Cowork variants), Codex, Cursor, OpenCode, Kiro, Pi, Antigravity, Grok, Freehand. Metrics: token usage, estimated cost, **context pressure**, time, tool activity. macOS menu bar / Linux AppIndicator / Windows-beta tray companion with a draggable floating usage panel.

## The five findings (author-claimed, one engineer's laptop, public list prices)

The README publishes its own numbers under "Things your bill won't tell you" and states plainly that they come from a single machine at list prices — *"Yours will differ."* They are **not independently verified**, but they are the right *shape* of finding:

1. **6% of tokens were 55% of the dollars** — token count and token cost are not the same distribution.
2. On **Claude Opus 5.5, cache writes cost 25× cache reads** — the single most actionable asymmetry, because harnesses write cache far more often than users realise, and anything that busts the prompt cache re-pays the write. See [[concepts/prompt-caching]].
3. **83,907 tokens of tool definitions loaded into prompts and never called** — MCP/tool-schema bloat as a pure tax. Connects directly to [[concepts/context-engineering]] and MCP server pruning.
4. **Subagent runs $6.04 → $0.96 each in a month** by giving them short, narrowly scoped tasks — a 6.3× improvement from *brief-writing*, not from model change.
5. Cutting **xhigh reasoning from 70% to 22% of spend** helped lift **output per dollar 73% over three months**.

The companion post names these "Five levers that move your coding-agent bill".

## Reading the numbers cautiously

- Single machine, single engineer, list prices, one reporting window — no confidence intervals, no control condition. Item 5's "helped lift" is a correlation the author attributes to one lever among several over a quarter.
- Estimated cost is derived, not billed: Token Meter labels estimates as estimates, which is exactly why its numbers will not reconcile with an invoice.
- Item 2 (the 25× cache-write ratio) is the one claim that is externally checkable against published price sheets, and should be re-verified per model before being quoted as general truth.

## Assessment

Token Meter is what agent observability looks like when you accept that the harness, not the model, is where the money leaks. Its most durable idea is not the dashboard but the `unavailable ≠ 0` rule: a cost tool's honesty about its own ignorance is a feature, and most vendor tools fail it by rounding missing evidence to free.

## Related

- [[concepts/token-economics]] — macro price curves; Token Meter is the session-level instrument
- [[concepts/prompt-caching]] — the cache-write asymmetry is a cache-invalidation cost story
- [[concepts/context-engineering]] — dead tool definitions are context waste
- [[concepts/ai-observability]] — the hosted/production-side counterpart
- [[concepts/tokenmaxxing]] / [[concepts/token-capital]] — the incentive pathologies Token Meter lets you see
- [[entities/pratik-bhavsar]] — promoter/contributor (his `Optimise your tokens` line opens the 30x-taste essay)
- Owning org: **Splunk** (no entity page yet) — corporate open source under MIT

## Sources

- `raw/articles/2026-12-12_github_splunk-token-meter.md` — GitHub README + repo metadata scrape (Dec 15, 2026)
- `raw/articles/2026-12-15_pakodas_token-meter-token-optimization-stub.md` — Pratik Bhavsar's promotion of the tool inside his 30x-taste essay
