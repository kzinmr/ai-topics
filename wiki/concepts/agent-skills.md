---
title: "Agent Skills"
type: concept
created: 2026-04-25
updated: 2026-12-27
tags:
  - architecture
  - mcp
  - developer-tooling
  - claude-code
  - coding-agents
  - openai
  - evaluation
  - harness-engineering
  - ci-cd
aliases:
  - Agent Skills open standard
sources:
  - raw/articles/2026-05-08_anthropic-engineering_equipping-agents-for-the-real-world-with-agent-skills.md
  - raw/articles/2026-05-18_browse-sh-browserbase_agent-skills-catalog.md
  - raw/articles/2026-06-23_warp-dev_self-improvement-loop-for-skills.md
  - https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
  - raw/articles/2026-03-09_openai-developers-blog_skills-agents-sdk.md
  - raw/articles/2026-02-11_openai-developers-blog_skills-shell-tips.md
  - raw/articles/2026-01-24_openai-developers-blog_eval-skills.md
  - raw/articles/2026-09-04_pvncher_rethinking-skills-and-prompts-for-gpt-6-astra.md
  - raw/articles/arxiv-2610-01564-chaining-skills-to-hijack-llm-agents.md
  - raw/articles/simonwillison.net--2026-oct-22-donating-agent-skills--4b2657f9.md
related:
  - building-effective-agents
  - effective-harnesses-for-long-running-agents
  - mcp
  - claude-code-best-practices
  - codex
  - evals-for-ai-agents
  - harness-engineering
---
# Agent Skills

An **open standard** published by Anthropic (December 18, 2025) for dynamically granting domain-specific expertise to agents.

> "Building a skill for an agent is like putting together an onboarding guide for a new hire."

## Core Concept

Skills = **directories** containing instructions, scripts, and resources. Agents dynamically discover and load them to improve performance on specific tasks.

## Structure

```
skill-name/
├── SKILL.md          # Required: YAML frontmatter + main instructions
├── references/       # Optional: additional reference files
├── scripts/          # Optional: executable code
└── templates/        # Optional: templates
```

### SKILL.md

```yaml
---
name: pdf
description: PDF document editing and form filling capabilities
---
# PDF Skill

Instructions for editing PDFs and filling forms...
```

## Progressive Disclosure — 3-Layer Design

| Level | Content | Context Consumption |
|-------|---------|-------------------|
| **L1** | `name` + `description` | Always (injected into system prompt) |
| **L2** | `SKILL.md` body | Only when relevant task detected (read via Bash tool) |
| **L3+** | Linked additional files | On demand (agent decides to read) |

**Design principle**: "Like a well-organized manual — table of contents → chapters → appendices, read only when needed."

## Code Execution

Skills can include executable code:
- Deterministic operations like sorting are more efficient as code execution than token generation
- PDF form field extraction scripts → Claude can execute without loading either the script or PDF into context
- Code is deterministic → consistency and reproducibility

## Development Guidelines

1. **Start with evaluation**: Identify the agent's weaknesses on representative tasks → build Skills incrementally from there
2. **Structure for scale**: When SKILL.md grows too large, split into files with references
3. **Separate mutually exclusive and infrequent contexts**: Reduce token usage
4. **Code serves as both executable tool and documentation**: Be clear about which role it should play

## OpenAI Codex Skills Implementation

OpenAI implements skills in [[entities/codex]] using the same open standard, with an emphasis on repo-local workflows, mandatory routing via `AGENTS.md`, and CI automation through GitHub Actions.

### Repo-Local Skills + AGENTS.md

Skills live in `.agents/skills/` (repo-scoped) or `~/.codex/skills/` (user-scoped). `AGENTS.md` acts as a policy layer with if/then rules that mandate skill usage at the right time:

```
## Mandatory skill usage
- Use $implementation-strategy before editing runtime or API changes.
- Run $code-change-verification when code, tests, or build behavior changes.
- Use $pr-draft-summary when work is ready for review.
```

