---
title: "Linear Signals — customer feedback to work, automatically"
type: article
source_url: https://linear.app/signals
announced_by: "@karrisaarinen (Karri Saarinen, Linear CEO)"
announced_date: 2026-12-22
captured: 2026-12-24
captured_by: x-accounts-scan
status: partial
tags: [announcement, linear, project-management]
---

# Linear Signals — customer feedback to work, automatically

**Note on capture**: The linear.app product page is a `lookalike_tld` `.app`
domain blocked for direct curl in cron and is a waitlist-gated page. Content is
reconstructed from Karri Saarinen's own announcement tweets (full text via
xurl) plus the scan's link `description`. Verbatim tweet text is the author's
framing.

## Announcement (Karri Saarinen, Dec 22 2026)

Announced as the first reply in a two-post chain (Workbench is the second):

> @linear **Signals** is our new version of the customer requests. I will intake
> customer/user feedback, then product signals for projects, people and teams.
> So your teams can get automatically funneled customers signals to work on
> every day.

Link card (`linear.app/signals`): *"Signals – Linear — Turn customer signals into
what you build next. Join the waitlist."*

## Product shape (from the announcement)

- A **new version of "customer requests"** — replacing/extending Linear's existing
  customer-request intake (and adjacent to **Linear Asks**, the structured intake
  for product requests already documented on [[entities/linear]]).
- Pipeline: **intake customer/user feedback → distill into "product signals" →
  route to projects, people, and teams.**
- The headline value: **"automatically funneled customer signals to work on every
  day"** — the product closes the loop from raw customer feedback to assigned
  work items without a human triage step in between.
- **Waitlist-gated** (not yet GA).

## Reading / significance

- Signals is the **intake/trigger end** of Linear's agent-native workspace story,
  paired with [[2026-12-22_linear_workbench-agent-native-workspace|Workbench]]
  (the workspace end) announced minutes apart. Together they describe a loop:
  Signals funnels customer → project/issue context, Workbench is where humans +
  agents work that context with terminal/browser/review.
- The "customer context" term is shared between the two announcements — Signals
  generates the customer signals that Workbench's agents carry as preload
  context. Worth reading them as one product moment, not two.
- The "automatically funneled … to work on every day" framing is the same
  ambient-agents / human-in-the-loop pattern seen across Linear's 2026 launch
  arc: surface work to humans only at the decision/review point, let the system
  do intake and routing.

## Source

- Karri Saarinen tweet chain (xurl ids 2135433983290978494 / 2135434837825864143
  / root 2135432464659292455), Dec 22 2026.
- https://linear.app/signals (link card title + description; page not scraped —
  `.app` TLD blocked in cron).
