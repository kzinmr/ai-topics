---
title: "Ian Nuttall"
tags: [person]
sources: []
created: 2026-04-24
updated: 2027-01-01
type: entity
---


# Ian Nuttall

**URL:** https://ian.is
**Blog:** ian.is
**Twitter/X:** @iannuttall
**GitHub:** https://github.com/iannuttall
**Projects:** Playbooks.com, Create Pages, Typemat, Practical Programmatic, Claude-Agents, MCP-Boilerplate
**Location:** Nottingham, United Kingdom

## Overview

Ian Nuttall is a serial indie hacker and developer-tools builder based in Nottingham, UK. He describes himself as a "serial internet biz builder with multiple 6 & 7 figure exits" who "makes software with AI and talks about it." His work sits at the intersection of programmatic SEO, indie business building, and AI-assisted development tooling.

Nuttall gained prominence in the indie-hacker community for building and acquiring programmatic SEO tools, most notably acquiring Typemat (a free pSEO page generator) and creating Create Pages (a platform for automated content creation). His website ian.is serves as his personal brand hub, while Practical Programmatic (practicalprogrammatic.com) is his content platform where he shares detailed tutorials and strategies for programmatic SEO — a technique he has used to drive millions of monthly pageviews to his properties.

In 2025–2026, Nuttall emerged as a significant voice in the AI coding tools space. His GitHub repositories for Claude Code — including `claude-agents` (2,041+ stars), `claude-sessions` (1,178+ stars), and `mcp-boilerplate` (1,016+ stars) — have become go-to resources for developers adopting AI-powered coding workflows. His practical, no-nonsense approach to AI-assisted development focuses on shipping features, avoiding context drift, and building profitable tools.

His philosophy is captured in his Twitter bio: "TLDR; I make software with AI and talk about it. Serial internet biz builder with multiple 6 & 7 figure exits. Always learning."

## Timeline

| Date | Event |
|------|-------|
| 2014 | Created GitHub account (@iannuttall) |
| ~2018 | Began building programmatic SEO sites using PHP and CSV files |
| 2020 | Launched Practical Programmatic blog and courses |
| 2021 | Published the viral "How I Built a $20,000/mo Programmatic SEO Business" tweet (370K+ views, 3,500+ bookmarks) |
| 2022 | Built Niche Site Metrics — a directory of profitable niche site ideas |
| 2023 | Created IndexMeNow, a Google Indexing API tool; built $30K MRR membership site using WordPress |
| 2023 | Published $7M portfolio acquisition strategy using aged domains and cold email |
| Jan 2024 | Acquired Typemat.com, a free programmatic SEO page builder |
| 2024 | Published comprehensive "Best Programmatic SEO Tools" guide based on real-world usage |
| 2025 | Shifted focus to AI development tools; began publishing Claude Code tips and techniques |
| Jun 2025 | Released `claude-sessions` — slash commands for Claude Code session tracking (1,178+ stars) |
| Jul 2025 | Released `claude-agents` — custom subagents for Claude Code (2,041+ stars) |
| Aug 2025 | Published viral thread on "Best practices to stop Claude Code being 'dumb'" |
| Sep 2025 | Published guide on custom Cursor modes at playbooks.com/modes |
| Oct 2025 | Launched Playbooks.com — a curated directory of agent skills and MCP servers |
| Feb 2026 | Released `mcp-boilerplate` — Cloudflare MCP server template with auth and Stripe (1,016+ stars) |
| Feb 2026 | Released `ralph` — minimal file-based agent loop for autonomous coding (851+ stars) |
| Feb 2026 | Released `dotagents` — centralized location for hooks, commands, skills, and AGENT/CLAUDE.md files |
| 2026 | Published comprehensive Claude Code workflow guide at 10xdevelopers.dev |
| 2026 | Active contributor to RSSNext/Folo, Raycast extensions, and Subscribe Openly |
| Nov 2026 | Launched **SEO Skill** (seoskill.dev) — open-source MCP + CLI giving AI agents (Claude Code / Codex) real Search Console, GA and Bing data |
| Nov 5, 2026 | Endorsed **Amp** (@AmpCode) as a Conductor replacement for running customer support, SEO, GitHub issues, iOS builds/ASO, and product planning through an agent |

## Core Ideas

### Programmatic SEO as a Business Moat

Nuttall's core business philosophy centers on programmatic SEO — creating large volumes of data-driven, template-generated pages to capture long-tail search traffic. He has driven over 1 million monthly pageviews to his products using this approach.

