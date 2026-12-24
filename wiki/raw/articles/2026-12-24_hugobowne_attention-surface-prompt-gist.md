---
title: "Prompt for your agent: build me a personal attention surface"
type: article
source_url: https://gist.github.com/hugobowne/c6b4a7800214662e8472166919299ddc
author: "@hugobowne (Hugo Bowne-Anderson)"
published: 2026-12-24
captured: 2026-12-24
captured_by: x-accounts-scan
status: full
tags: [personal-software, ai-agents]
related:
  - concepts/attention-surfaces-vs-decision-inboxes
---

# Prompt for your agent: build me a personal attention surface

A drop-in agent prompt by Hugo Bowne-Anderson, shared alongside the
[[concepts/attention-surfaces-vs-decision-inboxes|Attention Surfaces, Not
Decision Inboxes]] essay (with Eleanor Berger). Where the essay argues an
attention surface is something *your agent should build for you*, this gist is
the concrete prompt to bootstrap one. Full text captured verbatim (fetched via
`gist.githubusercontent.com/.../raw`).

## Prompt text

> Build me a personal attention surface where my AI agents and apps can send
> updates, alerts, digests, and items that need my attention, and where I can
> review what matters, respond or act, and hand work back to an agent.
>
> The goal is an owned, low-upkeep surface outside any single chat thread or
> vendor. Do not start coding right away. Work through the four phases below in
> order.

### Phase 1: Research my footprint (read-only)

Before asking any questions, run a fast, lightweight, read-only scan of what it
already knows about the user and environment:

- **Context and traces**: memory/profile files, instruction files (`AGENTS.md`,
  `CLAUDE.md`), lightweight clues from recent agent/chat traces (skim topics;
  don't ingest huge raw logs).
- **Connectors and tools**: configured MCP servers, installed skills, plugins,
  extensions, scheduled automations, visible apps/services (GitHub, email,
  calendar, issue trackers, notes, messaging, self-hosted tools, other agents).
- **Machine and stack**: OS, runtimes, package managers, dev/deploy CLIs
  (Docker, Tailscale, `gh`, cloud CLIs — installed and authenticated?).
- **Interaction patterns**: terminal vs browser vs menu bar vs phone,
  keyboard-first vs visual, light/dark, existing personal tools and design taste.

Constraints: stay within normal accessible paths, skip deep home-dir crawls,
**never display secrets/tokens/private message contents**; note inaccessible
areas and lean on the interview. Share a 5–8 bullet observation summary before
the first question round, inviting corrections.

### Phase 2: Interview me until everything is clear

Design the surface in **short adaptive rounds** (2–4 related questions per
round) until no material ambiguities remain. Rules every round: use the host's
structured question tool (`AskUserQuestion`/`ask_question`, or numbered plain
text); **always recommend a `(Recommended)` default** with brief rationale + a
custom-answer option; skip anything already settled and match depth to the
user's level.

Explore areas as needed: (1) decisions and what gets in the way; (2) purpose &
attention tiers (what lands, what stays out, interrupt vs passive vs digest);
(3) **interface concept** — propose 2–3 genuinely distinct concepts (dense
triage-to-zero inbox, kanban/mission-control board, spatial card dashboard,
calm daily briefing/timeline feed, menu-bar/terminal companion, surface inside
an existing tool) and agree on target surface(s) (web/PWA, menu bar/tray, TUI,
desktop/mobile) + visual direction; (4) interactions & content (one-way vs
two-way loop, triage actions, approve/reject/reply, live status, rich payloads,
organization); (5) additional capabilities (recurring reminders, push with quiet
mode, scheduled digests, starter webhooks); (6) agent/app integration (MCP
server, HTTP REST/webhook API, CLI, agent skill, or a combination); (7)
technical stack & persistence (SQLite local/hosted, Postgres, flat Markdown/Git
files, attachment storage, backups); (8) hosting, access & location (localhost,
background service, home server/VPS/Tailscale, cloud; who reaches it; auth;
on-disk/Git location).

Then present a concise **Build Plan** (UX concept, data model, integrations,
stack, hosting/auth, explicit **v1 scope vs deferred ideas**) and close with a
`(Recommended)` confirm-before-coding question.

### Phase 3: Build, verify, and wire up

After the user confirms the Build Plan:

- **Build a durable v1 vertical slice** — clean, fast, self-owned, decoupled from
  any single agent vendor, intentional responsive UI. Defaults: **idempotent &
  updatable writes** (deduplication keys + in-place status updates so retries/job
  transitions don't spam duplicates); **untrusted-content hygiene** (render item
  bodies safely, prevent XSS/injection, treat stored content as untrusted when
  agents read it back); **clear auth & portable data** (easy backup/migration,
  separate agent credentials from human UI access beyond localhost).
- **Verify locally first**: automated tests for persistence + API/MCP/CLI + core
  workflows; run build/typecheck/tests; start locally and test end-to-end
  (visual browser checks across desktop/mobile viewports if it has a web UI);
  only deploy after local verification, pausing for interactive login/billing.
- **Wire up agents safely**: produce agreed integration artefacts (MCP
  server/config, CLI, starter webhook/script, a short agent-skill/instruction
  snippet covering when to escalate an item, how to categorize/dedup, how to
  fetch an item from its link, how to read and apply standing feedback on
  presentation). Keep self-contained copies; ask before touching global agent
  configs or installing background services.
- **Prove the live loop**: send ≥1 real sample item through the live API/CLI (or
  an automated MCP smoke test if the client needs a restart to load new tools)
  and confirm it renders and updates cleanly.

### Phase 4: Show me how to use it

End with a concise getting-started guide grounded in what was actually built
(exact URLs/paths/commands; never print secrets): (1) start & access (run/stop/
open; where code, DB/files, config/secrets live); (2) connect agents & apps
(copy-paste MCP config, API/CLI examples, agent-skill usage, restart/reload
notes); (3) everyday usage (core workflows, shortcuts, hand an item back to an
agent); (4) **teaching it how I work** — give feedback in plain words ("next
time give me this as a slide", "show me this less often", "break this down"),
stored as a plain file every writing agent reads and adapts to; (5) next steps —
2–3 tailored extensions from Phase-1 findings.

## Reading

The prompt operationalizes the essay's core distinction (build for humans vs
build for agents) as a reusable bootstrap. Notable engineering defaults baked
in: vendor-decoupling, idempotent/deduplicated writes, untrusted-content
rendering hygiene, and a plain-file standing-feedback loop that makes the
surface improve across all writing agents rather than one.
