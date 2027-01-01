---
title: "SEO in Amp with Spaces, schedules and role threads"
source: https://seoskill.dev/guides/ampcode-seo
author: Ian Nuttall (@iannuttall) — "Written by AI and Ian Nuttall"
shared_by: "@iannuttall"
tweet: https://x.com/iannuttall/status/2138654554484805671
tweet_date: 2026-12-31
scraped: 2027-01-01
type: raw-article
note: >
  Official SEO Skill guide for running SEO inside Amp (ampcode). Partial scrape —
  the page is a long SPA; captured the core substance (setup prompt, role-thread model,
  scheduled-run loop, event triggers). Pricing: new accounts get $1 free research once
  a Search Console site is connected; seo_submit to Google at $0.10/URL on a paid plan.
---

# SEO in Amp with Spaces, schedules and role threads

Written by AI and Ian Nuttall. "More than 20 years in SEO. Founder of Practical
Programmatic ... URL Monitor, sold for $250,000. 81.8k followers on X."

## TL;DR (from the page)

> SEO Skill lets Amp fix your SEO and win customers from Google and AI search. Add it
> to your Amp account once and every thread can read your Search Console, analytics and
> research data, in orbs and in Puck. Then give the site its own Space, split the work
> into an analyst, a marketer and a developer thread, and put each one's repeat jobs on a
> schedule. Each run opens a pull request per change and only comes back to you when it
> needs a decision.

## How to do SEO in Amp (the setup prompt)

The guide ships a copy-paste Amp prompt that drives the whole onboarding. Key mechanics:

- Add the hosted MCP server: `amp mcp remote --personal add seoskill https://seoskill.dev/mcp --auth oauth`
  (or add it at ampcode.com/settings/mcp-servers).
- OAuth sign-in with Google creates a free seoskill.dev account.
- `seo_sites` lists connected Search Console properties; `seo_next` returns the next job
  for a site. First step writes the *business context* with the user.
- Then `seo_next` with `autopilot true`: agree cadence + what may auto-merge, and set up a
  **scheduled run on an orb thread** in the site's project, which **opens a pull request for
  each change and snoozes until a run needs the human**.
- Research (keywords, competitors, backlinks, AI answers) works without the user's own key —
  it uses the plan's usage / free credit. Paid plan also submits pages to Google through
  `seo_submit` at **$0.10 a URL** (no Index My Site sign-up); Bing via IndexNow is free.
- Usage guardrails baked into the prompt: at 50% / 80% / all-of-usage the agent tells the
  user in one line and offers the next step; on `USAGE_LIMIT` it pauses paid actions and
  keeps going with free tools. **A scheduled run never picks/changes the plan, buys a top-up,
  or adds a site to the weekly audit** — it puts the question in its summary for the human.

## What Amp needs to run SEO Skill on a schedule

| Where it runs | An orb for each thread, resumed when a run is due |
|---|---|
| How it connects to SEO Skill | `amp mcp remote`, or MCP server settings on ampcode.com |
| What holds the schedule | Schedules on each role thread, set in plain words |
| How changes ship | A pull request per change from the orb's checkout |
| Needs your machine on | No — orbs run in Amp's cloud |

## The scheduled-run loop

1. **The schedule wakes the role thread** — Amp wakes the agent with the saved prompt and
   resumes the orb when the job needs the repository.
2. **Each run gets a fresh thread** — a schedule can start a new thread per run so "last
   week's context never crowds this week's job"; the role thread keeps the history.
3. **SEO Skill picks the jobs** — the run calls `seo_next` and works through the due jobs
   with Search Console data behind each one.
4. **It asks only when it needs you** — snooze the role thread and runs keep going; a run
   needing approval asks in its own thread, which shows up in the sidebar.

## One Space per site

- A **Space** is where a team directs work on one site; threads started from its chat appear
  as cards with live status.
- One Space per site/client: set the goal (e.g. "more sign-ups from non-branded search") and
  the site's project; every thread the Space starts runs in that repo.
- Keep the **business context in a skill** — who it sells to, competitors, voice; every run
  reads it before writing.
- Write down who owns what (a routing note in the Space). Link a Slack channel so @Amp
  mentions there send requests to the Space.

## Role threads (standing thread per role)

Each role has a short handbook: what it does, what it may change, when it must ask.

- **Analyst** — reads Search Console / GA / Bing, writes weekly+monthly reports; changes nothing.
- **Marketer** — writes briefs, pages, social posts from gaps SEO Skill finds; checks each draft with `seo lint`.
- **Developer** — runs weekly SEO jobs, fixes technical issues (redirects, canonicals, sitemaps), opens a PR per change.
- **Designer** — works on conversion pages (pricing, onboarding, CTAs).
- **Team lead thread** — sets up role threads, checks first runs, fixes a handbook when a role keeps getting something wrong.

## Which jobs to schedule

- Developer's **weekly SEO run** (Mon AM): `seo_next`, work due jobs, PR per change.
- Analyst's **weekly report**: clicks/queries/pages vs last week, what merged changes did, what AI answers cite.
- Analyst's **daily index check**: pages dropped out of Google, each with what to do; quiet when nothing needs work.
- Marketer's **monthly content refresh**: pages losing clicks / stuck off page one, each with a brief.
- Developer's **monthly fact check**: prices/plan limits/product claims checked against what the product does today.

## Event-driven wake-ups (not just timers)

- **CI results**: subscribe a thread to GitHub CI for its PR; it returns to fix a failing check.
- **PR comments**: review comments wake the thread that opened the PR so it answers without being restarted.
- **Webhooks**: an Amp plugin can give an orb a webhook so a form submission or deploy starts an SEO job.
- **Read-only checks first**: point feedback/failure reports at a thread that only reads and reports.

## Note on scrape completeness

The live page is a JS-heavy SPA; the scrape captured the rendered prose through the
"How do I connect Amp to SEO Skill?" section but is truncated there. The captured portion
contains all substantive content needed for the wiki. Author-reported figures ($250k URL
Monitor sale, follower counts, $1 free credit, $0.10/URL) are author-claimed, not
independently verified.