His key insight: **"If you have a product with a lot of data, using that is perfect for pSEO because it means your content and data together is a moat against the competition."** This isn't just about generating pages — it's about combining proprietary data with SEO strategy to create defensible assets that competitors can't easily replicate.

He also emphasizes topical authority: **"Programmatic SEO also lets you cover topics more thoroughly to increase 'topical authority' (basically how Google thinks you are to the keyword topic)."** By creating hundreds or thousands of related pages targeting long-tail variations, you build domain-level relevance that compounds over time.

### Go Slower with AI Agents

One of Nuttall's most counterintuitive tips for AI-assisted coding is to **"GO SLOWER!"** In his widely-circulated Claude Code tips guide, he argues:

> "For deep work, slow down. Understanding your code is 100x better. You'll lose track of your context and codebase. Don't rush by launching 6 agents and 20+ subagents."

This philosophy extends to his `claude-sessions` project, which implements structured session tracking and logging so developers can preserve context across multiple AI coding sessions. Rather than letting the agent spiral into confusion, Nuttall advocates for disciplined, methodical workflows.

### The AI Loop of Death and How to Escape It

Nuttall coined the term "AI loop of death" to describe when an AI coding agent spirals, breaks things, and can't fix itself. His solution: a 4-rule task management system that prevents context degradation:

1. **Plan first** — use Claude Desktop in open-ended conversation to discuss MVP features, tech stack, and packages before coding
2. **Use structured session logs** — document every session so context can be restored after `/clear`
3. **Clear early** — use `/clear` as soon as you hit a good stopping point, rather than letting context degrade
4. **Subagents sparingly** — use them for understanding and planning, then save and clear before continuing

His `ralph` project implements a minimal file-based agent loop that avoids these problems by design — using the filesystem as persistent state rather than relying solely on the LLM's context window.

### Build in Public, Share the Playbook

Nuttall is a prolific sharer of knowledge. His tweet threads on programmatic SEO routinely garner hundreds of thousands of views and thousands of bookmarks. He believes in giving away the playbook:

> "My programmatic SEO portfolio gets 80+ million impressions and 1+ million clicks a month — on autopilot. So... here's everything I know about programmatic SEO in 2025."

This generosity is strategic — it builds audience, authority, and a flywheel of engagement that feeds his businesses. His "alternatives" content strategy (building comparison pages for competing pSEO tools) is itself a demonstration of the programmatic SEO techniques he teaches.

### MCP Servers Are the New Micro-SaaS

In early 2025, Nuttall began championing [[concepts/mcp]] servers as a new category of micro-SaaS products. His viral post "10 MCP BIZ IDEAS TO MAKE $10K+ MRR" argued that everyone was covering *how* to build MCP servers but not *what* to build. His `mcp-boilerplate` project provides a complete Cloudflare-based template with user authentication and Stripe integration for paid tools — effectively lowering the barrier to entry for anyone wanting to monetize MCP servers.

He also released `dotagents` as a centralized location for all hooks, commands, skills, and AGENT/CLAUDE.md files — recognizing that the developer tooling ecosystem around AI coding agents was fragmenting and needed consolidation.

### File-Based State Management

Nuttall's approach to AI agent state management is distinctly file-based rather than database-first. His projects `ralph`, `claude-sessions`, and `dotagents` all use the filesystem as the source of truth for agent state, session logs, and configuration. This philosophy connects to the broader "file system is the new database" movement in AI development, but Nuttall approaches it from a practical indie-hacker angle: files are free, portable, and don't require infrastructure management.

## Key Quotes

> "TLDR; serial internet biz builder, 100+ exits. Always learning. Usually from my mistakes."
> — ian.is

> "I make software with AI and talk about it."
> — Twitter bio

> "My programmatic SEO portfolio gets 80+ million impressions and 1+ million clicks a month — on autopilot."
> — Tweet, March 2025

> "I got sick of the 'AI loop of death' where the agent spirals, breaks stuff, and can't fix it! So I built a 4-rule task management system."
> — Tweet, 2025

> "Vibe coders and new developers coding with AI should be building MCP servers ASAP. An entire market is wide open."
> — Tweet, 2025

> "Back then there was no such thing as a programmatic SEO tool, unless you count PHP and a CSV! (which by the way, I still use both of those every day!)"
> — Practical Programmatic blog, December 2024

> "For deep work, slow down. Understanding your code is 100x better."
> — 10xDevelopers.dev tips

## X Activity Log (November 2026)

