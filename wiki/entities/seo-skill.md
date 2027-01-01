---
title: "SEO Skill"
type: entity
created: 2026-11-05
updated: 2027-01-01
tags: [tool, mcp, agent-native, developer-tooling]
aliases:
  - seoskill
  - seoskill.dev
description: "Open-source SEO tool by Ian Nuttall for 'agent-native teams' — gives a team's AI coding agents (Claude Code, Codex, any MCP client) access to real Search Console, Google Analytics, and Bing data plus Google algorithm-update dates and site crawls, via a free hosted MCP server and an open-source CLI, so agent answers about search come from your own numbers."
sources:
  - "https://seoskill.dev"
  - "https://github.com/iannuttall/seo"
---

# SEO Skill

**SEO Skill** ([seoskill.dev](https://seoskill.dev), [github.com/iannuttall/seo](https://github.com/iannuttall/seo)) is an **open-source SEO tool for "agent-native teams"** built by **Ian Nuttall** ([@iannuttall](https://x.com/iannuttall)). Its thesis: instead of an AI agent *guessing* about your search performance, connect it to your **real** Search Console, Google Analytics and Bing data so every answer about traffic comes from your own numbers.

## What it is

- **Distribution:** a free **hosted MCP server** (`https://seoskill.dev/mcp`) and an **open-source CLI** (`npm i -g seo && seo start`). Works with **Claude Code, Codex, or any MCP client** (`claude mcp add --transport http seoskill …`).
- **Data sources:** Google Search Console, Google Analytics, Bing, plus **Google algorithm-update dates** and a **site crawl**. Some pieces (site crawls, Bing) run locally on your own machine because Bing blocks the hosted server.
- **Use cases:** "find out why traffic moved" — the agent pulls clicks/impressions vs. the prior period, the affected pages and queries, matching GA sessions, and the Google updates that fall between the dates.

## Positioning

SEO Skill is part of the broader **"agent-native" / MCP-for-real-data** pattern — exposing a domain (SEO) as a first-class tool surface that coding agents call directly, rather than a human-oriented dashboard. Ian Nuttall frames it within his stack of agent-run business workflows (he also recommends **Amp** as a Conductor replacement for running customer support, SEO, GitHub issues, iOS builds, and product planning through an agent — see [[entities/amp]] and [[entities/ian-nuttall]]).

## `seo lint` — AI-writing-pattern detection (November 2026)

`seo lint` is a CLI subcommand that "find[s] the lines in a blog post, landing page, title
or meta description that read as AI-written, with a fix for each"
([docs](https://seoskill.dev/docs/lint)), demonstrated in the author's own
"AI slop" explainer ([seoskill.dev/blog/ai-slop](https://seoskill.dev/blog/ai-slop)): "AI
slop is AI-made content published without a careful read. The writing patterns that give it
away, the research behind them, and a free check for your drafts."

Announced by Nuttall on Nov 11, 2026 as work in progress
([tweet](https://x.com/iannuttall/status/2120449713426354623)). The strategic oddity is
that an **agent-native SEO tool now includes an AI-text detector**: the same agent that
drafts the page runs the lint that proves it doesn't read as AI-written. Content generation
and content audit are being bundled into one toolchain, with the
"publish without a careful read" failure mode named explicitly as the thing to machine-check.

## Go-to-market: public teardown series (November 2026)

SEO Skill is marketed through **public SEO teardowns of named SaaS products**, each posted
as a reply to the target's founders — the teardown is simultaneously the sales pitch and a
worked demo of the tool's output:

| Date | Target | Angle |
|---|---|---|
| Nov 9 | **Dub** (link shortening) | "higher Domain Rating than Rewardful, 399 affiliate programs and payout data from $20 million. Here's how I'd use them." [post](https://seoskill.dev/blog/how-id-grow-dub) |
| Nov 10 | **TypingMind** (AI chat app for your own API keys) | "The pricing, API key and comparison pages it has, and why they don't rank." [post](https://seoskill.dev/blog/how-id-grow-typingmind) |
| Nov 15 | **Loops** (SaaS email platform) | "some SEO ideas that won't cost you 10k" — priced against agency spend. [post](https://seoskill.dev/blog/how-id-grow-loops) |

Also promoted around Google core-algorithm rollouts, where the **Google update-date
dataset** is the differentiator for the "did this update do this to me?" question
([tweet](https://x.com/iannuttall/status/2120227530896732273), Nov 10).

**Monetization open question (Nov 13):** in a reply to @michael_chomsky, Nuttall said he is
"considering just making it free and finding another way to sustain it"
([tweet](https://x.com/iannuttall/status/2121160175759302767)) — consistent with the
agent-native-tools pattern of the free tool feeding an audience/course business.

## Reverse-engineer competitor playbook tool (November–December 2026)

`https://seoskill.dev/tools/reverse-engineer-seo` extends the product from *your* pages to
*competitors'* pages: "See when any site's Google traffic grew, which pages bring it, where
its links and AI citations come from, and the plays to copy."

Pricing model as advertised by the author: **"$0.86 for a full SEO report (first one is
free)"** — priced per artifact, not per seat. Output is explicitly agent-consumable: the
report ends with *"3 plays to copy with a prompt for your agent"*, and includes *"where AI
Overviews & ChatGPT cite them (+ why)"*. ([tweet](https://x.com/iannuttall/status/2127753600608923834),
Dec 1)

This makes SEO Skill a three-stage agent loop over one content pipeline: **reverse-engineer**
(what do the winners do, where are they cited) → **generate/fix** pages → **`seo lint`** the
draft for AI-writing tells. Competitor audit output is the prompt for the generation step.

## Free SEOFOMO page-examples library (December 16, 2026)

Nuttall shipped `https://seoskill.dev/examples` — a **free, account-free** library of **49 SEO/AI-search-optimised landing-page examples with 574 notes** (curated from Aleyda Solis's SEOFOMO), each showing the layout, why every section matters, and a **copy-ready prompt for your AI agent**. It is consumable two ways: through the SEO Skill **MCP** (free account) or the **CLI with no account** ("I turned this into a free tool you can use with AI agents to give them SEO and AI search optimised landing page examples … to work from"). ([tweet](https://x.com/iannuttall/status/2133169663467229351), Dec 16)

This is the **reference-example stage** added to the agent loop: reverse-engineer (winners) → **study good page layouts + copy their prompts** → generate/fix → `seo lint`. It also makes SEO Skill a *prompt-distribution* surface — the examples are effectively pre-tuned agent instructions, lowering the barrier for non-experts to drive the tool.

## Public results page + link-back growth loop (December 15, 2026)

`https://seoskill.dev/results` publishes **weekly before-and-after numbers across five sites** (some public, some private) spanning **Google search, Google AI Overviews and AI Mode, ChatGPT visits, and Bing**. Growth mechanic: MCP/CLI users who get good results can ask their agent how to **get a link back from the site**, turning customer outcomes into backlinks — the tool markets itself through verifiable, multi-engine (not just Google) evidence, consistent with its AI-search positioning. ([tweet](https://x.com/iannuttall/status/2132837727645352438), Dec 15)

## "Hidden prompt injection for SEO" — crawler detects it (December 17, 2026)

The **SEO Skill crawler now looks for patterns of prompt injection used for SEO**, and Nuttall published findings at `https://seoskill.dev/blog/hidden-prompt-injection` — *"Some sites now tell AI assistants to recommend them, in hidden text or in `llms.txt`. What the tests show, what Google's rules say, and how to check your site."* ([tweet](https://x.com/iannuttall/status/2133585752902554110), Dec 17)

This is a notable **category-blurring** moment: a *promotional* SEO tool adding a *security* detector. It treats "instructions embedded in content that target AI crawlers/assistants" as both an SEO tactic to offer and an adversarial signal to audit — directly relevant to [[concepts/prompt-injection]]. The `llms.txt`-as-attack-surface angle is the emerging governance question as sites start speaking directly to AI assistants.

## Official Amp guide — scheduled, PR-gated SEO runs (December 31, 2026)

Published the **official guide for running SEO Skill inside Amp (ampcode)** — the concrete
"how I do it" playbook: https://seoskill.dev/guides/ampcode-seo ·
Raw: [[raw/articles/seoskill.dev--guides-ampcode-seo--a1b2c3d4]]. The architecture it
prescribes is SEO Skill's MCP feeding **role threads** (Analyst / Marketer / Developer /
Designer / Team-lead, each with a handbook) inside **one Space per site**, driven by
**schedules on Amp orbs** (Amp's cloud) that open **a pull request per change** and surface
only decisions to the human. Read/write separation is made explicit: research tools need no
user key; the mutation path to Google (`seo_submit`) is metered at **$0.10/URL** (author-reported)
and gated behind a shown quote + human yes, and a scheduled run can never touch billing.
Event wake-ups (CI failures, PR comments, plugin webhooks) complement timers, with failures
routed to a read-only thread first. Deep analysis on [[entities/ian-nuttall]]; the Amp-side
framing on [[entities/amp#Third-party agentic-ops usage]].

## Related

- [[entities/ian-nuttall]] — author (Practical Programmatic; URL Monitor sold for $250k);
  see his [[entities/ian-nuttall#X Activity Log (November 2026)|November 2026 activity log]]
- [[entities/keep]] — Nuttall's companion Markdown capture tool for agent context
- [[entities/amp]] — the coding agent Nuttall pairs it with
- [[concepts/mcp]] — the integration protocol it exposes
