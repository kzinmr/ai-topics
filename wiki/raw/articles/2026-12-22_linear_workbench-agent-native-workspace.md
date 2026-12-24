---
title: "Linear Workbench — an agent-native workspace"
type: article
source_url: https://linear.app/workbench
announced_by: "@karrisaarinen (Karri Saarinen, Linear CEO)"
announced_date: 2026-12-22
captured: 2026-12-24
captured_by: x-accounts-scan
status: partial
tags: [announcement, linear, project-management, coding-agents]
---

# Linear Workbench — an agent-native workspace

**Note on capture**: The linear.app product page is a `lookalike_tld` `.app`
domain that the cron security scanner blocks for direct curl, and the page is a
waitlist-gated beta. Content below is reconstructed from Karri Saarinen's own
announcement tweets (fetched in full via xurl, not the truncated scan snippet)
and the scan's link `description` fields. Verbatim tweet text is quoted as the
author's own framing.

## Announcement (Karri Saarinen, Dec 22 2026)

Karri Saarinen announced Workbench as a single-reply chain under a Linear-posted
framing tweet. Verbatim:

> @linear **Workbench** is new built in space for working on projects, documents,
> and code. You have the agents (cloud, local, custom ones) in there with
> project/team/customer context, terminal, live browser and review interface.

Link card (`linear.app/workbench`): *"Linear Workbench – Linear — The best place
to build with agents. Request beta access today."*

## Root framing tweet (why Linear is building it)

The Workbench reply chains to a Karri root tweet stating Linear's thesis:

> This is what we believe as well at @linear. Building a system around the needs,
> ideas, ways to work on it manually or automatically, and review against team or
> customer context. We operate this way and its becoming very powerful and easy
> for the team to make useful progress.

## Product shape (from the announcement)

- A **single built-in space** unifying three artifacts Linear already ships
  separately: **projects, documents, and code** — i.e. it composes Linear's
  issue/project surface, the Dec-17 Documents surface (external sharing), and
  the Nov Coding Sessions / Diffs code surfaces into one workspace.
- **Agents are first-class occupants of the space** — explicitly three kinds:
  **cloud, local, and custom** agents. This is the same agent-runtime plurality
  as [[entities/toad|Toad]]'s multi-agent support and the ACP protocol, but
  surfaced inside a product-management tool rather than a terminal.
- Agents arrive **with context preloaded**: project / team / customer context.
  This is the "customer context" thread continued by the sibling product
  [[2026-12-22_linear_signals-customer-feedback-to-work|Signals]].
- The space bundles a **terminal, a live browser, and a review interface** —
  i.e. the agent needs an execution environment (terminal), a verification
  surface (live browser), and a human check (review) co-located with the work.
- Positioning line: *"The best place to build with agents."* Currently
  **beta-gated** (request access).

## Reading / significance

- Workbench is the consolidation step after Linear's 2026 agent-product arc:
  Linear Agent (May) → Coding Sessions (Nov) → Documents external sharing +
  Workbench + Signals (Dec). The through-line is Linear positioning itself not
  as an issue tracker that *calls* agents but as the **workspace agents live in**
  alongside humans, with the human-side primitives (review interface, live
  browser) kept next to the agent-side primitives (terminal, context).
- The "cloud, local, custom" trio signals Linear is deliberately staying
  runtime-agnostic rather than betting on one vendor's hosted agent — consistent
  with the coding-agent-agnostic posture it took in the Nov-3 Coding Sessions
  post (recommending Linear-managed sandboxes over a specific vendor cloud).

## Source

- Karri Saarinen tweet chain (xurl direct-ID lookup, ids 2135434837825864143 /
  2135433983290978494 / root 2135432464659292455), Dec 22 2026.
- https://linear.app/workbench (link card title + description; page not scraped —
  `.app` TLD blocked in cron).
