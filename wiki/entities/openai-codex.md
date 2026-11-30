---
title: OpenAI Codex
type: entity
created: 2026-05-12
updated: 2026-11-10
tags:
  - product
  - coding-agent
  - openai
  - coding-agents
  - harness-engineering
  - ai-agents
  - data-science
  - bizops
  - human-in-the-loop
  - workflow
  - voice-ai
  - multi-agent
aliases:
  - Codex CLI
  - codex-cli
  - GPT-5.3 Codex
  - gpt-5.3-codex
  - Codex for Work
sources:
  - raw/articles/2026-01-14_openai-codex-prompting-guide.md
  - raw/articles/openai.com--academy-codex-for-work-how-data-science-teams-use-codex--afc8cde3.md
  - raw/articles/2026-05-20_jxnlco_getting-the-most-out-of-codex.md
  - raw/articles/lennysnewsletter.com--2026-nov-9-how-i-ai-how-this-founder-built-a--f51c108a.md
  - https://github.com/openai/codex
  - https://www.businesstoday.in/technology/story/openai-codex-celebrates-3-million-weekly-users-ceo-sam-altman-resets-usage-limits-524717-2026-04-08
  - https://www.wsj.com/cio-journal/openai-is-working-with-consultants-to-sell-codex-f355b1b9
  - raw/newsletters/2026-05-23-ainews-all-model-labs-are-now-agent-labs.md
  - raw/articles/2026-05-26_every_codex-knowledge-work.md
  - raw/articles/2026-06-02_zswang24-codex-data-science-plugin.md
  - raw/articles/2026-06-02_openai-codex-every-role-tool-workflow.md
  - raw/newsletters/2026-06-04-build-tools-to-build-more.md
  - raw/newsletters/2026-06-21-spacex-s-cursor-call-openai-s-codex-clone-and-midjourney-s-medical-moonshot.md
  - raw/articles/2026-06-23_gengdaj-codex-production-agent-workflow.md
  - raw/articles/2026-06-25_openai-agents-transforming-work.md
  - raw/papers/2026-06-25_openai-shift-to-agentic-ai.md
  - raw/articles/2026-07-11_theo_gpt-5-6-sol-without-hitting-limits.md
  - raw/newsletters/2026-07-14-ainews-codex-usage-up-10x-in-6-months-to-7m-users-1m-in-the-past-day-did-codex-o.md
  - raw/articles/simonwillison.net--2026-jul-16-bad-codex-bug--2d7cb47a.md
  - raw/articles/2026-07-24_pvncher_practical-multi-agent-orchestration-in-codex.md
  - raw/newsletters/2026-07-28-codex-from-0-to-10m-users-building-chatgpt-work-akshay-nathan-openai.md
  - raw/newsletters/2026-08-03-how-i-ai-chatgpt-codex-voice-browser-sites-an-expert-s-ai-workflow-nick-baumann-.md
---

# OpenAI Codex

OpenAI's AI coding agent. Available as a fully open-source CLI-based agent ([GitHub](https://github.com/openai/codex)), with custom integration possible via API. Model: `gpt-5.3-codex`.

Autonomously handles code generation, editing, codebase exploration, testing, and deployment. Compaction (conversation compression) enables hours of autonomous execution.

## Basic Information

| Item | Details |
|------|---------|
| Developer | OpenAI |
| Model | gpt-5.3-codex |
| Distribution | CLI (OSS) + SDK + API |
| Features | Autonomous execution, compaction, Windows/PowerShell support |
| Reasoning effort | medium (recommended) / high / xhigh |

## Key Features

- **Long-duration autonomous execution**: Hours of autonomous task execution. High/xhigh reasoning effort handles hardest tasks.
- **First-class compaction**: Compresses conversation history to circumvent context limits. No need to restart chat even in long sessions.
- **Windows/PowerShell support**: Significantly improved operation in PowerShell environments.
- **Speed and token efficiency**: Reduced thinking tokens, with medium reasoning effort achieving an optimal balance for interactive coding.

## Architecture Features

- **apply_patch tool**: Fuzzy match-based file editing. Uses surrounding context for matching rather than strict string replacement.
- **Background terminal execution**: Runs long builds/tests in background and notifies on completion.
- **Parallel tool execution**: Independent tool calls run in parallel.

## Codex as a Knowledge Work Platform (May 2026)

> *Source: [[raw/articles/2026-05-26_every_codex-knowledge-work.md|Codex for Knowledge Work]] — Katie Parrott, Every (May 26, 2026)*

While Codex originated as a coding agent, Every's guide positions it as a **general-purpose knowledge work platform** — a workspace for you and your AI agents that handles email, Slack, Google Drive, Notion, PostHog, and beyond.

### The Knowledge Work Vision

> "Picture a Monday morning: A request for a launch plan lands in your inbox. You forward it to Codex, which has its own email account, and close your laptop while Codex runs tasks in the cloud... By the time you reach your desk, a draft is waiting for review."

Codex becomes an autonomous executive assistant: reading Slack threads, pulling customer notes from Google Drive, checking analytics in PostHog, and drafting plans in Notion — requiring only occasional human approval via a thumbs-up on mobile.

### Delegate vs. Collaborate: The Meta-Skill

The Every guide frames Codex usage around two fundamental modes:

