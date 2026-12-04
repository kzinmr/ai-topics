---
title: "Lifestream — local-first personal-life record for AI agents"
type: event
created: 2026-12-04
updated: 2026-12-04
tags:
  - announcement
  - agent-memory
  - local-first
  - mcp
  - privacy
  - personal-ai
  - ai-agents
  - open-source
  - tool
sources:
  - https://trylifestream.com/
  - https://github.com/shlokkhemani/lifestream
  - raw/articles/github.com--shlokkhemani-lifestream--2026-12-02.md
  - https://x.com/shloked/status/2128227288928207234
---

# Lifestream — local-first personal-life record for AI agents

Launch/iteration announcement (Dec 2, 2026) by [[entities/shloked|Shlok Khemani]]: **Lifestream**, an open-source Mac app that continuously records your digital life and exposes it to AI agents over MCP.

## What it is

> "A record of your life, updated as you live it, owned by you, and readable by the agents you choose." — repo tagline

- **Capture**: 40+ connectors — WhatsApp, iMessage, Gmail, Google Calendar, Photos / Google Photos, Apple Health, WHOOP, Notes, Granola, calls, Spotify, browsing history, GitHub, plus ChatGPT / Claude / Claude Code / Codex conversation logs. Screen + call audio on the Mac; location, motion, photos and voice notes via an iOS 26 TestFlight app. Backfills years of history from Google Takeout / iPhone backup / ChatGPT, Claude, Spotify and Google Maps exports.
- **Storage**: one **encrypted folder on the Mac**, fully local. "Nobody at Lifestream" operates a service that receives your data. Requires Apple silicon, macOS 14.2+; notarised build produced from a commit on `main`. Free; ~3 GB/week Mac + 5 GB iPhone.
- **Agent access**: ChatGPT, Claude, Instinct, Muse and Grok Bot read the record **through MCP**, scoped per agent by connector *and* time span, revocable at any time. Per-task model routing, including a local model on the Mac.
- **Accountability UI**: Settings › Privacy › "What left Lifestream today" itemises what went to each company, and shows each item as the model actually received it — a tamper-evidence affordance rare in personal-memory tools.
- **Retrieval surface**: whole-life natural-language search, plus Timeline / People / Places views mirrored on iPhone.
- **Extensibility**: for a source with no connector, "add a connector with your coding agent".

## Dec 2 update

Root announcement tweet: search is **"now 10x more efficient and 2x faster"**, framed as an agent capability unlock —

> "It's hard to describe how magical it feels for an agent to search your entire life (every message, email, photo, note, AI conversation and screen session, plus 40+ other sources) to find literally anything, or to connect dots you'd never be able to yourself. Today we search our own lives like cavemen."

No methodology published for the 10x/2x figures — first-party claims.

## Why it matters

Sits at the junction of two threads this wiki tracks separately: [[concepts/ai-agent-memory]] (persistent personal context, cf. [[concepts/lifelong-agent-memory]]) and the MCP-as-data-plane pattern ([[concepts/mcp]] tool exposure). Unlike cloud memory products (ChatGPT memory, see [[concepts/gpt/chatgpt-memory-bitter-lesson]]) it inverts the trust model: data never leaves the device and the *agent* connects outward. Same author lineage as ChatFerry and his agent-memory research ([[entities/shlok-khemani]]).

## Notes / gaps

- No third-party security review of the encrypted-folder / MCP-sharing design at capture time.
- Mac is a single point of availability (iPhone is a collector, not a store).
- "Chat" requires a paid ChatGPT/Claude plan or an OpenRouter key with credit.

## Related

- [[concepts/ai-agent-memory]]
- [[concepts/lifelong-agent-memory]]
- [[concepts/local-first-architecture]]
- [[entities/shloked]] — author
- [[concepts/mcp]]
