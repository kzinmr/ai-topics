---
title: "Dark Factory Software Factory"
type: concept
created: 2026-04-13
updated: 2026-12-27
tags:
  - concept
  - multi-agent
  - automation
related: [agent-team-swarm, openai-symphony, anthropic-managed-agents, sairahul1, scion-anthropic-version-control]
sources:
  - https://simonwillison.net/2026/Feb/7/software-factory/
  - https://simonwillison.net/2026/Jan/28/
  - https://github.com/strongdm/attractor
  - https://github.com/strongdm/cxdb
  - raw/articles/2026-05-25_sairahul1_claude-code-software-factory-7-agents.md
  - raw/articles/2026-06-15_factory-ai_software-factory-2.0.md
  - raw/articles/2026-06-26_warp_we-are-now-factory-engineers-not-product-engineers.md
  - raw/articles/2026-08-28_ubereng_running-software-factory-efficiently-at-uber-scale.md
  - raw/articles/x.com--sarahfim--anti-slop-software-factory--2026-10-12.md
  - raw/articles/2026-10-21_warp_rolling-out-software-factories.md
  - raw/articles/2026-10-21_warp_self-improving-software-proactive-agents.md
  - raw/articles/2026-10-30_warp_7-ways-to-build-a-software-factory.md
  - raw/articles/seangoedecke.com--software-factories-should-have-a-low-output-volume--f7107bb1.md
---

# Dark Factory Software Factory

**Source:** Simon Willison's Weblog (2026-01-28, 2026-02-07)
**Practitioners:** StrongDM AI Team (Justin McCarthy, Jay Taylor, Navan Chauhan)
**Related:** [[concepts/multi-agents/agent-team-swarm]], [[concepts/openai/symphony]], [[concepts/anthropic/managed-agents]]

---

## Overview

A **"Dark Factory"** is the highest level of automation in software development, where **humans write no code and perform no reviews**. The term is a metaphor derived from Fanuc's unmanned factories (robot-operated factories need no lighting = dark).

Simon Willison introduced the concept on January 28, 2026, via Dan Shapiro's "5 Levels of AI-Assisted Programming" model, and elaborated on StrongDM's practical implementation on February 7.

---

## Dan Shapiro's 5-Level Model

| Level | Name | Description |
|---|---|---|
| **Level 1** | Spicy Autocomplete | Early GitHub Copilot, code completion |
| **Level 2** | Chat-Assisted | Ask ChatGPT then copy-paste |
| **Level 3** | Agent-Assisted | Claude Code/Codex executes tasks (human monitors) |
| **Level 4** | The Engineering Team | Write specs and plans, Agent implements. Human acts as manager |
| **Level 5** | Dark Factory | **Fully autonomous development with no humans needed** |

### Level 5 Definition

> At level 5, it's not really a car any more. You're not really running anybody's software any more. And your software process isn't really a software process any more. It's a **black box that turns specs into software**.
>
> Why Dark? Maybe you've heard of the Fanuc Dark Factory, the robot factory staffed by robots. It's dark, because it's a place where **humans are neither needed nor welcome**.
> — Dan Shapiro

---

## StrongDM's Practice

### Team Composition
- **3 members** (Justin McCarthy, Jay Taylor, Navan Chauhan)
- Formed July 2025, achieved working demo in a few months
- Claude 3.5 Sonnet (October 2024 revision) capability improvements were the catalyst

### Key Characteristics

1. **Nobody reviews AI-produced code, ever.** Humans never look at generated code
2. **The goal is to prove the system works.** Resources are heavily invested in testing/validation
3. **Humans design the system.** The human role is to discover new patterns where Agents work effectively

### Digital Twin Universe

StrongDM's most striking concept:

> [The Digital Twin Universe is] behavioral clones of the third-party services our software depends on. We built twins of Okta, Jira, Slack and more. How do you clone the important parts? **With coding agents!**

By using Agents to clone the behavior of dependent services (Okta, Jira, Slack, etc.) and building a complete test environment, StrongDM achieves:
- Test execution independent of external services
- 24/7 automated test operation
- Quality assurance for agent-generated code