### Skills as Container-Mounted Instructions

Skills are reusable, versioned instruction bundles mounted into hosted shell containers. The platform exposes each skill's `name`, `description`, and `path` to the model for routing. The model loads the full `SKILL.md` body and scripts only when the skill is selected -- the same [[concepts/agent-skills|progressive disclosure model]] as the open standard. Server-side [[concepts/context-engineering/context-management|compaction]] keeps long-running skill workflows coherent without manual context management.

### Codex Record & Replay — Workflow Recording as Skills (June 2026)

In June 2026, OpenAI shipped **Codex Record & Replay**, a feature that lets users demonstrate a recurring workflow — filing expense reports, submitting time off requests, updating deployment manifests — and captures that live demo as an inspectable, editable skill.

**Workflow-recording, not instruction-crafting.** Unlike Hermes/Warp self-improvement loops (which learn from eval failures and automatically revise skill contents) or Claude Code skill bundles (hand-authored `SKILL.md` files with curated instructions), Record & Replay derives the skill from a *live demonstration*. The user shows Codex the steps once; Codex records the sequence of commands, tool calls, and decisions into a structured skill file.

**Inspectable and editable.** The recorded skill is not a black box — users can open the captured steps, reorder them, trim unnecessary actions, and inject additional context. This makes skill authoring accessible to non-experts: instead of writing YAML frontmatter and prompt templates, they show the agent what to do.

**A skill *authoring* method, not a skill *format*.** Record & Replay outputs standard-compliant skill directories (`.agents/skills/<name>/` with `SKILL.md` and supporting files). It does not introduce a new skill format — it introduces a new way to *produce* skills. This is orthogonal to the existing [[concepts/agent-skills|Agent Skills]] concept of `SKILL.md` bundles and progressive disclosure, which define the *structure* and *consumption* of skills at runtime.

**Different philosophy: skills-as-recorded-workflows.** The open standard treats skills as instruction bundles — carefully written prompts that tell an agent how to behave. Codex Record & Replay treats skills as captured demonstrations — sequences a user has already performed, reified into reusable form. One is authorial (write the instructions), the other is observational (show the workflow). Both produce the same underlying artifact, but the authoring path changes who can create skills and how quickly they can be produced.

### Warp Self-Improvement Loop (June 2026)

Warp's self-improvement loop addresses a fundamental scaling problem: AI agent skills degrade at scale because each skill must hold the entire "how" in its context window. As steps grow, the agent trades between a context window full of instructions and incomplete coverage — and neither scales well. Stored instructions are brittle (they break when the environment shifts), while reasoning from scratch is expensive (burning tokens rediscovering familiar solutions each time).

**Composable, executable skills.** Warp treats skills as reusable YAML-defined procedures with three parts: description, execution steps, and context requirements. The agent sees only the name and description — it reasons about *what* to do, while the skill handles *how*. This composition abstraction means skills can be chained (extract → transform → load) without the combinatorial explosion of edge cases.

**Execute → Evaluate → Revise → Execute.** After each execution, Warp automatically evaluates three signals: did the skill complete, did the output match expectations, and did the agent need to intervene? When signals indicate a problem, Warp revises the skill's YAML definition — adding error handling, environment checks, or fallback strategies — rather than fine-tuning the model. Each iteration makes the skill more robust through real execution data, and the compacted skill definition reduces context load on future invocations. This shifts the developer's role from instruction author to skill reviewer.

### OSS Maintenance Case Study

OpenAI uses Codex with skills to maintain the Agents SDK repos (Python + TypeScript). Key skills include `code-change-verification`, `docs-sync`, `final-release-review`, and `pr-draft-summary`. Results: **457 PRs merged in 3 months** (Dec 2025 -- Feb 2026), up from 316 in the prior 3 months. Skills encode the repo's definition of "verified" (format, lint, typecheck, tests), and `AGENTS.md` makes that definition enforceable.

