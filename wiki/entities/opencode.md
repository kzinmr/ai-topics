---
title: OpenCode
created: 2026-04-30
updated: 2026-12-18
type: entity
tags:
  - product
  - coding-agents
  - open-source
  - framework
  - ai-agents
sources:
  - raw/articles/2026-04-30_ramp-inspect-background-agent.md
  - https://github.com/anomalyco/opencode
  - https://opencode.ai/
  - https://github.com/anomalyco/opencode/releases
  - https://deepwiki.com/anomalyco/opencode
  - https://github.com/sst
related:
  - "[[entities/ramp]]"
  - "[[entities/inspect]]"
  - "[[entities/pi]]"
  - "[[entities/codex]]"
  - "[[entities/claude-code]]"
  - "[[concepts/agent-harnesses]]"
  - "[[concepts/modal-sandboxes]]"
  - "[[concepts/coding-agents/background-coding-agent]]"
---

# OpenCode

> **OpenCode is the most popular open-source AI coding agent** — 155K GitHub stars, MIT license, 850+ contributors, 6.5M monthly developers. Provider-agnostic with 75+ LLM providers, LSP integration, multi-session support, and TUI/Desktop/IDE interfaces.

## Basic Information

| Field | Value |
|------|------|
| Developer | Anomaly (SST creators) |
| Repository | [anomalyco/opencode](https://github.com/anomalyco/opencode) |
| Language | TypeScript |
| License | MIT |
| GitHub Stars | **155K** (May 2026) |
| Monthly Active Developers | 6.5M |
| Release Frequency | Every ~8 hours (788+ releases) |
| Official Site | [opencode.ai](https://opencode.ai) |
| X/Twitter | [@opencode](https://x.com/opencode) |
| Discord | opencode.ai/discord |

## Key Features

### Multi-Interface
- **Terminal UI (TUI)** — Interactive CLI with built-in agents
- **Desktop App** — Tauri-based native desktop (macOS, Linux, Windows)
- **IDE Extensions** — VS Code, Zed
- **Web** — Documentation and GitHub integration

### Agent System
| Agent | Description |
|-------|-------------|
| **build** | Default agent — full access for development work (edit, bash) |
| **plan** | Read-only agent for analysis and code exploration (denies edits, asks before bash) |
| **@general** | Built-in subagent for complex searches and multistep tasks |

### Built-in Tools
- **bash** — Shell execution
- **edit** — File modification
- **read** — File reading
- **write** — File creation
- **grep** — Search within codebase
- **glob** — File pattern matching
- **task** — Task management

### Provider Support — 75+ LLM Providers
OpenCode is provider-agnostic via [Models.dev](https://models.dev) integration:
- OpenAI (GPT-5, o-series)
- Anthropic (Claude Opus/Sonnet/Haiku)
- Google (Gemini)
- OpenRouter (100+ models)
- **Local**: Ollama, llama.cpp, LM Studio
- **Copilot**: Authenticate with GitHub Copilot account
- **ChatGPT**: Authenticate with ChatGPT Plus/Pro account
- Any OpenAI-compatible API

### GitHub Integration
- **Triage issues** — Explain issues automatically
- **Fix and implement** — Auto-create branches + PRs
- **PR review** — Comment on PR code lines
- **Secure** — Runs inside GitHub runners

### LSP Integration
Native Language Server Protocol support for 20+ languages — enables semantic code understanding for the agent.

## Architecture

**Client-server architecture**: Core server runs locally or remotely, accessible via SDK. Desktop app built with Tauri.

**Multi-session**: Start multiple agents in parallel on the same project.

**Share links**: Share session links for debugging and collaboration.

## Recent Developments

- **OpenCode Go** — $10/mo premium tier (optional, open-source core remains free)
- **OpenCode Zen** — Experimental simplified interface
- **OpenCode Enterprise** — Self-hosted deployment
- **Desktop app** — Native Tauri desktop with VS Code extension
- **iOS app (TestFlight beta)** — as of Oct 9, 2026, Dax Raad opened up additional TestFlight slots for the OpenCode iOS app ([beta link](https://testflight.apple.com/join/EnFsKYQ1)), extending OpenCode from terminal/desktop to mobile.


### OpenCode Browse (November 2026)

OpenCode shipped **Browse** ([product page](https://opencode.ai/product/browse), [HN 50523459, 281pts](https://news.ycombinator.com/item?id=50523459); raw: `raw/articles/2026-11-17_opencode_opencode-browse.md`): an MCP-style bridge that lets coding agents drive the developer's **real local browser** (Chrome, Edge, Brave, Arc, Helium, Vivaldi, Opera, Chromium; no Firefox at launch) rather than a sandboxed instance.

- HN reception: overlaps with the Playwright MCP server approach (grant access to already-open pages/sessions); commenters warned about the lethal trifecta and recommended separate browser profiles. Several noted connection instability ("have to rerun `browse pair`"; a persistent-sessions PR exists: anomalyco/opencode#63002) and repeated a broader criticism that OpenCode ships ~3 projects/week with thin security review.
- Counterpoint from users: "just ask my agent to do stuff with a browser and it figures it out" — the built-in browser tool competes with this product surface.

## Why Ramp Chose OpenCode

Ramp selected OpenCode for their **Inspect** background coding agent due to:
1. **Server-first architecture** — designed for cloud deployment, not local IDE use
2. **Typed SDK** — robust tool integration and type-safe agent interactions
3. **Open-source** — agents can read their own source code (self-documenting)
4. **Headless operation** — no GUI requirement

## Ecosystem

- **Homebrew tap**: `brew install anomalyco/tap/opencode`
- **SDK**: JavaScript SDK for custom integrations
- **MCP support**: Model Context Protocol for external resource access
- **Desktop apps**: macOS (ARM/x64), Linux (deb/rpm/AppImage), Windows
- **Company**: Anomaly — GitHub org `sst` ("We've moved to github.com/anomalyco",
  verified via GitHub API 2026-12-17); org bio "For whatever you build.", site
  anoma.ly, X @anomalyco. Public org members include Dax Raad (`thdxr`), Adam
  Devin (`adamdotdevin`), Aiden Cline (`rekram1-node`, bio "Building OpenCode"),
  Simon Klee, Filip Hejmowski, Dan Smolsky.

## v2.6.0 — Electron replaced by native Rust ("Rune") (Dec 17, 2026)

OpenCode v2.6.0 dropped Electron for a native Rust stack ("Rune"): **up to 100x faster startup, ~40 MB CPU / 90 MB GPU** in Windows Task Manager, up to **40% smaller installers**, zero Chromium at launch, automatic v2.5.1 migration, and the same app served in the browser. Experimental "Psychoscript" GUI plugins allow extending Desktop with zero-build plain JavaScript (`.js`) plugins. HN 50936753 (953 pts). Raw: `raw/articles/2026-12-18_opencode.ai_changelog_v260--a510a314.md`.

## Related

- [[concepts/jay-v]] — co-founder and CEO of parent company Anomaly (identity resolved 2026-12-19: Jayanth Velayudhan, @jayair)
- [[entities/dax-raad]] — co-founder and public face

## Comparison Highlights

| Aspect | OpenCode | Claude Code | Pi |
|--------|----------|-------------|----|
| Open Source | ✅ MIT | ❌ Proprietary | ✅ MIT |
| GitHub Stars | **155K** | N/A | 45.5K |
| Providers | 75+ (Models.dev) | Anthropic only | 20+ (OpenAI-compatible) |
| Sub-agents | ✅ | ✅ | ❌ (by design) |
| Desktop App | ✅ (Tauri) | ✅ | ❌ |
| Learning curve | Medium | Low | High (context engineering) |