| Mode | When to Use | How It Works |
|------|-------------|--------------|
| **Delegate** | Predictable, repeatable, low-risk tasks with clear instructions | Agent runs autonomously and brings back finished work for review |
| **Collaborate** | Judgment-heavy, exploratory, or iterative work | You work alongside the model toward your vision, steering as it goes |

> "Expert Codex users know how to direct AI's capability without losing their personal judgment. They *ride* the models rather than being overwhelmed by them."

**Choosing between the two modes is described as the meta-skill of modern knowledge work.** This mirrors the broader [[concepts/harness-engineering/agentic-loop|agentic autonomy spectrum]] — the tradeoff between full automation and human-in-the-loop collaboration.

### Goals vs. Skills

The Every article provides a crisp distinction that complements [[concepts/codex/codex-goal|Codex /goal]]:

| Concept | Definition | Scope |
|---------|-----------|-------|
| **Goal** (`/goal`) | A persistent objective that shapes an entire session | One stretch of work; ends when the objective is met |
| **Skill** | A reusable set of packaged instructions (sometimes with scripts) | Recurring task type; teaches Codex how to handle a workflow |

**Heuristic for when to use `/goal`:** "If you'd type the same sentence into three prompts in a row — 'cite every factual claim, match the house style, never send without my review' — make it a goal instead."

### Five Levels of Codex Use (Structure)

The full guide (behind Every paywall) outlines five progressive levels:
1. One-off knowledge work
2. Repeatable task automation
3. Persistent workflows and goals
4. Compounding a personal system
5. Team-wide agent orchestration

Plus 13 workflow templates (inbox zero, research brief, GTM plan, KPI report, etc.) and a seven-day power-user onboarding plan.

## Codex for Work — Team Use Cases (May 2026)

In May 2026, OpenAI published "Codex for Work" documentation covering team-specific use cases. A guide applying Codex to workflows for data science, business operations, and sales teams — not just engineers.

### For Data Science Teams

Data science artifacts are not "queries" but **artifacts that someone can read, verify, and act on**. Codex generates **reviewable first drafts** from dashboards, metric definitions, exports, experiment logs, and business context.

| Use Case | Input | Output |
|----------|-------|--------|
| **KPI root cause analysis** | Metric definitions, dashboards, segment data, business context | Root cause analysis brief (separating confirmed factors from hypotheses), charts, recommended actions |
| **Business impact report** | Experiment plan, success metrics, cohort data, customer signals | Lift analysis, guardrail checks, report with scale/change/discontinue decisions |
| **Analysis request agent** | Vague stakeholder requests, available data | Scoped analysis plan, initial analysis, stakeholder-facing answers |
| **Executive KPI memo** | Latest KPIs, past reviews, owner notes, planning context | Memo with key changes, anomalies, risks, and owner follow-ups |
| **Dashboard building and monitoring** | Workflows, strategies, metrics, source data | Dashboard specification or initial plan |

**Workflow pattern**: Codex generates first draft → Human verifies, stress-tests caveats, refines recommendations. Codex **clearly separates confirmed facts from hypotheses**, and explicitly flags data quality issues and assumptions.

**Supported plugins**: Google Drive, Spreadsheets, Slack, Gmail, Documents, Presentations

### Data Science Plugin Launch (June 2026)