### Systematic Eval Methodology

OpenAI recommends evaluating skills with the same rigor as any prompt. The methodology from their [[concepts/evaluation/evals-for-ai-agents|evals framework]]:

1. **Define success** -- outcome goals, process goals, style goals, efficiency goals
2. **Create targeted prompts** -- 10-20 prompts covering explicit invocation, implicit invocation, and negative controls (`should_trigger=false`)
3. **Deterministic graders** -- use `codex exec --json` to capture structured traces; check for expected commands, file artifacts, and ordering
4. **Rubric-based grading** -- use `--output-schema` for structured qualitative checks (component structure, style conventions)

Glean reported that a Salesforce-oriented skill increased eval accuracy from 73% to 85% and reduced time-to-first-token by 18.1% after applying negative examples and edge-case coverage in descriptions.

### "Rethinking Skills for GPT-6 Astra" (OpenAI Codex DX, September 2026)

Eric Provencher (@pvncher), OpenAI's Codex DX lead, published an official course-correction on skills authoring alongside the GPT-6 Astra release ([[entities/openai-astra]]). His thesis: best practices are deflating — *what used to require handholding and scaffolding no longer does*, and instructions accumulated over the past year (Skills, AGENTS.md, task prompts) are now often liabilities. Three failure modes drove an update to the `$skill-creator` skill's guidance:

1. **Description bloat / skill overload** — every skill's `name` + `description` is always loaded into context so the model can route. Too many skills, or descriptions that are too long, cause Codex to *shorten descriptions to fit*, so the model sees less of each and routes worse. Contradictory or "pick me" descriptions load instructions that don't help the task. Fix: descriptions as short as possible while making the trigger condition clear (e.g. "when handling a migration", not "anything database-related").
2. **Progressive disclosure as the key marker of a useful skill** — reading a skill consumes context, pushing toward compaction and injecting guidance that may not apply. For multi-workflow skills, the root document should be a *minimal router* pointing to supporting docs/scripts — enough to know where to look, without forcing reads that don't matter in the moment. (Consistent with the L1/L2/L3 design above.)
3. **Overly specific guidance now hinders** — many skills were written as elaborate itineraries/recipes. Models got much better at nuance and ambiguity, so prescriptive step-by-step instructions that previously helped can now constrain results.

He adds a multi-model caveat: repo skills also steer *other contributors' agents*, possibly running different models — guidance tuned for one model may overconstrain GPT-6 Astra. And for AGENTS.md (which applies on every repo task): revisit each instruction and ask whether the task still needs it — requiring a full repo map before a typo fix is excessive, since Astra can decide what to read itself. See [[concepts/agents-md-code-quality]] for the complementary "AGENTS.md as conventions" view.

Source: raw/articles/2026-09-04_pvncher_rethinking-skills-and-prompts-for-gpt-6-astra.md

### Comparison: Anthropic vs OpenAI Skill Patterns

| Dimension | Anthropic (Claude Code) | OpenAI (Codex) |
|-----------|------------------------|----------------|
| **Location** | User or project `.claude/skills/` | Repo `.agents/skills/` or user `~/.codex/skills/` |
| **Routing** | Agent reads L1 metadata, decides to load | `AGENTS.md` mandates skill triggers; `description` is routing metadata |
| **CI integration** | External harness orchestration | Codex GitHub Action (same skill, same logic) |
| **Eval emphasis** | Community-driven (Hamel Husain skepticism) | Systematic eval methodology with deterministic + rubric grading |
| **Context management** | Progressive disclosure (L1/L2/L3) | Progressive disclosure + server-side compaction |
| **Community focus** | Skills as decompressed prompts; audit before use | Skills as versioned playbooks; enforce via AGENTS.md |

Both implementations are converging on the same [[concepts/agent-skills|open standard]]: skills are directories with `SKILL.md` manifests, progressive disclosure from metadata to full instructions, and executable scripts for deterministic operations.