Seven posts in the Nov 9–17 window, all product-marketing for his own stack; the volume
itself is the signal — Nuttall is running SEO Skill and Keep as a paired funnel.

### SEO Skill teardown series

A repeatable format: pick a named SaaS product, publish a public SEO teardown on
seoskill.dev, and post it as a reply to the founder. Each teardown doubles as a demo of
the tool.

- **Nov 10** — *How I'd grow TypingMind with SEO*: "The pricing, API key and comparison
  pages it has, and why they don't rank." Targeting his own adjacent product category.
  https://seoskill.dev/blog/how-id-grow-typingmind
  [tweet](https://x.com/iannuttall/status/2120143186576470332)
- **Nov 9** — *How I'd grow Dub with SEO, a full teardown*: leads with the asset angle —
  "It has a higher Domain Rating than Rewardful, 399 affiliate programs and payout data
  from $20 million. Here's how I'd use them."
  https://seoskill.dev/blog/how-id-grow-dub
  [tweet](https://x.com/iannuttall/status/2119781300844556781)
- **Nov 15** — *How I'd grow Loops, the SaaS email platform, with SEO*, posted as a reply
  to the founders: "some SEO ideas that won't cost you 10k" — pitching against agency
  spend. https://seoskill.dev/blog/how-id-grow-loops
  [tweet](https://x.com/iannuttall/status/2121906589103690136)

### `seo lint` — AI-slop detection as a CLI subcommand (Nov 11)

Announced in progress as a reply to @AlexReibman: "Working on `seo lint` for this" with a
docs link and an in-action example.

- `seo lint` "find[s] the lines in a blog post, landing page, title or meta description
  that read as AI-written, with a fix for each" — i.e. AI-writing-pattern detection
  packaged as a lint step an agent can run before publishing.
  https://seoskill.dev/docs/lint
- Paired with a companion explainer, *What is AI slop? How to spot it and fix it* —
  "AI slop is AI-made content published without a careful read. The writing patterns that
  give it away, the research behind them, and a free check for your drafts."
  https://seoskill.dev/blog/ai-slop
- [tweet](https://x.com/iannuttall/status/2120449713426354623)

Worth flagging as a crossover: an SEO tool shipping an AI-text detector means the
agent-written-content and agent-audited-content loops are now closed inside one product —
the agent drafts, then lints its own output for AI tells before publishing. Same territory
as the "humanizer" style of post-processing writing, but here framed as a searchable,
fixable lint report rather than a rewrite.

### Google core update tracking (Nov 10)

"Google's core algorithm update is currently rolling out. If you want to track it and
compare before/after performance, you can do that with [seoskill.dev] to help recover your
site or double down on what's working." — the algorithm-update-date dataset is being sold
as the differentiator for the timing question ("did the update do this to me?").
[tweet](https://x.com/iannuttall/status/2120227530896732273)

### Monetization reconsideration (Nov 13)

Reply to @michael_chomsky: "[seoskill.dev] does this and I am considering just making it
free and finding another way to sustain it." Open question on record; if it happens, it
reinforces the pattern that these agent-native SEO tools monetize via the audience and
courses rather than the tool.
[tweet](https://x.com/iannuttall/status/2121160175759302767)

### Reverse-engineer competitor SEO/AEO tool (Nov 29 – Dec 1, 2026)

Nuttall shipped a new free/paid tool page, **reverse-engineer SEO**, and marketed it twice in
three days.

- **Dec 1** — *"Reverse engineer your competitors SEO/AEO playbook with @seoskilldev"* —
  priced explicitly against human/agency cost: *"$0.86 for a full SEO report (first one is
  free)"*, with three named outputs: *"See where AI Overviews & ChatGPT cite them (+ why)"*,
  *"3 plays to copy with a prompt for your agent"*, plus a worked example for the fitness app
  Hevy. [tweet](https://x.com/iannuttall/status/2127753600608923834) ·
  https://seoskill.dev/tools/reverse-engineer-seo
- **Nov 29** — a results thread for the same product, aggregating three case numbers:
  *"$0 → $800/mo on 3 new iOS apps · £2363 → £3799/mo improving affiliate sites · 514 → 4010
  daily impressions for a client"*, framed as *"I've been quietly launching + growing apps
  with autonomous agent SEO and learning how to improve [seoskill.dev] in the process."*
  [tweet](https://x.com/iannuttall/status/2126975491412279458) · https://seoskill.dev

Two things worth keeping. First, the **per-report price point** ($0.86, first free) is a
concrete datapoint on how agent-run SEO audits are being costed — commodity-priced per
artifact rather than per seat or per month. Second, the deliverable shape is now explicitly
**agent-consumable**: the report ends in *"3 plays to copy with a prompt for your agent"*,
i.e. one agent's audit output is the input prompt for another agent's execution. That closes
the loop the `seo lint` entry below describes — agent audits competitors, agent writes,
agent lints. Note the same self-reported-outcome pattern as the teardown series: these
revenue/impression figures are Nuttall's own claims, not independently verified.
Raw: [[raw/articles/seoskill.dev--reverse-engineer-seo-tool--c9d4a1e7]]

## X Activity Log (December 2026)

### SEO Skill × Amp guide — Spaces, role threads, scheduled orbs (Dec 31)

Published the official **SEO Skill guide for running SEO inside Amp (ampcode)** — the
concrete "how I do it" he'd been teasing: *"@tibjnt This is the gist of how I do it in
@AmpCode but I am working on proper content to show you exactly how to use it and learn SEO
intuition with it too"* [tweet](https://x.com/iannuttall/status/2138654554484805671) ·
https://seoskill.dev/guides/ampcode-seo ·
Raw: [[raw/articles/seoskill.dev--guides-ampcode-seo--a1b2c3d4]]

The guide is the clearest public articulation yet of his agent-ops architecture, and it maps
one-to-one onto the read/write-separation pattern already logged on this page (Shopify MCP
above, *Go Slower with AI Agents*):

- **One Space per site**, goal + repo bound to it; a **standing role thread per role**
  (Analyst / Marketer / Developer / Designer / Team-lead), each with a short handbook saying
  what it may change and when it must ask.
- **Schedules live on the role thread** ("set in plain words"); each scheduled run starts a
  *fresh* thread so "last week's context never crowds this week's job", calls `seo_next` to
  pick the due job, and **ships every change as a pull request from the orb's checkout**.
  Orbs run in Amp's cloud, so the human's machine isn't required.
- **Approval boundaries are explicit in the agent prompt**: a scheduled run *never* picks or
  changes the plan, buys a top-up, or adds a site to the weekly audit — it puts the question
  in its summary for the human. Reads (research, keyword/competitor/AI-answer) are free of a
  user key; the mutation path to Google (`seo_submit`) is metered at **$0.10/URL** and only
  fires after a shown quote + human yes. (Prices are author-reported.)
- **Event wake-ups, not just timers**: CI failures and PR review comments re-wake the owning
  thread; a plugin webhook can start a job from a form submit or deploy. Failure/feedback
  reports point first at a **read-only** thread that only reports.

Worth reading alongside [[entities/amp]] (Amp itself) — this is a third-party power user
using Amp's Space/orb/schedule primitives as the substrate for a scheduled, PR-gated agent
workflow, i.e. exactly the "agentic-ops" surface Amp is competing on.

### Simple Analytics AI-answer teardown — "how I'd grow it" (Dec 23)

Nuttall published a teardown-style growth plan for **Simple Analytics**, framed as a
competitor-vs-leader gap analysis on **AI answer engines rather than Google**:
*"ChatGPT mentions them on 8 of 30 analytics buying questions · Plausible is mentioned in 28
of the 30 · 0 links across 4 key buyer questions (tried 3x per AI search engine) · 97% less
Google traffic than Plausible."* [tweet](https://x.com/iannuttall/status/2135757933589790989)
· https://seoskill.dev/blog/how-id-grow-simple-analytics
Raw: [[raw/articles/seoskill.dev--how-i-d-grow-simple-analytics-with-seo--cf61b05d]]

The interesting shift is the **unit of measurement**. He is no longer counting rankings but
**mention rates per buying question across AI search engines**, sampled repeatedly (3× per
engine), and treating "0 links across 4 key buyer questions" as the actionable defect. This
is the clearest instance yet of the AEO side of SEO Skill: the diagnosis is not "you rank
badly" but **"the model does not cite you at all"**, which is a citation/grounding problem,
not a positioning problem. The Plausible-vs-Simple-Analytics 28/30 vs 8/30 split is
self-collected by Nuttall (competitor's own consultant) — directionally useful, not
independently verified.

### SEO Skill Shopify integration — MCP + Search Console (Dec 23)

Added to SEO Skill as part of a Shopify/ecommerce improvement batch:
*"If you're doing SEO/AEO on Shopify let me know what else would be useful"*
[tweet](https://x.com/iannuttall/status/2135786338783727885) ·
https://seoskill.dev/integrations/shopify
Raw: [[raw/articles/seoskill.dev--shopify-mcp-for-seo-with-search-console-data--3c9f4ec3]]

Architecturally notable because it **splits diagnosis from mutation across two connectors**:
SEO Skill's MCP finds the fixes using Search Console data, then the changes are applied
through **Shopify's own connector or CLI**, with each change shown to the user first. That is
a deliberate read/write separation — the agent never owns the store-mutating path — and it is
the pattern to watch for other commerce/CMS targets. Consistent with
[[concepts/model-context-protocol-mcp]] as a product surface and with his
*"Go Slower with AI Agents"* principle above.

### inference.sh referral (Dec 23)

Minor but a signal about where agent infrastructure is heading: in a reply about
**inference.sh** he notes *"most customers on https://inference.sh are agents"*
([tweet](https://x.com/iannuttall/status/2135663338227118129), tagging @okaris).
*"Most of the traffic is agents"* is now a claim being made about model-serving platforms,
not only about SEO traffic — worth tracking as an **agent-as-primary-customer** metric across
infra vendors. Raw: [[raw/articles/inference.sh--run-any-ai-model-with-one-api--f9f03095]]

### Keep iOS app launch (Nov 9, 2026)
After ~2 months in App Store review, **Keep** ([keep.md](https://keep.md)) shipped an iOS
app — his Markdown capture layer for later agent use (SEO/AEO/ASO tips, design
inspiration, competitor research, product ideas, viral tweets). Full page:
[[entities/keep]]. [tweet](https://x.com/iannuttall/status/2119721859302535604)

## Key Projects

### Claude-Agents (2,041+ GitHub stars)
Custom subagents for Claude Code including code-refactorer, content-writer, frontend-designer, prd-writer, project-task-planner, security-auditor, and vibe-coding-coach. Designed to be installed globally or per-project.

### Claude-Sessions (1,178+ GitHub stars)
Custom slash commands for Claude Code that provide comprehensive development session tracking and documentation. Solves the context degradation problem in long AI coding sessions.

### MCP-Boilerplate (1,016+ GitHub stars)
A remote Cloudflare MCP server boilerplate with user authentication and Stripe integration for paid tools. Designed to lower the barrier for indie developers building monetizable MCP servers.

### Ralph (851+ GitHub stars)
A minimal, file-based agent loop for autonomous coding. Demonstrates Nuttall's philosophy of using the filesystem as persistent state for AI agents.

### Playbooks.com
A curated directory of agent skills and MCP servers. Free to browse, no account required. Supports Claude Code, Cursor, Cline, Windsurf, and other AI coding tools.

### Typemat
A free programmatic SEO tool acquired by Nuttall in January 2024. Generates optimized pages from Google Sheets data, exportable to WordPress, Wix, or Squarespace.

### Practical Programmatic
Nuttall's content platform and course business teaching programmatic SEO strategies. Drives over 1M monthly pageviews using the techniques described.

### SEO Skill (2026)
Open-source SEO tool for "agent-native teams" ([seoskill.dev](https://seoskill.dev), [github.com/iannuttall/seo](https://github.com/iannuttall/seo)). Ships as a free hosted MCP server plus an open-source CLI (`npm i -g seo && seo start`), working with Claude Code, Codex, or any MCP client. Connects agents to real Search Console, Google Analytics, and Bing data, Google algorithm-update dates, and a site crawl, so an agent's answers about traffic come from your own numbers. See [[entities/seo-skill]].

## Related Concepts

- [[concepts/programmatic-seo]] — Nuttall's core business methodology
- [[concepts/model-context-protocol-mcp]] — Model Context Protocol servers as a new product category
- [[entities/claude-code]] — His primary AI coding tool
- [[concepts/harness-engineering/system-architecture/agent-skills]] — Playbooks.com is a skill directory for AI agents
- [[entities/randy-olson]] — Shared focus on agent-skills, MCP ecosystems, and AI agent evaluation
## Sources

- Personal website: https://ian.is
- GitHub: https://github.com/iannuttall
- Twitter/X: @iannuttall
- Practical Programmatic blog: https://practicalprogrammatic.com
- Playbooks.com: https://playbooks.com
- Indie Hackers: https://www.indiehackers.com/iannuttall
- Thread Reader compilation: https://threadreaderapp.com/user/iannuttall
- 10xDevelopers.dev: https://10xdevelopers.dev/reference/claude-code-tips
- Tiny Startups: https://www.tinystartups.com/founders/ian-nuttall
