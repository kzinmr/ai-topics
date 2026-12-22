---
title: Bryan Bischof
type: entity
handle: "@BEBischof"
created: 2026-04-10
updated: 2026-12-22
tags:
  - person
  - x-account
  - model
  - data-science
  - infrastructure
  - company
  - ai-agents
  - youtube
sources:
  - transcripts/2026-05-15_vanishing-gradients_show-us-your-agent-skills-ep2.md
  - raw/articles/2026-11-14_github_theoryventures-subtext-skills.md
  - raw/articles/2026-12-07_rip-grep.com_rip-grep-index.md
---


# Bryan Bischof (@BEBischof)

| | |
|---|---|
| **X** | [@BEBischof](https://x.com/BEBischof) |
| **Blog** | [rip-grep.com](https://www.rip-grep.com) |
| **GitHub** | [brian-bischof](https://github.com/brian-bischof) |
| **Role** | Head of AI at Theory Ventures; formerly Head of AI at Hex |
| **Known for** | Building Magic (Hex's AI analytics copilot), R.I.P. grep (dead tech index), data science education, "Failure Is A Funnel" |
| **Bio** | Former Head of AI at Hex where he led the team building Magic, the data science and analytics copilot. Previously built the data teams at Weights & Biases, started the data team at Blue Bottle Coffee, led projects at Stitch Fix. Co-author of *Building Production Recommendation Systems* with O'Reilly. PhD in pure mathematics from Kansas State University. Currently Head of AI at Theory Ventures, an early-stage VC fund. |

## Overview

Bryan Bischof is one of the most pragmatic voices at the intersection of data science, AI engineering, and venture capital. His career spans the full breadth of the modern data stack: he started the data team at Blue Bottle Coffee, led analytics projects at Stitch Fix, built the data teams at Weights & Biases, and most recently served as Head of AI at Hex, where he led the development of Magic — an AI-powered copilot for data science and analytics.

Bischof's background in pure mathematics (PhD from Kansas State University) gives him a rigorous analytical approach that he applies consistently to AI engineering problems. Unlike many AI thought leaders who focus on theoretical capabilities, Bischof emphasizes **production readiness**, **evaluation frameworks**, and **the gap between demo and deployment**. His public writing is characterized by a willingness to name failures, quantify results, and resist hype.

At Theory Ventures, Bischof leads AI-focused investments and research. He has published the **R.I.P. grep** project — a tongue-in-cheek but genuinely useful platform for tracking declarations of technological death ("RAG is dead," "Prompt engineering is dead," "SaaS is dead"). The project is both a satire of the tech industry's cyclical hype and a real data source for understanding technology adoption patterns.

His Data Council 2025 talk, "Failure Is A Funnel," crystallizes his core philosophy: building reliable AI systems requires systematically cataloging failure modes, measuring where agents break down, and treating evaluation as a continuous engineering discipline rather than a one-time benchmark exercise.

## Show Us Your (Agent) Skills Episode 2 (2026-05-15)

Bryan appeared on Episode 2 of *Show Us Your (Agent) Skills* alongside his Theory Ventures colleague [[entities/tomasz-tunguz]], as well as [[entities/hilary-mason]] and [[entities/eric-ma]]. His segment (approximately 1:20:16 to 1:47:15, with a return at 2:14:18 for live BBplot Eval) was the third demo of the episode and focused on **BBplot**, a grammar of graphics for agents.

### BBplot: A Grammar of Graphics for the Agent Era

Bryan debuted BBplot publicly for the first time on the show. The core insight: existing charting libraries (matplotlib, ggplot) are designed for human programmers, but agents need different primitives.

> "What if all the charts you want to make you were making through human-agent conversation? What would the stack of fundamental ideas from grammar of graphics look like in the agent era?"

**Key design principles from his BBplot Manifesto:**

1. **Package context with the content**: Every chart output includes the data, config, and scene graph alongside the rendered image. "You are providing lots of context about what you want built. You either often lose that context or you package it as a separate thing that kind of gets lost or forgotten. What if you just force it to be in the same place?"

2. **Ambiguity yields variance — always generate 3 variations**: Drawing from Midjourney's four-image pattern, Bryan argued that single-pass generation locks into one interpretation of ambiguous specs. Generating multiple variations surfaces the ambiguity and gives the human real choice. "I'm top K. K does not need to equal one. Like, you're allowed to let K equal five."

3. **Scene graph for layout-aware charting**: Every chart emits a scene graph — a structured description of what's on the chart, where, and how elements relate. This solves the classic agent problem of overlapping elements ("don't make the legend overlap the data"). "Agents really struggle to understand those kind of things. Even VLMs struggle to do image understanding in a way that can easily defrag where the legend position is. This helps."

4. **Every feature must be demonstrated in the gallery**: Since BBplot's primary consumers are agents (not humans), documentation means demonstrated examples. Every feature requires a gallery entry with both the spec and the rendered image. Agents learn by example.

5. **The DSL should be optimized for agents**: "As a human, I don't actually know what agents want... If someone tells you 'I know what agents want,' you should be immediately suspicious."

### BBplot Eval: Eval-Driven Feature Development

The companion project, **BBplot Eval**, is a separate repository designed to prevent agents from "cheating":

- **Separate repo, pinned version**: The eval agent cannot look at BBplot's source code — only the documented gallery examples
- **Eval cards**: Each target chart is an "eval card" with prompts, failure funnels, and predictions on how the agent could screw up
- **Feature requests from eval failures, not human wishlists**: "The feature requests are not allowed to mention specific evals. But everything that is built in BBplot is not generated by me, a human. It is generated by failures at the evals."
- **Builder agent workflow**: BBplot Eval's builder agent tries to pass evals → fails → writes failure report → BBplot's builder agent implements the fix → version released → ratchet (never regress)
- **"The goal is not to score high on the benchmark. The goal is to generate information about gaps."**

### Self-Updating Skills

Bryan revealed a meta-skill pattern where agents update their own skills:

> "I have a workflow built... multiple workflows actually. And these are things that have been written by the agent because I've complained. I said, 'No, you screwed up again. Make yourself a note' and then I review the note."

This creates a self-improving loop: agent fails → writes workflow/skill note → human reviews → agent improves. He also noted the trap of agents over-indexing on specifics when writing workflows — they must be prompted to generalize ("literally pull out file names from the current workflow").

### Live BBplot Eval Demo

During Tomasz Tunguz's segment, Bryan ran a live BBplot Eval against a new chart (Robert De Niro's Rotten Tomatoes scores by age). The agent:

1. Received the reference image and attempted to recreate it with BBplot
2. Self-evaluated: "no shaded backgrounds, no curved arrow annotations, the hand-drawn aesthetic, and the label crowding" — detected via Scene Graph warnings
3. Found a gallery example with shaded regions and iterated
4. The first attempt was not promoted because evaluation criteria weren't satisfied — demonstrating the ratchet

### Tool Preferences and Challenges

Bryan shared his development setup: Cursor as primary IDE (tried Codex but abandoned it — "incapable of using a local file system and constantly breaks with image rendering"), Opus as daily driver, and a local DuckDB instance publishing all eval traces for analysis.

## Core Ideas

### "Failure Is A Funnel" — Systematic Evaluation of AI Agents

Bischof's central framework for evaluating AI agents is that **failure should be treated as a funnel**, not a binary. Every agent interaction can be traced through a series of checkpoints:

1. **Intent recognition** — Did the agent understand what the user wanted?
2. **Tool selection** — Did it pick the right tool for the job?
3. **Execution** — Did it use the tool correctly?
4. **Output quality** — Was the result accurate and useful?
5. **Recovery** — When things went wrong, did the agent recover gracefully?

> "You can't understand an agent's theory of mind. All you can really do is see what answer it gives and maybe read 80 billion traces, because that's the one reality of these agents."

This funnel approach transforms vague "is this agent good?" questions into measurable engineering problems. At Theory Ventures, Bischof built evaluation harnesses that run hundreds of agent interactions against curated datasets, tracking performance at each stage of the funnel.

### R.I.P. grep — Tracking Technology Death Claims

R.I.P. grep (hosted at rip-grep.com) is Bischof's satirical-yet-serious project for cataloging declarations that a technology, pattern, or paradigm has "died." The site indexes claims like:

- "RAG is dead" — tracked across multiple iterations (it's died at least 12 times)
- "Prompt engineering is dead"
- "Evals are dead"
- "Grep is dead" (hence the name)
- "SaaS is dead"

The project's insight is that **declaration of death is itself a signal**. When a technology is declared dead but continues to be widely used, it suggests the declaration is premature or ideological rather than empirical. R.I.P. grep provides a data-driven counterpoint to hype cycles.

> "Every cycle leaves behind an elephant graveyard of abandoned ideas. If you want to understand what matters, study what people say is dead."

**Recent activity (2026-12-07):** Bischof re-recommended rip-grep.com in a reply (to @tadasayy), surfacing the site's core mechanic — real X/Twitter post volume (since 2023) for "X is dead" claims across AI buzzwords, with a log-scale toggle to compare the relative magnitude of competing death claims. Raw: `raw/articles/2026-12-07_rip-grep.com_rip-grep-index.md`.

### AI Engineering as Production Engineering

Throughout his career, Bischof has consistently emphasized that **AI engineering is engineering first**. This means:

- **Reproducibility** — Every experiment should be trackable and repeatable
- **Evaluation** — Benchmarks should measure real-world performance, not toy problems
- **Monitoring** — Production systems need observability, not just deployment
- **Iterative improvement** — Quality improves through systematic measurement and feedback, not through hoping for better models

His work at Hex exemplified this approach. Magic wasn't just a chatbot slapped onto a BI tool — it was a carefully engineered system that understood data schemas, query patterns, and user workflows. Bischof's team built evaluation suites that tested Magic against real customer queries, tracked accuracy over time, and identified failure patterns for targeted improvement.

### The Data-to-AI Pipeline

Bischof's experience across the data stack gives him a unique perspective on the AI pipeline:

1. **Data collection and cleaning** — The foundation that most AI projects skip
2. **Feature engineering** — Transforming raw data into model inputs
3. **Model selection and training** — Choosing the right approach for the problem
4. **Evaluation and monitoring** — Measuring performance in production
5. **Iteration and improvement** — Using feedback to refine the system

He argues that most failures in AI engineering occur at steps 1–2, not step 3. Teams rush to build models on poor-quality data, then blame the models when they fail.

## Key Work

### Magic at Hex
The AI-powered data analytics copilot that Bischof led at Hex. Key features:
- Natural language query generation
- Automated data visualization suggestions
- Code generation for Python/R analysis
- Integration with existing BI workflows
- Evaluation framework tracking accuracy across thousands of real customer queries

### R.I.P. grep
A platform for tracking declarations of technological death. The site indexes claims from X, blogs, and articles, categorizing them by technology, date, and context. It serves as both a satire of tech hype and a genuine research tool for understanding technology adoption cycles.

### Building Production Recommendation Systems (O'Reilly)
Co-authored book covering the end-to-end process of building recommendation systems for production, including:
- Data collection and preprocessing
- Algorithm selection (collaborative filtering, content-based, hybrid approaches)
- Evaluation methodologies
- Deployment and monitoring
- A/B testing and iteration

### Data Science Education
Bischof teaches Data Science and Analytics in the graduate program at Rutgers University. His courses cover:
- Machine learning fundamentals
- Statistical modeling
- Data engineering
- Real-world project experience

### "Failure Is A Funnel" (Data Council 2025)
A talk presenting his framework for systematic AI agent evaluation. The talk covers:
- How to measure failure modes at each stage of an agent pipeline
- Building evaluation suites that reflect real-world usage
- Using failure data to improve agent design and training
- The importance of continuous monitoring in production

## Blog / Recent Posts

- **R.I.P. grep** (rip-grep.com) — Ongoing project tracking technology death claims. Features data visualizations showing how often various technologies are declared "dead" over time. Satirical tone but genuine analytical value.
- **The Hunt for a Trustworthy Data Agent** (Theory Ventures blog) — Detailed account of running an AI hackathon to evaluate data-focused agents. Covers evaluation methodology, failure patterns, and lessons learned about what makes an agent reliable vs. unreliable.
- **America's Next Top Modeler: A Hackathon Built for AI Engineering** (Theory Ventures video series) — Documentation of building an evaluation-focused hackathon for AI agents. Emphasizes that "evaluation should drive agent design, not vice versa."
- **Still Riding the Sugar High: Celebrating the Winners of the Great Business Bake Off** (Theory Ventures, Dec 17, 2026, co-authored with Mischa Lamoureux) — Reflections on Theory's *second* annual AI-agent hackathon (SF, Dec 11, 2026). Where 2025's "America's Next Top Modeler" asked whether an agent could *answer* questions about a business, the 2026 "Great Business Bake Off" asked whether it could *run* one: 193 solo players each inherited a simulated bakery whose history lived in **MotherDuck**; agents queried it (many via MCP) and made decisions on a live clock, most-profitable-wins. First and second place finished **$6.14 apart**. Winners: Harry Xie ("Unlimited Token", multi-agent read-only-team architecture, orchestrated with T3 Code), Kamayani Rai ("The Serverless Scones", instruction-file + decision-log, MCP-to-MotherDuck), Surya Pugazhenthi ("Big Back Bakery", poker-game framing, single lean MCP server). Common lesson: all three handed data work to agents but kept the judgment calls. Sponsors/partners: OpenAI ($10k credits), NVIDIA (RTX 5090), MotherDuck, Sail, LanceDB; speakers Rachita Jain & Suddu Seshadri; guest judges Shreya Shankar & Hamel Husain. A technical deep-dive on building the simulation is slated for January. Raw: `raw/articles/2026-12-18_theoryvc_still-riding-the-sugar-high-great-business-bake-off.md`.
- **Evaluating The Evaluators** (Theory Ventures) — Meta-analysis of evaluation methodologies for AI agents. Argues that the evaluation framework itself needs to be evaluated for bias, coverage, and reliability.
- **The Gordian Knot of Inventory Management** (Theory Ventures) — Case study of AI applied to supply chain and inventory problems. Demonstrates the gap between AI promise and production reality in complex, real-world domains.
- **Sell Coffee and Jeans, Not Picks and Shovels** (Theory Ventures) — Investment thesis arguing that the best AI opportunities are in applied verticals, not infrastructure tools.
- **subtext-skills** (Nov 2026, [TheoryVentures/subtext-skills](https://github.com/TheoryVentures/subtext-skills)) — Previewed by Bischof on X: agent skills for **subtext documents**, prose structured sentence-by-sentence where each sentence carries author-supplied clarifications (undefined acronyms, ambiguous references, vague dates, missing context) in a self-describing columnar JSON (`contextdoc/columnar-v1`). Two skills: `subtext-annotate` (converts raw text, then *interviews you* with batched clarifying questions and attaches answers to the sentences they clarify) and `subtext-read` (renders a `.subtext.json` with clarifications woven in at the point of confusion, plus a list of open questions). Ships as Agent Skills (SKILL.md + YAML frontmatter) for Claude Desktop/Code, Cursor, and any compatible client; MIT-licensed. Raw: `raw/articles/2026-11-14_github_theoryventures-subtext-skills.md`.

## Podcast

- **Bischof & Husain podcast** (launched Dec 2026) — Bischof co-started a podcast with [[entities/hamel-husain]] covering AI evaluation and tooling topics. **Episode 1**: "How to Use AI Benchmarks to Choose a Model" ft. **Florian Brand** — on the limits and proper use of AI benchmarks for model selection. Promoted by Bischof on X (Dec 17, 2026) as a recommended starting point. [YouTube](https://youtu.be/U_lvjXwg19g).

## Related Concepts

- [[concepts/llm-patterns-eugene-yan]] — Co-author of the O'Reilly Applied LLMs Guide (What We Learned from a Year of Building with LLMs)
- [[entities/eugene-yan]] — Lead author of the Applied LLMs Guide

### Related People
- **[[entities/charles-frye]]** — Former Weights & Biases colleague; both advocate for practical ML engineering education over hype
- **[[entities/will-mcgugan]]** — Fellow Weights & Biases community figure; both interested in developer experience and tooling
- **Weights & Biases** — Where Bischof built the data teams; central to modern ML experiment tracking
- **Hex** — Where Bischof led AI engineering for analytics; pioneer in combining BI with AI
- **Theory Ventures** — Current employer; early-stage VC fund focused on thesis-driven investments in emerging technologies
- **Sergey Karayev** — Fellow Weights & Biases alum; co-creator of Full Stack Deep Learning course
- **Rutgers University** — Where Bischof teaches Data Science and Analytics in the graduate program

## X Activity Themes

- **AI engineering best practices** — Practical advice for building, evaluating, and deploying AI systems in production
- **R.I.P. grep updates** — New death declarations, data visualizations, and commentary on technology hype cycles
- **Evaluation methodology** — Frameworks for measuring AI agent performance, building test suites, and tracking failure modes
- **Venture capital insights** — Analysis of AI startup landscape, investment trends, and what makes AI companies successful
- **Data science education** — Commentary on teaching data science, curriculum design, and the skills gap in the industry
- **Production AI war stories** — Real-world examples of AI systems that failed, why they failed, and what was learned
- **Hype vs. reality** — Consistent theme of pushing back against overblown AI claims and advocating for empirical evaluation