---

## Attractor: Non-Interactive Coding Agent

StrongDM's core product released as open source:

- **[github.com/strongdm/attractor](https://github.com/strongdm/attractor)** — The repository contains no code, only Markdown files describing specifications
  - "Have your favorite coding agent read these specs"
- **[github.com/strongdm/cxdb](https://github.com/strongdm/cxdb)** — AI Context Store
  - 16,000 lines of Rust + 9,500 lines of Go + 6,700 lines of TypeScript
  - A system for saving conversation history and tool outputs

### Open Source Ecosystem

Hundreds of open-source implementations appeared within a month of Attractor's release:
- Language-specific forks
- Custom harness implementations
- Property testing / fault injection / fuzz testing integration

---

## Simon Willison's Observations

> "Honestly, six months ago, I thought that was crazy, and today, probably 95% of the code that I produce, I didn't type it myself."
> — Simon Willison, Lenny's Podcast (2026-04)

While Willison positions the Dark Factory as "a vision of the future," he highlights important caveats:

- He doesn't write 95% of his own code, but **the remaining 5% of design decisions are critically important**
- AI writing code has become easy, but the judgment of **"what to build and why"** remains a human responsibility
- The design of testing and validation infrastructure is the key to Dark Factory success

---

## Conditions for Achieving Dark Factory

Extracted from StrongDM and Willison's observations:

| Condition | Description |
|---|---|
| **Powerful Harness** | Agent execution environment, tool integration, guardrails are essential |
| **Automated Test Network** | Property testing, fault injection, E2E tests |
| **Digital Twin** | Cloned environments for dependent services |
| **Spec-Driven** | Detailed specification documents are the sole input to Agents |
| **Proof of Work** | Quality is proven by test pass and CI success, not by the code itself |
| **Human System Design** | Humans focus on system design and pattern discovery |

---

## 5-Level Model and Agent Team/Swarm Relationships

```
Level 1-2: Individual productivity tools (Copilot, ChatGPT)
Level 3: Harness Engineering (single Agent + execution environment)
Level 4: Agent Team / Swarm (multi-Agent coordination, Symphony/Managed Agents)
Level 5: Dark Factory (fully autonomous, humans design only)
```

OpenAI Symphony and Anthropic Managed Agents provide Level 4 infrastructure, while StrongDM's practice points the way toward Level 5.

---

## Case Study: @sairahul1's Claude Code 7-Agent Factory (May 2026)

@sairahul1 ([[entities/sairahul1|Rahul]]) presents a practical guide to a personal-developer Dark Factory using Claude Code. A pipeline of 7 specialized agents that overcomes the limitations of vibe coding.

### 7-Agent Configuration

| # | Agent | Role | Tool Restrictions |
|---|-------|------|-----------|
| 1 | **Codebase Researcher** | Codebase investigation, pattern documentation | Read, Grep, Glob (read-only) |
| 2 | **Story Writer** | User story and acceptance criteria creation | Read (read-only) |
| 3 | **Spec Writer** | Technical design document (blueprint) creation | Read, Grep, Glob (read-only) |
| 4 | **Backend Builder** | API, service, DB, and unit test implementation | Read, Edit, Write, Bash (backend only) |
| 5 | **Frontend Builder** | Component, page, and UI test implementation | Read, Edit, Write, Bash (frontend only) |
| 6 | **Test Verifier** | Acceptance test creation against criteria | Read, Edit, Write (test files), Bash |
| 7 | **Implementation Validator** | Diff report between implementation and spec (no edits) | Read, Grep, Glob (read-only) |

### Pipeline Design Highlights

- **3 human checkpoints**: Story approval → Design doc approval → PR review (everything else is fully automated)
- **Importance of CLAUDE.md**: 100-300 line repository root Markdown — add rules each time AI makes a mistake, evolving as the team's collective knowledge
- **Context isolation**: Each agent operates with a clean context window containing only necessary information — preventing propagation of false assumptions
- **Context Drift rules**: Inline fix for small typos, discard entire conversation and restart for wrong architectural assumptions
- **Setup in 2-3 hours**: A practical factory that individual developers can build in a weekend

### Comparison with StrongDM

| Aspect | StrongDM Attractor | @sairahul1 7-Agent Factory |
|------|-------------------|--------------------------|
| Target | Team (3 people) | Individual developer |
| Code review | Humans never look | Validator auto-checks, human only for PR |
| Testing strategy | Digital Twin Universe | Acceptance tests + Validator |
| Setup | Large-scale infrastructure (cxdb, attractor) | 2-3 hours, CLAUDE.md + 7 agent definitions |
| Autonomy level | Level 5 (fully autonomous goal) | Level 4 (coordinated team with human supervision) |

Source: [[raw/articles/2026-05-25_sairahul1_claude-code-software-factory-7-agents]]

## Case Study: Factory.ai Software Factory 2.0 (June 2026)

**Factory.ai** ([[entities/factory-ai|Factory]]) announced **Factory 2.0: From coding agents to software factories** in June 2026, expanding from standalone coding agents to an interconnected, agent-native, end-to-end software factory system. This represents a commercial enterprise interpretation of the Dark Factory concept.

### Spectrum of Autonomy

Factory 2.0 introduces a graduated **spectrum of autonomy** — acknowledging that organizations don't start at Level 5 but progress through deliberate stages:

| Tier | Name | Description | Autonomy Level |
|------|------|-------------|----------------|
| 1 | **Droids** | Task-level autonomous agents | Level 3 (Agent-Assisted) |
| 2 | **Automations** | Recurring workflow coordination with shared objective and memory | Level 3-4 transition |
| 3 | **Droid Computers** | Remote and persistent execution for long-running or local agents | Level 4 (Engineering Team) |
| 4 | **Missions** | Multi-agent autonomous execution solving complex tasks over hours/days via parallel decomposition | Level 5 (Dark Factory) |

### Three Core Requirements

Factory 2.0 argues a robust software factory must have:

1. **Model Independence** — Every model has different trade-offs of cost, performance, and speed. No single model fits every enterprise need. The factory must allow deliberate model selection or rely on a **Router** to automatically choose the best model per task.

2. **Sovereign Intelligence** — Organizations must own their factory: cloud-hosted, bring-your-own-key, self-hosted data plane, EU-specific, or completely air-gapped. Sovereignty means owning a system that learns from itself — every agent session, code review, and resolved incident feeds back into the loop. Capability stays inside the organization's walls.

3. **Continual Learning and Self-Improvement** — Every SDLC stage must be instrumented. When code review, security analysis, documentation, QA, and incident response run on the same platform, they share the same agent core, model router, and organizational context. A security finding informs code review; a deployment triggers a documentation update; an incident correlates with the PR that caused it.

### Enterprise Production Customers

Factory 2.0 is live with enterprise customers including **NVIDIA, EY, Adobe, Palo Alto Networks, Adyen, Blackstone, Wipro, and Comarch**. This demonstrates that Dark Factory concepts have moved beyond early adopters into Fortune 500 deployment.

### Comparison with Other Approaches

| Aspect | StrongDM Attractor | @sairahul1 7-Agent Factory | Factory.ai 2.0 |
|--------|-------------------|--------------------------|----------------|
| Target | Team (3 people) | Individual developer | Enterprise organizations |
| Autonomy | Level 5 goal (humans design) | Level 4 (coordinated with checkpoints) | Spectrum (Droids → Missions) |
| Model strategy | Claude 3.5 Sonnet | Claude Code | Model-independent Router |
| Infrastructure | Digital Twin Universe | CLAUDE.md + agent definitions | Full SDLC platform |
| Sovereignty | Open source (attractor, cxdb) | Personal setup | Air-gapped / self-hosted options |
| Continual learning | Implicit via test feedback | Explicit CLAUDE.md evolution | Platform-wide feedback loops |

Source: [[raw/articles/2026-06-15_factory-ai_software-factory-2.0]]

## Warp's Factory Engineering (June 2026)

**Source:** Zach Lloyd (Warp CEO) — [We are now factory engineers, not product engineers](https://www.warp.dev/blog/we-are-now-factory-engineers-not-product-engineers) (2026-06-18)
**Platform:** Oz — Warp's cloud software factory platform

Zach Lloyd, CEO of Warp, published an internal memo to the Warp team in June 2026 announcing a paradigm shift: **engineers are no longer product engineers — they are factory engineers**. This memo represents the most explicit articulation of what the shift to Dark Factory means for engineering organizations at a practical level.

### Key Paradigm Shift

| Concept | Old Paradigm (Product Engineering) | New Paradigm (Factory Engineering) |
|---------|-----------------------------------|------------------------------------|
| **Job** | Write code to build product features | Build the machine that builds the product |
| **Success metric** | Features shipped per engineer | % of changes shipped automatically at what cost |
| **Cost model** | R&D expense (budgeted) | COGS (variable cost per unit output) |
| **Human role** | Primary builder | Meta-engineer of the factory system |

### Factory Efficiency Metric

> Factory efficiency = **shipped product / (inference cost + human time cost)**

Lloyd argues that the days of unlimited token budgets for interactive coding agents are ending. Companies will assess their factories in terms of ROI: **if they spend a dollar on automation, does their business get more than a dollar of value?** Software production transitions from an R&D expense to a **variable cost** on the P&L — it becomes COGS (Cost of Goods Sold).

This reframes development from a fixed-cost headcount model to a marginal-efficiency model, directly paralleling manufacturing economics.

### Meta-Engineering

Lloyd introduces **meta-engineering** as the defining engineering discipline of the automated development era:

> Meta-engineering is engineering the system in which coding agents can most effectively build and ship useful stuff.

The meta-engineer's job is not to produce code but to design, instrument, and continuously improve the factory pipeline — the harnesses, prompts, workflows, evaluation frameworks, and feedback loops that agents operate within.

### The Automation-First Mandate

Every **human-in-the-loop (HITL) interaction is viewed as a failure to learn from**. The mandate is:

- **Automation-first**: Always attempt full automation first
- **Semi-automation fallback**: If full automation isn't possible, have agents do triage, verification, or review — anything that reduces the human burden
- **Learn from every failure**: When a human must intervene, the factory should record why and self-improvement agents should analyze the pattern
- **Push toward full autonomy**: The percentage of fully automated tasks is the primary throughput metric

### Factory Workflow

The factory workflow defined by Warp mirrors and extends the Dark Factory pipeline:

```
1. Triage agent → understand and reproduce the issue
2. Spec agent → write specifications (if ambiguity or scope warrants)
   → Human reviews specs
3. Implementation agent → writes code
4. Code review agent → reviews implementation
5. Verification agent → computer-use or other automated verification
   → Human reviews code + verification output (fallback)
6. CI/CD → ship it
7. Monitor agent → create issues from production observation (completing the loop)
```

When a task is determined automatable, it moves directly from triage → implementation → review → verification → ship without human touchpoints. Humans intervene only at spec review or code review when the factory determines it cannot proceed autonomously.

### Self-Improvement Agents

Warp's Oz platform includes dedicated **self-improvement agents** that:

1. **Analyze factory conversations** for patterns of token waste and suggest efficiency gains
2. **Eval different harnesses and prompts** and record which work best for future executions
3. **Record every HITL intervention** and attempt to improve the flow to make recurrence less likely
4. **Propose improvements** to the factory workflow itself

This creates a closed feedback loop where the factory actively improves its own efficiency over time.

### Recursive Self-Improvement Goal

> "If we get this right, the factory will eventually reach a state of **recursive self-improvement**. This is the golden path."
> — Zach Lloyd

The ultimate goal is a factory that can improve its own factory workflow, creating a compounding acceleration of automation capability.

### Warp's Oz Platform

Oz is Warp's cloud software factory platform — the infrastructure through which Warp runs its own factory and which it sells to other companies. Warp's open-source terminal (with nearly 1M developers) is itself built via Oz's factory workflow and is visible at [build.warp.dev](https://build.warp.dev). Lloyd notes that at the time of the memo, the factory was "half-working" — with ~1300 issues in a ready-to-implement state — and the goal is to make it fully operational.

### Relationship to Other Approaches

| Aspect | StrongDM Attractor | @sairahul1 7-Agent Factory | Factory.ai 2.0 | Warp Factory Engineering |
|--------|-------------------|---------------------------|----------------|--------------------------|
| **Paradigm** | Spec-driven autonomy | Personal pipeline | Enterprise spectrum | **Factory engineer meta-discipline** |
| **Key metric** | Quality via tests | Code review pass | Autonomy tier | **Efficiency = product / (inference + human cost)** |
| **Human role** | System designer | Manager with checkpoints | Graduated autonomy | **Meta-engineer of the factory** |
| **Learning mechanism** | Test feedback | CLAUDE.md evolution | Platform feedback loops | **Self-improvement agents + token waste analysis** |
| **Ultimate goal** | Level 5 autonomy | Level 4 productivity | Spectrum from L3-L5 | **Recursive self-improvement** |

Source: [[raw/articles/2026-06-26_warp_we-are-now-factory-engineers-not-product-engineers]]

### Rollout Tactics and Proactive Agents (October 2026)

Two October 2026 Warp posts extend the June memo from *what* a factory is to *how an organization adopts one* and *what the agent decides on its own*.

**Organizational rollout (Zach Lloyd, "Tactics for rolling out software factories")** — the stated goal is explicitly **not full automation**: it is shipping the highest-impact software as fast and cheaply as possible, proved by measuring and tuning the factory. Prerequisite: at least some product engineering must run *through* the factory rather than via local coding agents, which requires **centralizing agents into one shared configuration** the team optimizes together. Two entry strategies:

1. **Simple low-risk automations** on tasks engineers regard as chores — Warp's own factory fixes Sentry-reported server crashes, triages dogfood issues, generates the weekly changelog, and updates public docs. Deliberately *not* starting with backlog-fixing loops: unreviewed agent PRs turn a team off a factory approach — the **"slop cannon"** failure. A factory-champions team tunes automations before wide rollout, and every automation output needs a clear owner plus a decent signal-to-noise ratio.
2. **Make direct prompting through the factory as easy as tagging an agent** in existing tools. At Warp the majority of direct prompting now starts in Slack and continues in Linear/GitHub with the same context.

Positioning matters: sell the factory as an **infrastructure platform** where everyone does factory engineering, not as a "product". Encourage, don't require; celebrate shipped work, **not token spend**. Metric order is deliberate — adoption first (**% of merged PRs through the factory**), then throughput, cycle time, and cost per PR.

**Proactive agents (Ben Holmes, "Self-improving software")** — small loops (computer-use verification, auto-fix CI, adversarial review) are "building trust", but the unfinished part is the **one large loop** from task to shipped product: agents deciding *what to build next*. Three deployed patterns:

- **Proactive bug fixes** — not clearing a backlog, *creating* it. A webhook-triggered agent (Warp "automations file": trigger + prompt + model) receives a fatal Sentry alert, investigates, and ships the PR with the small-loop safeguards attached. The "factory foreman" prompt is the whole integration surface.
- **Proactive agent self-improvement** — aggregate all team agent sessions (traces, tool calls, artifacts), LLM-as-judge score them against team-defined rubrics (e.g. an efficiency scorer: "did the agent reach a solution in the fewest steps?"), have an agent find common causes in low-scoring sessions, then propose changes to the codebase, skills, or AGENTS.md. Holmes is careful to distinguish this from RSI — it improves the *process behind* the software, and the gains land in velocity, quality, and delivery cost. The discipline has names: gardening, meta-engineering, **factory engineering**.
- **Proactive product work** — the sensitive one. Customer-discovery transcripts (recorded via Grain) are exposed to agents over MCP; an agent re-reads them on a cadence, finds where customers commonly get stuck, and proposes roadmap items — first to Slack, then as Notion tasks. Human taste stays in the loop; agents remove the friction of assembling the evidence.

Sources: [[raw/articles/2026-10-21_warp_rolling-out-software-factories]], [[raw/articles/2026-10-21_warp_self-improving-software-proactive-agents]]

## Case Study: Uber's Software Factory at Enterprise Scale (August 2026)

**Source:** Uber Engineering (@UberEng, post author @udaykiran) — [Running a Software Factory Efficiently at Uber Scale](https://x.com/ubereng/status/2093444169037762840) (X Article, 2026-08-28; companion to their AI Engineer 2026 talk)

Uber is the first public report of a **Fortune-500-scale software factory with measured cost curves** — the "is this economical?" question that StrongDM (3-person team) and Warp (startup memo) could not answer.

### Reported Scale (Feb–Aug 2026)

- **>70% of pull requests** attributed to local or cloud agents
- **3,600+ agent skills** built across the SDLC; **30K+ agent skill executions per day**
- Weekly active users across all agentic offerings grew **7x**; weekly agentic requests **9.4x**
- Growing share of sessions initiated by **managed agents, not humans**: code review, self-healing CI, E2E PRs with visual validation, on-call triage, bug debugging — with human review/escalation
- Cost trend despite that growth: total AI spend **stable since April**; cost per 1,000 model requests **-34%** from peak; cost per session **-52%** from June peak

### The Factory Cost Equation

Uber decomposes any agent session's cost into independently measurable terms — adoption/engagement terms (to grow) and three optimization terms: **price per token × tokens per request × requests per turn**. The "work the agent does on its own behalf" (extra turns, errors, search overhead) is where most optimization effort goes. Full lever inventory is detailed in [[concepts/enterprise-ai-cost-management]] (benchmark-driven Pareto model selection, cheap-model subagent defaults, 400k compaction, Medium reasoning default, 1-hour cache TTL, MCP-via-CLI + tool search, code-mode batching, AI Context Graph grounding, 16-anti-pattern session analytics).

### Position on the 5-Level Model

Uber sits at a **hybrid Level 3→4**: majority agent-authored code (Level 4 territory) but humans retain review and escalation gates; the managed-agent fleet (uReview, self-healing CI, on-call triage) pushes individual SDLC stages toward higher autonomy via a per-agent roadmap of target metrics → eval benchmark → Pareto-optimal model. Notably, Uber's answer to Warp's "factory efficiency = shipped product / (inference + human cost)" framing is operational: measure every term of the cost equation weekly, and treat token waste as an engineering bug rather than a budget cap.

### Comparison with Other Factory Approaches

| Aspect | StrongDM | Warp Factory | Factory.ai 2.0 | **Uber** |
|--------|----------|--------------|----------------|----------|
| Scale | 3-person team | Own product team | Enterprise customers | **~all employees, Fortune 500** |
| Public cost data | None | Efficiency formula | None | **Full cost curves (-34%/-52%)** |
| Model strategy | Claude-only | Oz platform | Router | **Per-workload Pareto selection, benchmarked** |
| Context strategy | Digital Twin | Self-improvement agents | Platform memory | **AI Context Graph (24M nodes)** |
| Cost governance | n/a | Token-waste analysis | Budgets | **Visibility + nudges, no hard caps** (post-June) |

Source: [[raw/articles/2026-08-28_ubereng_running-software-factory-efficiently-at-uber-scale]]

### Follow-up: Skills as the Factory's Unit of Work (November 2026)

Uber's sequel report ("How Uber Evals 1 Million Agent Skill Invocations a Month", 2026-11-23) shows the factory layer that sits on top: the skills marketplace grew from 1 skill (Oct 2025) to **5,000+ with >1M invocations/month**. Key factory machinery: three-tier graduation (Domain → Core → Always-on), the `aifx` cross-agent installer, per-skill cost telemetry, spec-first compiled SKILL.md, a 5/80/15 eval suite with trajectory grading and blind-judge ablation, Code Mode scripts replacing MCP tool preloads (50–70K token saving), and an agent-self-reported "papercut" bug flywheel. Full synthesis: [[concepts/enterprise-skill-fleet-operations]].

Source: [[raw/articles/2026-11-23_ubereng_how-uber-evals-1-million-agent-skill-invocations-a-month]]

## Case Study: Composio's Anti-Slop Factory (October 2026)

**Source:** Sarah (@sarahfim), lead product engineering at [[entities/composio|Composio]] — ["How to build an anti-slop software factory for teams of 30+"](https://x.com/sarahfim/status/2109736893198016898) (X Article, 2026-10-12)

The **mid-scale datapoint** between StrongDM (3-person) and Uber (Fortune-500): a dashboard repo with ~50 contributors spanning engineering, product, and marketing — all bringing their *own* personal agents. Sarah's central claims:

- **The repository is the factory**, not the agent/harness/skills. CI, lint rules, types, and tests are the machinery; the goal is to make it "almost impossible" for any BYO agent to write bad code.
- **Slop compounds**: an agent in a sloppy repo slops a plan → slop implementation → self-reviews its own slop; at scale this is exponential and velocity decays.
- **Lint rules > skills**: agents ignore instructions, skills rot as models improve; lint closes the loop immediately and applies to every agent. 38 custom lint rules, `useState`/`useEffect` banned outright.
- Seven repo practices (co-location, e2e types, tolerated duplication, lint, E2E replay tests, bugbots-last, fast CI) before cloud agents — their internal **Zen** agent has merged 1,300+ PRs since Feb 2026.

Full analysis: [[concepts/coding-agents/lint-rules-as-agent-feedback-loop]].

## Case Study: Warp's 7 Table-Stakes Criteria (October 2026)

**Source:** Ben Holmes, [[entities/warp-terminal|Warp]] — ["7 core components for building a software factory"](https://www.warp.dev/blog/7-ways-to-build-a-software-factory) (2026-10-29)

Warp's definition, stated plainly: a software factory is **centralizing your system of agents into one place to build software** — "the same way engineers agree on CI, we should agree on how agents are run." Rationale: shared security management, ROI tracking, and team-level (not per-machine) agent efficiency. The seven criteria as table-stakes:

1. **Factories as Code** — shared agent configuration lives in version control like Terraform: check-in with code owners, test with rollback, review as diffs. One set of model selections, secrets/MCP definitions, and a cost/quality dashboard; agents can propose diffs to their own factory config from feedback, benchmark results, and self-review loops. Hosted in Warp Factories or your own forge (GitHub/GitLab/Azure DevOps).
2. **Unified Conversation History** — all agent sessions flow through one source (cloud-hosted agents), not engineers zipping Claude/Codex sessions into S3. Preserves a **personal inbox** view to separate which agents need *your* attention vs. teammates'. Transcripts self-hostable.
3. **Benchmarks as a first-party primitive** — replay past team conversations from a specific repo state to find the best cost/performance model **for your team's tasks** ("SWE-bench on your own data" — internally dubbed "Me Bench"); plot cost-vs-performance Pareto curves and deploy the winning config as an update.
4. **Factory Chat** — multiplayer prompting in Slack/Teams as intake, tagging from Linear/Jira, full backlog automation; agents track work on a task board to guard against duplicates and generate weekly team summaries; a web view is the source of truth for plans/PRs/recordings.
5. **Artifacts** — surface outputs, not just activity: linked issues, stacked PRs, plans, screenshots — attached to the PR and inline in the conversation.
6. **Computer Use + Auto Trim** — end-to-end verification named as **the primary current bottleneck for agents**: agents click through the app they built and attach before/after screenshots and recordings; auto-trim calls out cursor clicks and cuts dead space, condensing 3–4 minutes of verification into a ~15-second recording. Multi-OS runners (Linux/macOS/Windows) let agents drive native simulators (e.g. mobile) so reviewers never rebuild the setup locally — reported to dramatically cut review times.
7. **Agent Action Timeline** — full traces (conversation + tool calls + MCP access + artifacts) for both agent-side self-improvement and human visual debugging.

Positioning: this is Warp's fourth software-factory post (June memo → self-improving review → computer-use verification → this), and the most **standardization-flavored** — where Composio's anti-slop factory below makes the *repo* the factory, Warp makes the *centralized agent runtime* the factory. The "Me Bench" replay idea and the verification-bottleneck claim are the two transferable concepts beyond product marketing.

**Source:** [[raw/articles/2026-10-30_warp_7-ways-to-build-a-software-factory]]


## Counter-thesis: factories should have LOW output volume (Sean Goedecke, Dec 2026)

Sean Goedecke's Dec 2026 essay "Software factories should have a low output volume" attacks the field's shared premise — that a software factory must ship a torrent of code (100x/1000x PR volume, tooling for unreviewable firehoses). His position: the **Using AI to write better code more slowly** camp — a factory should write a ton of code *internally*, iterate, and ship "one small PR a day, but that one PR would be actually good."

Supporting arguments:
- Many highest-impact features cost ~2,000 lines total; most bugfixes are a line here or there, or code *removal*. There is not "thirty million lines of code worth of useful work to do every day" once the megaproject migrations are done.
- Good products are small, carefully-curated, highly-polished feature sets; the bottlenecks — taste, design, user-sense, judgement — are not addressable by higher code volume. "I could already have written a bunch more features if I wanted to."
- Spending millions of dollars of tokens targeting **volume** would be "a catastrophic mistake"; for big-tech stewardship work it is "fantastically valuable to have the *right* software." Exception: megaproject rewrites and some greenfield work justify high initial volume.

The essay lands as a direct rebuttal to the same-week **Warp Open Factory Spec** announcement ([[entities/warp-terminal]], raw 2026-12-11), whose premise is factory standardization and throughput. It also tempers the acceptance-bar framing in Composio's Anti-Slop Factory above: Goedecke moves the factory's KPI from throughput to diff quality.

Source: raw/articles/seangoedecke.com--software-factories-should-have-a-low-output-volume--f7107bb1.md

## Multiplayer extension: humans + agents in one workspace (Dec 2026)

Vanishing Gradients' "State of AI in 2026" year-in-review (27 Dec 2026) folds the software-factory thread into a **multiplayer** frame: the factory is no longer one operator plus agents but a shared workspace — **AI Engineer Sydney's experiment ran 27 people + 23 agents on one organisation** (full write-up in [[entities/hugo-bowne-anderson]] §Log, Dec 18 entry), and "multiplayer AI organisations" is one of Hugo's named **2027 predictions**. Related factory-adjacent material in the same review: Eleanor Berger & Isaac Flath's **living documentation** (docs that the factory keeps current itself) and Wes McKinney's ~1M-agent-written-lines agent-reviews-agents loop. This extends the factory concept from automation topology to **organizational topology** — the intake, review, and memory layers above become human-agent shared surfaces rather than agent-internal machinery. Raw: `raw/newsletters/2026-12-27-the-state-of-ai-in-2026-what-mattered-most-and-what-it-means-for-2027.md`

## Related

- [[concepts/multi-agents/agent-team-swarm]] — Higher-level concept of multi-Agent coordination
- [[concepts/openai/symphony]] — Orchestrator enabling Level 4
- [[concepts/anthropic/managed-agents]] — Platform foundation for Level 4
- [[concepts/harness-engineering]] — Foundation for execution environment design across all levels
- [[entities/sairahul1]] — Originator of the 7-Agent Factory
- [[entities/scion-anthropic-version-control]] — Anthropic's Scion/Antique: the source-control bottleneck that appears once the factory merges 30k changes/day

---

## Sources

- [Simon Willison: The Five Levels](https://simonwillison.net/2026/Jan/28/) (2026-01-28)
- [Simon Willison: How StrongDM's AI team build serious software](https://simonwillison.net/2026/Feb/7/software-factory/) (2026-02-07)
- [StrongDM Attractor](https://github.com/strongdm/attractor)
- [StrongDM CXB](https://github.com/strongdm/cxdb)
- [Business Insider: Simon Willison says the 'dark factory' is the next big thing in AI](https://tech.yahoo.com/ai/articles/simon-willison-says-dark-factory-224709005.html) (2026-04-04)
