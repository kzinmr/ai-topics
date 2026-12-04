---
title: "Rex Terminal (Superlogical)"
created: 2026-12-04
updated: 2026-12-04
type: concept
tags:
  - coding-agent
  - developer-tools
  - terminal
  - agent-infrastructure
  - gui
sources:
  - raw/articles/2026-12-04_superlogical_rex-ga.md
  - https://news.ycombinator.com/item?id=50749139
confidence: high
related:
  - [[concepts/coding-agents/coding-agents]]
  - [[concepts/ext-ebpf-agent-harness]]
---

# Rex Terminal (Superlogical)

**Rex** is Superlogical's AI-native terminal multiplexer built on **libghostty** (Mitchell Hashimoto's Ghostty terminal library). It went GA for everyone on 2026-12-03 (~908 HN points, ~300 comments), and quickly became a reference point in the "terminal as agent cockpit" discussion.

## What it is

- A terminal multiplexer (SSH-first, cross-device): Mac, Linux, iOS clients; servers reachable from any device; sandbox-aware workflows.
- **Agent skills for window management** — its signature feature: coding agents can themselves create windows, name them, arrange panes, and publish real-time status of work-in-progress, next steps, and decisions needed. Users report agents opening live eval-progress panes during long sessions.
- mitchellh's endorsement framed it as "the multiplexer for all work, not just terminals."

## HN reception themes

- **Agent-cockpit framing**: several power users run multiple Rex sandboxes as ephemeral agent workers, with an orchestrating agent spinning up Rex servers on demand (Freestyle/Boxd-style providers) — terminal multiplexing as agent-orchestration UI.
- **Closed-source complaint**: unlike Ghostty, Rex is proprietary; commenters noted the asymmetry with demands for open source on Claude Code/GitHub, and the absence of an Android build.
- **Terminal-vs-GUI debate**: the thread asked whether coding agents temporarily revived the terminal before agent UIs re-consume it; the counter-view is that composable, observable terminal tooling remains the only way to *audit* what agents do.

## Related

- [[concepts/coding-agents/coding-agents]] — the workload Rex is designed around
- [[concepts/ext-ebpf-agent-harness]] — complementary layer: Rex arranges agents, eBPF-style instrumentation observes them

## Sources

- https://www.superlogical.com/updates/rex-available-to-everyone
- HN: https://news.ycombinator.com/item?id=50749139