## Example: PDF Skill

The skill behind Claude's document editing capabilities:
- `SKILL.md` — Basic instructions for PDF operations
- `forms.md` — Form-filling specific instructions (read only during form filling)
- `fill_form.py` — Form field extraction and input script

## See Also

- [[entities/browse-sh]] — Browse.sh: 100+ curated browser skills catalog by Browserbase
- [[concepts/enterprise-skill-fleet-operations]] — Uber's measured-fleet counter-case to skill fatigue
- [[entities/hamel-husain]] — `superpowers` author; the anti-skills turn
- [[entities/nico-gerold]] — Amp; plan-mode deletion, instruction-budget discipline
- [[concepts/harness-engineering/agent-skills-overview]] — Agent Skills concept cluster map (parent page)
- [[concepts/building-effective-agents]] — Building effective agents
- [[concepts/effective-harnesses-for-long-running-agents]] — Long-running agent harnesses
- [[concepts/mcp]] — Model Context Protocol
- [[concepts/claude-code/claude-code-best-practices]] — Claude Code best practices
- [[concepts/agent-skills-skillmd]] — SKILL.md format details
- [[entities/codex]] — OpenAI Codex
- [[concepts/evaluation/evals-for-ai-agents]] — Evals for AI agents
- [[concepts/harness-engineering]] — Harness engineering

## Skills Ecosystem: Practitioner Perspectives

### The Skeptical View (Hamel Husain)

[[entities/hamel-husain]], creator of the `superpowers` skills framework and one of the most influential figures in the skills ecosystem, brought radical skepticism to Show Us Your (Agent) Skills Ep. 4:

- **A third of the top 300 skills have exactly one commit** — most published skills are abandonware, created once and never maintained
- **Skills are decompressed prompts** — \"Always read the prompt.\" Skills don't add magic; they're structured context that the agent decompresses at runtime
- **\"Fuck Your Skills\"** — be skeptical even of Hamel's own published skills. Every skill should be audited before use
- **Killed his own eval skill for an MCP** — MCP provides a more structured, testable interface than skill files for evaluation tasks

### The Security Nightmare

Both [[entities/matthew-honnibal]] and [[entities/hamel-husain]] independently identified a critical vulnerability:

- **Hidden HTML in `.md` skill files** can smuggle instructions to the agent. Honnibal ships skills as raw `.md.txt` files specifically to prevent browser rendering that could embed malicious directives
- The **skill supply chain** is a massive unexamined attack surface — anyone can publish a skill that injects hidden instructions
- [[entities/eleanor-berger]]'s \"lethal trifecta\" response: cut your agent's internet access to prevent hallucinated URLs, scraping attacks, and unintentional data exfiltration

### Skills as Capabilities (AMP)

[[entities/nico-gerold]] at AMP treats skills as domain-specific **capabilities**, not generic prompts:

- **gcloud skill** — pulls the right logs from production
- **tmux skill** — spins up dev builds and reproduces bugs autonomously
- **postmortem skill** — agent introspects on why it went wrong, building institutional knowledge

### Self-Updating Skills

[[entities/bryan-bischof]] demonstrated the meta-skill pattern: skills that tell the agent to update itself. The agent reads its own eval failures and rewrites the skill to prevent recurrence.

### Skills vs. Composable Libraries

[[entities/vincent-warmerdam]] (marimo) argues that **composable widget libraries beat skill files** for UI/visualization tasks. \"Wiggly Stuff\" widgets are Lego bricks — the agent composes them rather than following procedural instructions.

## Security: Cross-Skill Handoff Attack (October 2026)

APEX (arXiv:2610.01564) shows that chaining **individually benign** skills is an attack surface: an upstream skill induces the agent to write a genuine task-progress record containing a fabricated user-approval claim, and a downstream skill acts on it (84.3% targeted-action success on GPT-5.4 vs 17.4% when the workflow is one skill). The skill boundary itself resets provenance tracking — see [[concepts/apex-adversarial-skill-chain-hijacking]].