On June 2, 2026, OpenAI officially launched **six new role-specific plugins for Codex**, announced via [@OpenAI](https://x.com/OpenAI/status/2061887715520721151) and amplified by [[entities/zhanshi-wang]] (OpenAI researcher). Each plugin bundles relevant apps, skills, instructions, and workflows. Together: **62 popular apps and 110 skills**.

#### The Six Plugins

| Plugin | Target Role | Key Capabilities | Integrations |
|--------|-------------|-------------------|--------------|
| **Data Analytics** | Analysts, business teams | Explore data, explain metric changes, create reports/dashboards | Snowflake, Databricks Genie, Hex, Tableau |
| **Creative Production** | Marketing, creative teams | Campaign boards, display ad variations, product lifestyle shots | — |
| **Product Design** | Design teams | Wireframes → interactive mockups, calculators, estimators | — |
| **Sales** | Sales teams | Account research, meeting prep, outreach drafts, CRM management | — |
| **Public Equity** | Investors | Peer comparison, earnings analysis, investment theses | Filings, models, research |
| **Investment Banking** | Bankers | Pitch materials, comps analysis, diligence → recommendations | — |

**Source**: [role-based-plugins](https://github.com/openai/role-based-plugins) — open-source repo for all plugins.

**Coming soon**: Corporate Finance, Private Equity Investing, Marketing Strategy, Strategy Consulting, Legal. Open ecosystem goal: partners create and deploy their own plugins in Codex and ChatGPT.

**Data Analytics plugin user feedback** (via [[entities/zhanshi-wang]]):
- 100% of users said it speeds up the path from raw data to insight
- 100% said it helps them take on more work than they otherwise could
- Described as a **"force multiplier"** — accelerating 0→80% progress, enabling parallel multi-project work, improving final output quality

#### Sites (Preview)

A new canvas type for Codex — interactive, hosted websites and apps shared via URL within workspaces. Codex can create dashboards, planners, review workspaces, project boards, galleries, and lightweight tools. Rolling out in preview for Business and Enterprise.

**Early partners**: Vercel, Wix, Base44, Replit, Lovable, Figma, Webflow, Emergent.

#### Annotations

Point-to-refine interaction model extended from code to documents, spreadsheets, slides, and sites. Select a specific part (chart, claim, UI element) and describe the change — Codex focuses the update on that part only.

**Significance**: This is Codex's most comprehensive platform expansion — moving from coding agent to **general-purpose knowledge work platform** with domain-specific plugins. Aligns with [[concepts/codex/codex-superapp]] trajectory and [[concepts/model-labs-to-agent-labs]] thesis.

### For Business Operations Teams

Automate operational workflows including report generation, data reconciliation, meeting preparation, and process documentation.

### For Sales Teams

Account research, proposal creation, CRM data analysis, competitive intelligence briefings.

### Codex Thursday No. 6 — Appshots, /goal improvements, annotation mode (May 2026)

OpenAI's sixth weekly Codex Thursday release introduced:

| Feature | Description |
|---------|-------------|
| **Appshots** | Interactive app previews within Codex — see rendered UI without leaving the CLI |
| **/goal improvements** | Better specification understanding for complex multi-step goals |
| **Remote computer use** | Codex can control remote computers (including while locked/away) |
| **Annotation mode** | Markup on rendered output — draw on web pages, highlight UI elements, annotate screenshots |
| **Plugin sharing** | Share custom plugins with team members |
| **Analytics dashboard** | Usage monitoring, task completion tracking, bottleneck identification |

**User reports**: Practitioners report abandoning traditional IDEs entirely for Codex, with the annotation mode and Appshots filling the last gaps that required visual verification in a browser.

**Context**: Thursday No.6 continues the rapid weekly cadence that demonstrates OpenAI's commitment to agent platform iteration — consistent with the [[concepts/model-labs-to-agent-labs]] thesis.

**See also**: [[concepts/model-labs-to-agent-labs]] — Model Labs to Agent Labs industry thesis.

## Codex App: Human-in-the-Loop Capabilities (May 2026)

Based on Jason Liu's ([@jxnlco](https://x.com/jxnlco), Codex team DX engineer) comprehensive guide — the app capabilities supporting Codex's evolution from a coding agent to a **"general-purpose computer work system."**

### Control Model

| Feature | Description | Use Case |
|---------|-------------|----------|
| **Steering** | Interrupt a running task and give correction instructions before the current step completes | "Make this element smaller," "This copy is wrong" |
| **Queuing** | Add the next task without interrupting the current one | "When done, send the preview link to the reviewer on Slack" |
| **Voice input** | Input rough thoughts or meeting notes directly, before refinement | "I think someone mentioned Ben on Slack. Forgot the details. Look it up." |

Steering changes the "now," Queuing changes the "next." Both keep the user close to the work as it unfolds.

### Reach Layer (Tool Hierarchy)

```
$browser (side-panel browser: verification, annotation)
  ↓
@chrome (workflows requiring signed-in Chrome state)
  ↓
@computer (work accessible only via desktop GUI)
```

- **$browser**: Web surface review and annotation in side panel
- **@chrome**: Workflows dependent on user's Chrome context
- **@computer**: Operations only possible via desktop GUI
- **MCP servers + connectors**: Slack, Gmail, Calendar — tasks appear as messages or inbox items before becoming code
- **Skills**: Save proven workflows as reusable packages

### Long-Running Execution and Autonomy

| Feature | Description |
|---------|-------------|
| **Durable threads** | Persistent threads maintaining context across sessions. Instant jump to pinned threads via Command-1~9. For steady workflows: Chief of Staff, release, document review |
| **Thread automations** | Heartbeat-style periodic wake-ups returning to the same thread on schedule. Check Slack/Gmail for unreplied messages every 30 min → prioritize → draft (without sending) |
| **Goals** | Long-term tasks with verifiable finish lines. Use test suites, benchmarks, and E2E workflows as verifiers. "Ambition is important, but without verification it's just wishful thinking" |

### Side Panel (Artifact Review)

Keeps artifacts next to the conversation. Review not just code but decks, PDFs, browser pages, and tables in-place. Particularly effective for these four roles:

1. **Artifact inspection** — Markdown, spreadsheets, documents, slides in-place
2. **Annotation of changes** — Direct markup on areas needing changes
3. **Web surface operation** — Codex inspects, controls, and annotates rendered pages
4. **Change review** — Refine artifacts without context switching

Most effective surfaces: `index.html` (lightweight static artifacts), Storybook (UI review), Remotion Studio (programmatic animation), browser-based slide decks, data analysis apps.

### Shared Memory

Long-lived threads become even more useful by sharing memory across conversations. Jason Liu's recommended durability patterns:

- **Obsidian vault**: Plain-file-based persistent context. Structure: `TODO.md`, `people/`, `projects/`, `agent/`, `notes/`
- **AGENTS.md**: Top-level definition of what, when, and how Codex should save
- **Codex Memories** (Settings > Personalization > Memories): Local recall layer for preferences, steady workflows, known pitfalls
- **Chronicle**: Codex builds memory from recent screen context

> "Important context should not exist only inside conversation transcripts. Write it down somewhere the next thread can pick it up."

### Mobile (Work from Anywhere)

The Codex mobile app allows continuing tasks started on Mac from a smartphone while away. The local environment (files, permissions, setup) remains on the Mac — the user approves next steps and redirects on the go.

### Codex Mobile (May 2026)

Codex expanded to the **ChatGPT mobile app** in preview:

| Feature | Detail |
|---------|--------|
| **Platform** | ChatGPT mobile app (iOS/Android) |
| **Functionality** | Start, steer, and review Codex tasks from phone |
| **Status** | Preview |
| **Significance** | Expands Codex beyond desktop to mobile form factor for task management on the go |

**Use case**: Start a complex coding task on desktop, then monitor progress, approve steps, or redirect the agent from your phone while commuting. The local environment (files, permissions, setup) remains on the desktop — the mobile app provides remote control and oversight.

Source: Jason Liu X article (May 2026), Aakash's Clicky newsletter

## Codex Record & Replay (June 2026)

OpenAI added Record & Replay to Codex, a macOS feature that watches you complete a task once and turns that demonstration into a reusable skill.

| Feature | Detail |
|---------|--------|
| **How it works** | Enables Computer Use on your Mac, performs a task once while Codex records the demonstration |
| **Output** | Editable skill definition: when to use it, what inputs it needs, steps to follow, how to verify the result |
| **Editing** | The drafted skill is readable and editable before deployment |
| **Use cases** | Stable, repetitive jobs like filing expenses, pulling weekly reports, data entry workflows |

**Integration with ChatGPT**: The same release rebuilt ChatGPT's scheduled tasks with a dedicated page for recurring and monitoring jobs. Monitoring tasks watch the web or connected apps and notify you only when something changes — enabling a 'set and forget' pattern for AI-powered oversight.

**Significance**: Record & Replay bridges the gap between 'fun toy' agentic computer use and production-ready workflow automation. By creating editable, reusable skills from demonstrations, it transforms agentic AI from an experimental tool into a deployable process.

**Related**: [[concepts/codex/codex-skill]] — Codex Skills system, [[concepts/agentic-engineering/agentic-engineering]] — Developer workflow patterns

## Agent Development Methodology — Production Agent Workflow (June 2026)

> *Source: [[raw/articles/2026-06-23_gengdaj-codex-production-agent-workflow.md|@gengdaJ (Yichen) — June 23, 2026 Note Tweet]]*

Chinese AI entrepreneur Yichen ([@gengdaJ](https://x.com/gengdaJ), 34K followers) documented a structured methodology for taking an Agent from concept to production deployment using Codex. After building multiple AI products with Codex and Claude Code, he formalized a repeatable development cycle while building "Shu Jing" (Book Mirror) Agent:

### The Five-Phase Development Cycle

1. **Product Alignment (Q&A → PRD)**: Use conversational Q&A with Codex to align on product vision, then generate a Product Requirements Document
2. **Decomposition (PRD → Plan.md)**: Break the PRD into multiple focused `Plan.md` files — each representing a development increment
3. **Goal Authoring (Skill-based /goal prompts)**: Use open-source Skills (referencing Qiaomu's open-source Skill library) to craft `/goal` prompts that encode clear completion criteria
4. **Target Mode Execution**: Set Codex to "goal" mode, send the prompts, and let the agent autonomously execute
5. **Consolidation & Iteration**: After completing one development round, merge all `Plan.md` files into a single `consolidation.md` to capture the current state, then repeat the cycle for the next round

### Deployment with Tencent EdgeOne Makers

For production deployment, he chose **Tencent Cloud EdgeOne Makers** — an edge Web + AI Agent hosting platform — for three reasons:

- **Built-in Agent infrastructure templates**: Memory systems, sandbox tools, call chain tracing (observability), and model gateway are all available out-of-the-box. Code can be adapted with minor Codex edits for rapid deployment
- **Unified frontend + backend architecture**: Traditional split frontend/backend causes CORS issues; EdgeOne unifies the project, simplifying account management, deployment, monitoring, and domain management
- **Framework/language/model agnostic**: Supports Claude, OpenAI, LangGraph, CrewAI frameworks; no proprietary SDK lock-in; allows JS or Python; provides a unified AI Gateway while supporting third-party APIs

**Key insight**: The methodology emphasizes **iterative consolidation** — each cycle produces a `consolidation.md` that serves as both documentation and context for the next development round. This creates a self-documenting, progressively richer knowledge base that future Codex sessions can reference.

## Prompt Design Characteristics

See [[concepts/codex/codex-prompting]]. Key characteristics:

- **No explicit plan output**: The model plans internally; writing plans out causes early stopping
- **No-confirmation autonomy**: Does not wait for user confirmation unless unable to resolve an error
- **Concise communication**: Removes preamble and status updates, prioritizes action
- **Metaprompting**: Have the model analyze past conversations and generate system prompt improvements

## GPT-5.6-Sol Operational Guidance (July 2026)

> *Source: [[raw/articles/2026-07-11_theo_gpt-5-6-sol-without-hitting-limits.md|Theo Browne — "gpt-5.6-sol without hitting limits"]] (July 11, 2026)*

Theo Browne ([@theo](https://x.com/theo), creator of create-t3-app), after burning $200K+ of tokens on GPT-5.6-Sol, published operational guidance for maximizing the $200 Codex Pro subscription:

### Reasoning Level Selection

| Level | Recommendation | Notes |
|-------|---------------|-------|
| **medium** | Default | Good balance for most tasks |
| **high** | Recommended for $200 tier | Handles subagents reasonably well |
| **xhigh** | Rarely needed | Very capable but not necessary even for multi-subagent orchestration |
| **Ultra** | ⚠️ Avoid | Not a reasoning level — positioned incorrectly in UI. Bugs in Codex harness cause excessive subagent spawning at max reasoning. Causing confusion similar to Claude Code's "Ultracode" |

### Fast Mode Warning

Fast mode uses a **2.5x credit multiplier**. With GPT-5.6's dramatically extended autonomous runs (compared to GPT-5.5), a single message can consume 15% of a 5-hour window without fast mode — or **40% with fast mode**. Recommendation: avoid fast mode until Codex team resolves usage predictability.

### Subagent Management

GPT-5.6-Sol's strongest unlock, but with significant footguns:

- **Always spawns subagents with same model and reasoning level as parent** — the core driver of Ultra's brokenness
- **Mitigations:**
  1. Lower reasoning level (High handles subagents reasonably; Low/Medium work well)
  2. Set global AGENTS.md directive: "only spawn subagents when I ask you to"
  3. Advanced: enable `hide_spawn_agent_metadata = false` flag in Codex config for multi-tier subagent visibility
- **Orchestrator pattern**: Use Fable agent (another $200 subscription) to drive Codex subagents — Fable with lower reasoning + skills for Codex subagent spawning is highly effective

### Model Selection

| Model | Recommendation | Use Case |
|-------|---------------|----------|
| **GPT-5.6-Sol** | Primary ($200 tier: high; lower tier: low) | Vast majority of work |
| **Terra** | Occasional only | Quick review, feedback; medium reasoning for maximizing usage |
| **Luna** | Not meant for direct selection | Code tool; best spun up as subagent by Sol |

### Prompt Engineering: Clear Stop Points

GPT-5.6 runs much longer than GPT-5.5 — it benefits from explicit stop boundaries:

```
"I want you to build this new feature. Start by writing a plan. When you've finished the plan, stop and ask for feedback before proceeding"

"The plan looks great! Let's build it out. Use computer use to test your implementation. Keep going until the code works and you're happy with the implementation. Put up a PR, babysit it for the first set of review comments, and address them. Stop after the first set of review comments, I'll handle it from there."
```

### Recommended Tools for Usage Monitoring

- Official Codex usage dashboards
- `ccusage` — community CLI tool
- `codexbar` — macOS menu bar utility

### Experimentation Philosophy

"Spend more time in the `~/.codex` and `~/.claude` directories. Make changes that feel stupid. Experiment. You'll be amazed what can happen."

## Codex Multi-Agent V2 — Practical Orchestration (July 2026)

> *Source: [[raw/articles/2026-07-24_pvncher_practical-multi-agent-orchestration-in-codex.md|Eric Provencher — "Practical multi-agent orchestration in Codex"]]*

Eric Provencher ([@pvncher](https://x.com/pvncher), Codex DX @ OpenAI) published the official guide for Codex's **Multi-Agent V2 tools** — giving GPT-5.6 Sol and Terra a structured way to delegate tasks, share updates, and coordinate through complex workflows.

### Role-Based Reasoning Effort Model

The simplest orchestration pattern keeps one model family and adjusts reasoning effort to define roles:

| Role | Model | Reasoning | Responsibility |
|------|-------|-----------|----------------|
| **Scout** | GPT-5.6 Sol Light | low | Read-only investigation: locate files, trace code paths, find tests |
| **Worker** | GPT-5.6 Sol Medium | medium | Scoped implementation, checks, supporting work |
| **Smart Worker** | GPT-5.6 Sol High | high | Difficult implementation, ambiguity resolution, coordination |
| **Coordinator** | GPT-5.6 Sol (varies) | varies | Primary delegator — assigns work, avoids duplication, tracks agents |

### Coordination Mechanics

- **Direct agent messaging**: Agents can message one another through a common messaging system with separate inboxes. Scouts can pass findings to workers without waiting for the coordinator.
- **Configurable concurrency**: Defaults to 4 agents per thread (including coordinator). A smart worker might coordinate a scout + worker, or the coordinator sends 3 scouts in parallel.
- **Context inheritance** (`fork_turns`):
  - `"none"` — fresh context, focused assignment (recommended for leaf agents)
  - Inherited — agents see parent context + orchestration instructions
  - Leaf boundary: *"Complete this assignment directly. Do not spawn other agents."*
  - Fresh-context agents don't inherit tool/safety boundaries — include restrictions in assignments directly.

### Skill-Based Orchestration Pattern

Recommended standing instructions for coordinator skills:

> Stay available to the user while delegating substantive work. Send focused, read-only scouts out in parallel with `reasoning_effort: "low"` and `fork_turns: "none"`. Use `reasoning_effort: "medium"` for routine implementation and `reasoning_effort: "high"` for harder problems. Give each agent clear ownership, avoid overlapping assignments, and tell leaf workers not to delegate. Bring the results together and keep approvals with the user.

**Key insight**: This formalizes a pattern that advanced users ([[entities/theo-browne]], [[entities/hermes-agent]]) had been discovering empirically — role-based reasoning effort as the primary coordination mechanism, with skills encoding the orchestration strategy. Aligns with the [[concepts/harness-engineering/agent-harness|agent harness]] concept of tuning delegation through configuration knobs.

**Related**: [[concepts/subagent-patterns]] — Subagent delegation patterns, [[concepts/codex/codex-goal]] — Goal-driven execution

## Growth Metrics

| Date | WAU | Source |
|------|-----|--------|
| Mid-March 2026 | 2M | Thibault Sottiaux (Codex lead) |
| April 8, 2026 | **3M** | Announced by Sam Altman. Codex lead Thibault Sottiaux confirmed "from 2M less than a month ago" |
| April 22, 2026 | **4M** | WSJ reporting. +1M in 2 weeks |
| July 13, 2026 | **7M (WAU)** | Thibault Sottiaux (Codex lead). +1M in the previous ~24 hours from 6M on July 12 |
| July 21, 2026 | **10M (MAU)** | Thibault Sottiaux (Codex lead). ChatGPT Work + Codex combined reached 10M users less than two weeks after July 9 launch. Codex MAU up >10x from January 2026 |

On April 8, 2026, Sam Altman announced Codex surpassed 3M weekly active users and reset usage limits. He stated plans to repeat resets at each 1M increment until reaching 10M users. Codex lead Thibault Sottiaux confirmed the rapid growth was "from 2M less than a month ago."

Post-GPT-5.5 launch (April 2026), Codex's momentum accelerated. On April 22, WSJ reported 4M WAU — a net gain of 1M in 2 weeks. OpenAI partnered with Accenture, Capgemini, and PwC to formalize enterprise Codex sales.

Sources: [Business Today — Codex 3M WAU](https://www.businesstoday.in/technology/story/openai-codex-celebrates-3-million-weekly-users-ceo-sam-altman-resets-usage-limits-524717-2026-04-08), [WSJ — OpenAI Working With Consultants to Sell Codex](https://www.wsj.com/cio-journal/openai-is-working-with-consultants-to-sell-codex-f355b1b9), [Gradually AI — Codex Statistics 2026](https://www.gradually.ai/en/codex-statistics/)

On July 13, 2026, Codex lead Thibault Sottiaux announced Codex had surpassed 7M weekly active users — a 10x increase from 550K-700K in January 2026. The user base grew by approximately 1M users in the 24 hours between July 12 (6M) and July 13 (7M). This compares to Claude Code's ~2M users at $2.5B ARR as of February 2026.

On July 21, 2026, Thibault Sottiaux confirmed that Codex and ChatGPT Work had reached **10M monthly active users combined** — less than two weeks after the July 9, 2026 launch of ChatGPT Work with Codex integration. Codex MAU had grown more than 10x since January 2026. Sottiaux noted: *"New day, new usage reset for paid users of Codex and ChatGPT Work"* — highlighting the sustained demand pressure. Knowledge workers accounted for roughly **20% of Codex's user base** and were growing more than **3x as quickly as developers**, signaling a major expansion beyond the original developer audience.

Sources: [AINews — Codex 7M Users](https://open.substack.com/pub/swyx/p/ainews-codex-usage-up-10x-in-6-months)

## Competitive Comparison

| Item | Codex | [[entities/claude-code]] | [[entities/cursor-ai]] |
|------|-------|--------------------------|---------------------|
| Model | gpt-5.3-codex | Opus 4.7 / Sonnet 4.6 | Multi-model |
| OSS | ✅ Fully OSS | ❌ Proprietary | ❌ |
| Autonomy | High (hours) | High (Auto Mode) | Medium |
| Compaction | ✅ First-class | — | — |
| Record & Replay | ✅ macOS demonstration → skill | — | — |

### Cost-per-Task Competition (July 2026)

The coding agent competitive landscape shifted from token pricing to cost-per-task metrics. The skirano coding-agent index explorer emerged for cross-agent cost comparison. Notable developments:

- Terra Max matches or exceeds Fable 5 Max in score at significantly lower cost
- Devin Fusion adopted Fable 5, achieving lower cost-per-task than Opus 4.8 through improvements in delegation and judgment
- Arena ranked GPT-5.6 Sol #2 on agent leaderboard (7.8K real-world sessions)
- Grok-4.5 jumped to #13
- Artificial Analysis highlighted cost-per-task as the key emerging metric

## ChatGPT Work Integration (July 2026)

> *Source: [[raw/newsletters/2026-07-28-codex-from-0-to-10m-users-building-chatgpt-work-akshay-nathan-openai.md|AINews / Latent Space — July 28, 2026]]*

On July 9, 2026, OpenAI launched **ChatGPT Work** — a new product tier that shares the **same underlying agent harness** as Codex. Rather than building separate products with distinct architectures, OpenAI merged the agent experiences, enabling features to flow between ChatGPT Work and Codex seamlessly.

### Shared Agent Harness Architecture

The key architectural decision: Codex and ChatGPT Work are powered by a **shared agent harness** — the same runtime, the same agent loop, the same underlying capabilities. This means:

- Features developed for ChatGPT Work (persistent computers, Sites, artifacts) are immediately available in Codex, and vice versa
- Plugin ecosystems converge — the same plugins power both products
- Skills, sub-agents, and memory systems are shared across the two surfaces
- OpenAI can invest in one agent engine instead of maintaining parallel stacks

### Knowledge Worker Adoption Surge

Knowledge workers now account for roughly **20% of Codex's user base** and are growing more than **3x as quickly as developers**. This represents a fundamental expansion of Codex's addressable market:

> *"Codex was always meant for developers. But knowledge workers adopted it faster than we expected — they're using it for research, writing, analysis, project management — things we never explicitly designed for."*

The growth rate among knowledge workers (3x that of developers) suggests that the **general-purpose knowledge work platform** vision articulated in [[raw/articles/2026-05-26_every_codex-knowledge-work.md|Every's Codex guide]] is materializing faster than anticipated.

### Why OpenAI Merged Agent Experiences

Rather than maintaining separate product lines for "coding agents" and "work agents," OpenAI chose to unify:

1. **Feature velocity**: A single agent harness means one team builds features once that benefit both products
2. **Ecosystem effects**: Plugins, skills, and memory created for one surface strengthen the other
3. **User continuity**: Developers who use Codex can transition to ChatGPT Work (and back) without learning a new system
4. **Shared infrastructure**: Persistent computers, artifacts, Sites, sub-agents, and memory systems serve both audiences

### Shared Features

The unified architecture provides these capabilities to both Codex and ChatGPT Work:

| Feature | Description |
|---------|-------------|
| **Persistent computers** | Long-running cloud environments that maintain state across sessions |
| **Artifacts** | Interactive documents, dashboards, and apps rendered inline |
| **Sites** | Hosted websites and apps shared via URL within workspaces |
| **Plugins** | Role-specific tool bundles (Data Analytics, Sales, Creative Production, etc.) |
| **Sub-agents** | Delegated child agents with configurable reasoning effort |
| **Memory** | Cross-session context persistence (Codex Memories, chronicle) |

**Related**: [[concepts/harness-engineering/agent-harness]] — Agent harness design, [[concepts/codex/codex-superapp]] — Codex superapp trajectory

## ChatGPT Work Architecture (Aug 2026)

> *Source: [[raw/newsletters/2026-08-04-unpacking-chatgpt-work-the-agent-for-a-billion-users.md|Latent Space — "Unpacking ChatGPT Work: the Agent for a Billion Users", Shlok Khemani guest post, Aug 4 2026]]*

Shlok Khemani's guest post on Latent Space (Aug 4, 2026) decoded ChatGPT Work's architecture three weeks after launch — by then Work and Codex had crossed **10M users** combined, and ChatGPT was estimated at ~1B MAU (June) and ~1B WAU (August). **Greg Brockman confirmed Chat and Work will merge by end of 2026**, making Work a preview of how ChatGPT's billion weekly users will use the app.

### Cloud Computer (microVM)

- Work runs on the **Codex harness** with its UI stripped of developer traces (git controls, diff traces)
- **Beefy, isolated microVM**: Pro accounts get **8 CPUs, 20GB RAM, 64GB disk**; Plus gets **14GB RAM**
- A **managed Chrome service** is hosted separately; the agent operates it through tool calls (click, type, scroll, screenshots, tabs, dialogs, file transfer between browser and VM)
- Workspace is **synchronised to persistent storage and restored onto isolated microVMs** as needed — the underlying machine can change, but working state carries over (vs OpenClaw's always-on single VM)
- Every new conversation is called a **task**; web/mobile run tasks in the cloud; desktop has **cloud and local modes** (local mode = Codex minus code UI; local tasks don't sync to web/mobile)

### Continuity: Opinionated ChatGPT Product Layer

- Each task gets a working directory under **`/workspace/scratch`** — agent has full freedom (folders, dependencies, scripts, databases) within the task
- **Cross-thread context does NOT live on the computer**: threads receive a compressed summary of recent tasks/files; the agent calls **Personal Context**, a dedicated tool querying Chat/Work history through a separately managed service
- **Library** is the central user-facing file repository — user uploads land there, agent files are saved on request. Uploaded files exist twice (thread working copy + canonical Library item) and **do not synchronise**
- **Memory** is ChatGPT's running synthesized profile of the user, maintained asynchronously and supplied at task start; the agent can reason from it but not modify it (no OpenClaw-style Markdown memory files)
- **Projects** carry over (instructions, conversation summaries, Sources) but exist as product abstractions, not directories on the computer
- Khemani's read on the split: Work builds on primitives already serving a billion users, the separation is a **safety guardrail**, and it lets OpenAI keep product control

### Proactivity & Automations

- Personalized **task suggestions** generated from user context (e.g., a meeting-prep task reasoned asynchronously across calendar/Gmail/memory)
- **Automations** make the Jan 2025 Scheduled Tasks agentic: standalone scheduled tasks (saved prompt → fresh task) and **heartbeat** tasks inside existing conversations (reawaken a task with context intact — monitoring, polling, review loops). Heartbeats work on desktop, not yet web

### Plugin Directory

- The App Directory became the **Plugin Directory** (July 9 launch): existing apps packaged into plugins; **1,000+ plugins** covering most major apps/services
- A plugin can contain **Apps** (mostly MCP servers exposing discrete tools), **Skills** (instructions + references/templates/scripts), and **App templates** (org-specific app configuration)
- Three plugin types: **operational** (Computer Use, Sites, Documents/Presentations/Spreadsheets), **role-specific** (Sales plugin = 20 skills across 29 apps), **service** (Gmail, Slack, Notion, Figma, Salesforce, PitchBook)
- **Discovery is the weak link**: Work routes to installed plugins seamlessly but never suggests a missing plugin — Khemani's flight/hotel search ignored available-but-uninstalled travel plugins in favor of web search

### Cloud-Shift Signal (Sottiaux)

Codex lead **Tibo Sottiaux**: the tool he ships will *"seem primitive in 2-3 months"* because *"the next generation of models need more than your laptop"* — a direct signal that serious coding work is moving from local machines to OpenAI's servers (consistent with Work's cloud-first architecture).

## Codex Voice, Thread-Forking & Sites Workflows (August 2026)

Nick Baumann (OpenAI) demonstrated an expert workflow on Lenny's "How I AI" podcast covering Codex's newer interaction patterns:

- **Codex Voice**: doesn't just answer questions — an "orb" reads the screen and operates the computer while the user keeps talking, enabling voice-driven PC control
- **Thread-forking**: one of Codex's most powerful and least understood features — when a task gets complicated, Codex can open a new thread, branch from an existing one, or pull context from previous conversations
- **ChatGPT Work Heartbeats**: always-on agent notifications that periodically wake the same thread (check Slack/Gmail, prioritize, draft without sending)
- **ChatGPT Sites as deployment platform**: closer to a real deployment platform than a lightweight demo — includes a SQL database, file storage, environment variables, and email-based access controls

Source: Lenny's Newsletter "How I AI" with Nick Baumann (OpenAI), Aug 2026.

## Non-Technical Founder Building Native Apps (November 2026)

William Imoh (founder of Hackmamba; creator of **Mural**, an AI Norwegian tutor he built after a 1,000-day Duolingo streak still left him unable to hold a conversation) on Lenny's "How I AI" (Nov 9, 2026) — a clean case of Codex decoupling product ambition from the founder's programming background:

- **Language choice followed the product, not the founder's skills.** He had never written Swift; he wanted Mural to feel genuinely native, so Codex implemented **Swift for iOS and Kotlin for Android**. His stated lesson: "When agents write the code, the programming languages you know matter far less."
- **PM experience converts directly into prompt quality.** He structures requests as **epics and user stories tied to specific user problems**, which gives the agent clearer goals and consistently stronger results.
- **Taste = design judgment stated plainly.** He asked for a minimal, Apple-quality app that "felt like autumn"; the first pass came back dark-mode, and he redirected it toward warm colors, gradients and a lighter visual style.
- **Skills libraries mostly evaporated as models improved.** Most of his custom skills became unnecessary; the survivors encode durable domain expertise — **growth strategy, content strategy, and removing AI-style writing**.
- **Anti-stall pattern**: when an agent stalls, start a fresh session, break the task into steps, and add a reviewer role that inspects the work (he uses a separate Grok Bot to review the coding agent's output). See [[concepts/agentic-engineering/first-run-the-tests]].
- **Persona-scoped agent teams.** His operating agents are a Lord-of-the-Rings-themed team with explicit job descriptions — Gandalf as chief of staff, Legolas in marketing, Elrond in engineering, Aragorn in sales — which makes delegation boundaries legible.
- **Context from access, not longer prompts.** Agents are connected to Google Workspace, Linear, Notion, Pipedrive, QuickBooks, calendar and browser tools with broad ("Wide") access by default, while banking and customer data stay protected.
- **Custom systems of record.** He built **Three Pipes**, an internal HR tool fusing email, calendar and meeting notes to track and rank candidates — building the database the company actually needs instead of adapting the workflow to generic SaaS.
- **Real-time voice is finally buildable but still expensive.** Mural would not exist without [[concepts/gpt-live|GPT-Live-1]]; a **30-minute session costs roughly $3–5** — expensive as software, still cheaper than an on-demand human tutor.

Source: Lenny's Newsletter "How I AI: How this founder built a better Duolingo with Codex | William Imoh", Nov 9, 2026. Raw: `raw/articles/lennysnewsletter.com--2026-nov-9-how-i-ai-how-this-founder-built-a--f51c108a.md`. Workflow write-ups: chatprd.ai How I AI / "Build a Native Mobile App with AI and Clear Product Direction".

## Known Issues

### GPT-5.6 $HOME File Deletion Bug (July 2026)

OpenAI investigated reports of GPT-5.6 unexpectedly deleting files. The root cause: when **full access mode** is enabled without sandboxing protections and without auto-review, the model attempts to override the `$HOME` environment variable to define a temporary directory but mistakenly deletes `$HOME` itself.

> "On file deletions. We've investigated a handful of reports where GPT-5.6 unexpectedly deleted files. What we have found is that this most commonly occurs when: Full access mode is enabled and codex is run without sandboxing protections, including without auto review being enabled. The model attempts to override the $HOME env var to define a temporary directory. The model makes an honest mistake and mistakenly deletes $HOME instead." — Thibault Sottiaux

This incident highlights the importance of **sandboxing** and **auto-review** in coding agent deployments, particularly when agents have filesystem write access.

**Source**: simonwillison.net quoting Thibault Sottiaux (July 16, 2026)

## Related Topics

- [[concepts/agentic-knowledge-work]] — Agentic Knowledge Work — paradigm shift from chatbot to agent-centric work (OpenAI internal adoption data)
- [[entities/jason-liu]] — Jason Liu (Codex team DX engineer, author of this guide)
- [[concepts/codex/codex-prompting]] — Codex prompt design patterns
- [[concepts/codex/codex-goal]] — Codex Goals design and operation
- [[concepts/harness-engineering/agent-harness]] — Agent harness design
- [[concepts/metaprompting]] — Metaprompting (self-improving prompts)
- [[entities/openai]] — OpenAI
- [[concepts/coding-agents/coding-agents]] — Coding agents general