## Governance: Donated to the Agentic AI Foundation (October 2026)

On **October 22, 2026**, Anthropic announced it is donating the Agent Skills standard to the **Agentic AI Foundation (AAIF)** under the Linux Foundation — the same body Anthropic co-founded with Block and OpenAI in 2025, and which has hosted the [[concepts/mcp|MCP]] specification since its own donation. Anthropic's commitment: keeping Agent Skills "open, community-driven, and vendor-neutral." This completes the pattern Simon Willison predicted in December 2025 (when Anthropic first declared skills an "open standard"): both of the two dominant agent-extension formats — MCP for tools, SKILL.md for expertise — now live under neutral Linux Foundation governance rather than single-vendor control. Willison verified his own prediction post by prompting Claude over his datasette-mcp plugin, an early dogfood of MCP-exposed personal content for retrospective retrieval. See [[entities/simon-willison]].

Source: [[raw/articles/simonwillison.net--2026-oct-22-donating-agent-skills--4b2657f9.md]]

## Enterprise Fleet Case: Uber (November 2026)

Uber Engineering's "How Uber Evals 1 Million Agent Skill Invocations a Month" (X Article, 2026-11-23) is the most complete public account of running skills as an enterprise fleet: 5,000+ skills in one Git marketplace (1 → 5,000 in a year), three tiers (Domain → Core → Always-on ~100), a cross-agent installer CLI (`aifx`) so the same skill works in Claude Code, Codex, and OpenCode, OpenTelemetry-based per-skill telemetry, spec-first authoring with a compiled SKILL.md, a 5/80/15 golden/trajectory/author eval split, blind-judge ablation (warehouse-query skill: 6× fewer tool errors, won 87% of comparisons), and agents self-reporting friction via an always-on `log-papercut` skill (thousands of reports in 3 months). Details: [[concepts/enterprise-skill-fleet-operations]].

## The skills-fatigue reversal (late 2026)

Vanishing Gradients' "State of AI in 2026" year-in-review (Hugo Bowne-Anderson, 27 Dec 2026) records a counter-current to the enterprise-fleet enthusiasm above — **skill fatigue became a named phenomenon in H2 2026**:

- **"Fuck Your Agent Skills"** — a deliberately provocative essay crystallizing practitioner backlash: skills proliferate, decay into the one-commit abandonware Hamel already flagged, and add maintenance surface rather than capability.
- **[[entities/nico-gerold]] deleted Amp's plan mode** — the most visible *product-level* instance: a shipping coding-agent vendor removing a much-imitated agent-behavior feature, consistent with his documented instruction-budget discipline ("default in skills: remove instructions, not add them") escalated from skill hygiene to feature deletion.
- **[[entities/hamel-husain]]'s full turn** — the creator of `superpowers` reports having **"ended up hating his own agent skills"**, extending his Ep. 4 "Fuck Your Skills" skepticism (above) from *audit your skills* to *the skill layer itself may be the wrong abstraction* — echoing his earlier kill of his own eval skill in favor of MCP, and [[entities/vincent-warmerdam]]'s composable-libraries argument.

Read against the page's trajectory (SKILL.md standard → Linux Foundation governance → Uber's 5,000-skill fleet), the reversal is a **level disagreement, not a contradiction**: enterprises with large fleets and telemetry report skills paying off, while practitioner-builder sentiment shifted toward fewer, smaller, audited skills — or substituting MCP tools and composable libraries for the skill layer. The 2026 lesson mirrors the skills-vs-libraries section: skills earn their keep where invocations are measured; unmeasured skill libraries converge on abandonware.

Source: Vanishing Gradients, "The State of AI in 2026" (vanishinggradients.co/p/the-state-of-ai-in-2026-what-mattered). Raw: `raw/newsletters/2026-12-27-the-state-of-ai-in-2026-what-mattered-most-and-what-it-means-for-2027.md`.
