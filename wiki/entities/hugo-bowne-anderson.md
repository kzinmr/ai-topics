---
title: "Hugo Bowne-Anderson"
type: entity
aliases: [hugobowne, Hugo Bowne Anderson]
status: complete
created: 2026-04-14
updated: 2026-12-31
depth_tracking: {'current': 'L3', 'target': 'L3', 'last_reviewed': datetime.date(2026, 7, 25), 'notes': "Added Privacy Engineering + Agent Harness Engineering + Production AI Agents: Maven Assistant sections from 2026 content"}
tags:
  - person
  - harness-engineering
  - data-science
  - mlops
  - evaluation
  - workflow
  - education
  - privacy
  - blogger
sources:
  - raw/articles/2026-05-04_15-privacy-questions-ai-builder.md
  - raw/articles/2026-05-27_hugobowne_the-agentic-software-factory.md
  - raw/articles/2026-03-31_hugobowne_top-questions-about-ai-assisted-software.md
  - https://open-racer-a67.notion.site/The-agent-harness-reading-list-35e14bb7e4a2805d881ae261573ff76f
  - raw/newsletters/2026-07-25-four-months-inside-a-production-ai-agent-what-real-users-changed.md
  - raw/newsletters/2026-07-28-how-to-build-an-effective-agent-harness.md
  - raw/newsletters/2026-08-03-if-developers-build-on-chinese-open-weight-models-who-leads-ai.md
  - raw/articles/hugobowne.substack.com--p-the-rise-of-the-ai-scientist--de93df34.md
  - raw/articles/2026-12-09_hugobowne_we-built-the-smallest-possible-multiplayer-ai-organisation.md
  - raw/articles/2026-12-31_hugobowne_2027-the-year-of-multiplayer-ai--1f7c005b.md
  - raw/newsletters/2026-12-18-we-gave-27-people-and-23-ai-agents-an-organisation-to-run-body.md
---


# Hugo Bowne-Anderson

**Data scientist, educator, podcaster, consultant.** Independent AI & data science educator based in Sydney, Australia. Host of the **Vanishing Gradients** podcast. Former Head of Developer Relations at **Outerbounds** (Metaflow) and Head of Marketing & Data Science Evangelism at **Coiled**. Early employee at **DataCamp** (30+ courses, 6M+ learners).

| Field | Value |
|---|---|
| Handle | [@hugobowne](https://twitter.com/hugobowne) |
| Blog | https://hugobowne.github.io/ |
| Podcast | [Vanishing Gradients](https://hugobowne.substack.com/) (Substack) |
| Medium | https://medium.com/@hugobowne |
| GitHub | [@hugobowne](https://github.com/hugobowne) |
| LinkedIn | 25,927 followers |
| Location | Sydney, Australia |
| Background | Mathematics, physics, biology (Max Planck Institute, Yale) |

---

## Core Philosophy

### "Evaluation is the engine, not the afterthought"

Hugo's central thesis across all his work is that **AI systems require a fundamentally different development paradigm** than traditional software. His philosophy can be summarized in three pillars:

1. **Evaluation-Driven Development**: *"Every AI system feature is an experiment — you just might not be measuring it yet."* The eval harness is not a post-build validation step but the "operating system for iteration."
2. **Structured Automation over Prompt-and-Pray**: *"Generate once, run reliably forever."* Business logic must be decoupled from conversational AI to achieve production-grade reliability.
3. **Human-Centered AI**: AI should be designed to *"increase prosperity and human well-being rather than destroy it"* — a civilizational technology requiring careful governance and human-centric tooling.

> *"We have been sold a story of complexity. We can escape this by relentlessly focusing on the problem at hand, reducing costs by orders of magnitude in software, data, and AI."*
> — via Michael Kennedy on Vanishing Gradients Ep. 64

### The POC Purgatory Problem

Hugo identifies a critical failure mode in enterprise AI adoption: teams build flashy LLM demos that never reach production due to **nondeterminism**, **lack of structured validation**, and **coordination tax** across technical and non-technical stakeholders.

> *"In AI systems, evaluation and monitoring don't come last — they drive the build process from day one."*
> — "Escaping POC Purgatory" (O'Reilly, Apr 2025)

His proposed solution is a shift from **vibe-based development** to **measurement-driven iteration**:
1. Start with ~50 manually written queries per use case
2. Use LLMs to bootstrap synthetic data based on user personas
3. Implement logging/tracing for all prompts and responses
4. Bring SMEs into the loop to label outputs as helpful/not helpful with reasoning
5. Build an automated eval harness with precision, recall, semantic similarity, cost, and latency metrics
6. Use rejection analysis to iteratively fix chunking, retrieval, prompts, and model choice

---

## Career Timeline

| Period | Role | Organization | Key Work |
|---|---|---|---|
| Pre-2013 | Research (math, physics, biology) | Max Planck Institute (Dresden), Yale University | Basic scientific research |
| ~2013–2020 | Early employee, educator | DataCamp | Built 30+ courses, reached 6M+ learners worldwide |
| ~2020–2022 | Head of Marketing & DS Evangelism | Coiled | SaaS for scalable data science (Dask-based); created DataFramed podcast |
| 2022–2024 | Head of Developer Relations | Outerbounds (Metaflow) | OSS ML infrastructure; Vanishing Gradients podcast launched |
| Jul 2024–present | Independent consultant & educator | Freelance | Vanishing Gradients, Maven course, O'Reilly articles, workshops |

---

## Key Contributions

### Vanishing Gradients Podcast

Independent podcast focused on **practical AI building**. Notable guests include:

| Episode | Guest | Topic |
|---|---|---|
| SUAYS Ep. 1 | Wes McKinney, Jeremiah Lowin, Randy Olson | "The Agentic Software Factory" — verification, personal software, agent skills |
| — (Sep 4, 2026) | Hamel Husain | "The Rise of the AI Scientist — How to Build AI People Can Verify": eval difficulty as a *product smell* ("if you feel that a product is hard to eval … it's a strong smell that your product isn't good"); verifiable-by-design AI products (expose metric definitions, provenance, queries); AI as driver of *more* data-science value via noisy black-box systems; "Forget evals. Inspect ten traces."; 5,000-dimension trace analysis; the emerging "AI scientist" role — hypothesis, experiments, failure inspection. [[raw/articles/hugobowne.substack.com--p-the-rise-of-the-ai-scientist--de93df34.md]] |
| 73 | Sebastian Raschka | "If Developers Build on Chinese Open-Weight Models, Who Leads AI?" — Kimi K3 architecture (Delta Attention/MoE), harness-dependent model behavior, routing, DeltaNet/Mamba trend, 25-company open letter (Aug 3, 2026) |
| 72 | Bryan Bischof | "Why Agents Solve the Wrong Problem (and What Data Scientists Do Instead)" |
| 71 | Samuel Colvin (Pydantic) | "Durable Agents — How to Build AI Systems That Survive a Crash" |
| 70 | Eric J. Ma (Moderna) | "1,400 Production AI Deployments" |
| 69 | Wes McKinney (pandas) + others | "Python is Dead. Long Live Python!" |
| 68 | Doug Turnbull + John Berryman | "A Builder's Guide to Agentic Search & Retrieval" |
| 67 | Eleanor Berger + Isaac Flath | "Saving Hundreds of Hours with AI Agents That Learn" |
| 66 | Eric J. Ma | "The Agent Paradox — Why Moderna's Most Productive AI Systems Aren't Agents" |
| 65 | Jeff Huber | "The Rise of Agentic Search" |
| 64 | Michael Kennedy (Talk Python) | "Data Science Meets Agentic AI" |
| 63 | Ravin Kumar (Google DeepMind) | "Why Gemini 3 Will Change How You Build AI Agents" |
| 50 | Hamel Husain | "A Field Guide to Rapidly Improving AI Products" |
| 49 | Akshay Agrawal (Marimo) | "Why Data and AI Still Break at Scale" |

The podcast consistently connects **theoretical research** with **production practice**, focusing on what builders need to know *right now* and what's coming next.

### O'Reilly Radar Articles

| Title | Co-author | Date | Key Thesis |
|---|---|---|---|
| How to Build a General-Purpose AI Agent in 131 Lines of Python | — | Mar 2026 | Coding agents are general-purpose "computer-using" agents |
| How Human-Centered AI Actually Gets Built | Duncan Gilchrist | Jul 2025 | AI as civilizational technology; Fei-Fei Li interview |
| What Comes After the LLM: Human-Centered AI, Spatial Intelligence | Duncan Gilchrist | Jun 2025 | Beyond scaling laws; spatial intelligence |
| Escaping POC Purgatory: Evaluation-Driven Development | Stefan Krawczyk | Apr 2025 | Eval-first methodology for LLM systems |
| Beyond Prompt-and-Pray | Alan Nichol | Jan 2025 | Structured automation over runtime agent improvisation |
| ChatGPT, Author of The Quixote | — | Mar 2024 | Creative/exploratory AI applications |
| What Is Causal Inference? | Mike Loukides | Jan 2022 | Causal reasoning fundamentals |
| Hand Labeling Considered Harmful | Shayan Mohanty | Jun 2021 | Alternatives to manual data labeling |

### Workshops & Education

- **Maven Course**: Teaches "Building AI Applications" with Stefan Krawczyk
- **Live Workshops**: Multimodal AI pipelines, agents, retrieval systems (via Vanishing Gradients)
- **DataCamp Legacy**: 30+ courses reaching 6M+ learners
- **Conference Teaching**: SciPy, PyCon, ODSC, Yale, Cold Spring Harbor Laboratory

### Open Source Projects (GitHub)

| Repository | Stars | Description |
|---|---|---|
| [deep-learning-from-scratch-pytorch](https://github.com/hugobowne/deep-learning-from-scratch-pytorch) | 121 | Deep Learning from Scratch with PyTorch |
| [building-with-ai](https://github.com/hugobowne/building-with-ai) | 91 | Practical AI building resources |
| [build-your-own-deep-research-agent](https://github.com/hugobowne/build-your-own-deep-research-agent) | 64 | Deep research agent implementation |
| [AI-for-SWEs](https://github.com/hugobowne/AI-for-SWEs) | 44 | AI for Software Engineers workshop materials |
| [genai-first-principles](https://github.com/hugobowne/genai-first-principles) | 31 | Building generative AI from first principles |
| [build-your-own-ai-assistant](https://github.com/hugobowne/build-your-own-ai-assistant) | 23 | Companion code for "Building Your Own OpenClaw from Scratch" workshop with Ivan Leo — Pure Python agent with factory pattern, hot reload, hooks, markdown memory, Modal sandbox |

---

## Conceptual Frameworks

### Traditional SDLC vs. AI SDLC

| Aspect | Traditional Software | AI/LLM Software |
|---|---|---|
| Execution | Linear, testable, predictable | Continuous, probabilistic, inherently unstable |
| Versioning | Discrete (1.0 → 1.1) | Continuous; requires constant monitoring |
| Validation | Post-build | Drives design from day one |
| Logic | Deterministic | Nondeterministic + real-world data entropy |

### Prompt-and-Pray vs. Structured Automation

| Aspect | Prompt-and-Pray (Runtime) | Structured Automation (Design-Time) |
|---|---|---|
| Execution | Dynamic, improvisational | Predefined, deterministic |
| Reliability | Variable; degrades with chaining | Consistent, version-controlled |
| Cost | High (tokens, compute, latency) | Optimized (reduced overhead) |
| Security | High risk ("Excessive Agency") | Controlled boundaries |
| Maintenance | Trial-and-error debugging | Standard SWE practices |

### The Eval Harness as Operating System

Hugo's approach to evaluation includes:
- **Automated assessment**: Unit tests, curated datasets, product feedback hooks
- **Domain expertise in the loop**: SMEs validate outputs in both dev and prod
- **Business metric alignment**: Tie micro-level LLM evaluations to macro-level business outcomes
- **Synthetic data bootstrapping**: Use personas to generate test queries before real user traffic
- **Rejection analysis**: Systematically debug failure modes in chunking, retrieval, prompts, and model choice

> *"Evaluation isn't a stage, it's the steering wheel."*

### The "Agent Paradox"

From Episode 66 with Eric J. Ma (Moderna): The most productive AI systems in enterprise settings often **aren't full agents** — they're structured workflows with narrow, well-defined scopes. This connects directly to Hugo's "Beyond Prompt-and-Pray" thesis and Ryan Lopopolo's Harness Engineering concept: **control and reliability trump autonomy**.

---

## Related People

| Person | Connection | Shared Themes |
|---|---|---|
| **Stefan Krawczyk** | Co-author "Escaping POC Purgatory"; Maven course co-instructor | Eval-driven development, AI system reliability |
| **Hamel Husain** | Podcast guest (Ep. 50); wiki entity | Evaluation, error analysis, iterative improvement |
| **Shreya Shankar** | Podcast guest; wiki entity | ML system reliability, production ML |
| **Samuel Colvin (Pydantic)** | Podcast guest (Ep. 71); wiki entity | Durable agents, structured output, AI systems |
| **Wes McKinney (pandas)** | Podcast guest (Ep. 69) | Python ecosystem, data infrastructure |
| **Akshay Agrawal (Marimo)** | Podcast guest (Ep. 49) | Reactive notebooks, reproducible data science |
| **Doug Turnbull** | Podcast guest (Ep. 68); wiki entity | Agentic search, retrieval systems |
| **Bryan Bischof** | Podcast guest (Ep. 72); wiki entity | AI app building, POC purgatory |
| **Alan Nichol** | Co-author "Beyond Prompt-and-Pray" | Structured automation, conversational AI |
| **Duncan Gilchrist** | Co-author on Human-Centered AI articles | AI policy, human-centered design |
| **Ryan Lopopolo** | Indirect: Harness Engineering ↔ Structured Automation | Control vs. autonomy, eval-first |
| **Jeremiah Lowin** | Show Us Your Agent Skills Ep. 1 guest; Prefect founder | Personal software, agent skills, OpenClaw memory |
| **Randy Olson** | Show Us Your Agent Skills Ep. 1 guest; Good Eye Labs | Generator-evaluator pattern, data visualization |
| **Andrej Karpathy** | Wiki entity; "agentic engineering" | Building with AI, education |
| **Ivan Leo** | Co-author "Building Agents That Build Themselves" | Google DeepMind, ex-Manus, self-extending agents |
| **Jeff Huber** | Podcast guest (Ep. 65); co-author harness engineering | Chroma CEO, context engineering |
| **Lance Martin** | Co-author harness engineering article | Anthropic, Reduce/Offload/Isolate playbook |
| **Katharine Jarmul** | Co-author "15 Privacy Questions" | Privacy engineering, *Practical Data Privacy* author |
| **John Berryman** | Podcast guest (Ep. 68) | Agentic search maturity model, Arcturus Labs |

---

## Privacy Engineering for AI (2026)

In May 2026, Hugo co-authored ["15 Privacy Questions Every AI Builder Is Asking"](https://hugobowne.substack.com/p/15-privacy-questions-every-ai-builder) with **Katharine Jarmul** (author of *Practical Data Privacy*), outlining a comprehensive framework for AI privacy engineering:

- **Privacy is engineering, not just policy** — requires translation of legal/cultural norms into mathematical and architectural implementation
- **System prompts are public** — anything in a system prompt should be treated as if published on a public website
- **Agent harness vulnerability** — all information fed through RAG, memory, and context should be treated as potentially exposed (Q4: "Your harness can be exfiltrated")

### Three-Layer Guardrail Architecture

1. **External Deterministic**: Fast regex/hash filters for PII and copyright blocks
2. **External Algorithmic**: Secondary classifier models (Llama Guard) judging prompt/output safety
3. **Internal Alignment**: RLHF-trained refusal capabilities

### Privacy Observability

Before complex math, builders should focus on:
- Mapping data flows — where sensitive data lives and travels
- Auditing traces — PII in chat logs is the first fix
- Designating privacy champions rather than collective responsibility

### Tools
- **Microsoft Presidio** — Open-source NLP for redacting names, addresses, credit cards
- **Privacy Routing** — API gateway that routes sensitive queries to local open-weight models
- **Federated Learning + Differential Privacy + Homomorphic Encryption** — For keeping raw data localized

## Agent Harness Engineering (2026)

Hugo emerged as a central voice in the agent harness engineering discourse through a series of high-profile collaborations in 2026:

### The Agent Harness Reading List (May 2026)

Curated as a lightning lesson with **Doug Turnbull**, establishing the foundational framing: *"An agent is just an LLM calling tools in a loop. A harness is everything around it: tools, context, hooks, sandboxes, memory, the loop itself. The LLM is the brain and the harness is the body."* The list provides a progressive curriculum from 131-line Python agents to self-extending agents to production harness engineering.

### Key Collaborations

| Article | Collaborator | Core Insight |
|---|---|---|
| [Harness Engineering: Why Agent Context Isn't Enough](https://hugobowne.substack.com/p/harness-engineering-why-agent-context) | **[[entities/jeff-huber|Jeff Huber]]** (Chroma CEO) | Large context windows aren't a silver bullet; code-writing unlocks emergent reasoning; inner vs outer loop of context engineering |
| [AI Agent Harness, 3 Principles for Context Engineering, and the Bitter Lesson Revisited](https://hugobowne.substack.com/p/ai-agent-harness-3-principles-for) | **Lance Martin** (Anthropic) | Manus re-architected 5 times. Anthropic rips out Claude Code's harness as models improve. **The 3 Principles: Reduce, Offload, Isolate** |
| [Building Agents That Build Themselves](https://hugobowne.substack.com/p/building-agents-that-build-themselves) | **Ivan Leo** (Google DeepMind, ex-Manus) | Rebuilds [[entities/pi|Pi]] and [[entities/openclaw|OpenClaw]] ideas in pure Python: agent writes and hot-reloads its own tools, markdown memory compaction, Telegram via FastAPI, Modal sandboxing |
| [Build Your Own Deep Research Agent](https://youtube.com/live/LUfqQgz1-Os) | Ivan Leo | From raw Gemini API call → clarifying questions → plan → subagents running parallel Exa searches → cited report. 10-step build pipeline with phase swapping, deterministic guardrails, dynamic subagent spawning. |
| [How to Build an Effective Agent Harness](https://hugobowne.substack.com/p/how-to-build-an-effective-agent-harness) | O'Reilly Lightning Lesson | Context Complexity × Action Complexity 2D mapping. Based on the "Stop Overengineering Your Agent Harness" thesis. Practical decision framework: what controls the next step, how much context accumulates, which actions are available, what happens on errors. |

### Agentic Search

With **Doug Turnbull** and **John Berryman**, Hugo explored how agentic loops transform search:

- [How To Build Your First Agentic Search Application](https://hugobowne.substack.com/p/how-to-build-your-first-agentic-search): A dumb keyword tool + agentic loop beats traditional search baselines by **15-30% NDCG** on Wayfair WANDS and Amazon ESCI, with no training
- [Episode 68: A Builder's Guide to Agentic Search & Retrieval](https://hugobowne.substack.com/p/episode-68-a-builders-guide-to-agentic): John's 5-level maturity model; why LLM-as-judge isn't the shortcut you think

### The Harness Engineering Philosophy

Hugo's harness engineering work bridges two critical tensions in the field:

1. **Minimal tools, maximum capability** — Following Armin Ronacher's [[entities/pi|Pi]] philosophy: four tools (read/write/edit/bash) are sufficient for general computer use. The agent extends itself when needed.
2. **Context engineering over context dumping** — The Lance Martin interview crystallized the **[[concepts/reduce-offload-isolate|Reduce, Offload, Isolate]]** playbook: strip non-essential context, move computation outside the prompt, isolate sensitive operations
3. **Harness as body, not accessory** — The harness is not optional scaffolding; it's the physical form that lets the LLM brain act in the world

> *"Anthropic rips out Claude Code's harness as models improve"* — Lance Martin on Vanishing Gradients, illustrating the Bitter Lesson in harness design: as models get smarter, harness complexity should decrease, not increase.

### "Forget Agent Skills" Thesis (June 2026)

In a June 2026 article titled **"Forget Agent Skills"**, Hugo challenged the prevailing obsession with agent skills, subagents, autonomous loops, and ralph loops. His core argument: the builders at the top of the game are actually more focused on **verification, memory, review, personal software, and workflow design** than on swarms or autonomous capabilities.

Key upcoming events and lessons from this period:

- **Jun 18, 2026**: "Coding Agents are Dead" with Nicolay Gerold (Amp Code) — explores how coding-agent harnesses are changing as frontier models absorb planning, orchestration, and reasoning patterns into the model itself
- **Jun 19, 2026**: "Show Us Your (Agent) Skills" Ep. 05 with Isaac Flath (Kentro Tech, ex-Answer.AI), John Berryman — practical agent skills from production builders
- **Jun 24, 2026**: "The Science of AI Debugging" with Andrew Ng — applying scientific methodology to agent debugging
- **Jul 8, 2026**: "Agentic Data Science" with Thomas Wiecki (PyMC Labs) — using agents, causal tooling, and Bayesian workflows for better data science decisions

> *"Forget agent skills, forget subagents, forget OpenClaw, forget autoresearch, forget ralph loops, forget your Twitter timeline. What are people at the top of the game actually building with agents, and what does their day-to-day workflow look like?"*
> — "Forget Agent Skills" (June 2026)

This thesis extends Hugo's broader philosophy that **evaluation is the engine, not the afterthought** — the focus should be on building systems that work reliably in production, not on maximizing autonomous capabilities.

## The State of Agentic Data Science (Oct 2026)

On October 5, 2026, Hugo published the full episode **"The State of Agentic Data Science: What to Delegate, How to Verify"** ([raw article](raw/newsletters/2026-10-05-the-state-of-agentic-data-science.md)) featuring **Gaël Varoquaux** (scikit-learn co-creator), **Shipra Arora**, and **Luca Fiaschi** (probabl.ai), with references to **Thomas Wiecki** (PyMC Labs).

This episode is the capstone of a three-part arc on agents in data science that began with the June 2026 "Agentic Data Science" conversation with Wiecki:

1. **What to Delegate**: Which parts of the data science workflow (exploration, feature engineering, model selection, documentation) can be safely handed to AI agents
2. **How to Verify**: The open-source data science community's perspective on building trust in agent-produced analyses

The episode connects to Hugo's broader thesis that **evaluation is the engine, not the afterthought** — the scikit-learn / probabl / PyMC ecosystem brings a verification-first culture to agent adoption in data science.

> *"Full episode: The State of Agentic Data Science, with Gaël Varoquaux, Shipra Arora, and Luca Fiaschi."* — @hugobowne, Oct 5, 2026

## Production AI Agents: Maven Assistant (July 2026)

In July 2026, Hugo hosted **William Horton** from **Maven Clinic** on Vanishing Gradients for a deep dive into four months of operating a production healthcare AI agent — the **Maven Assistant**. The episode ([raw newsletter](raw/newsletters/2026-07-25-four-months-inside-a-production-ai-agent-what-real-users-changed.md)) provided some of the most detailed published insights into real-world production AI agent operation.

### Maven Assistant Rollout & Unexpected Usage

Maven Assistant was deployed to **100% of users** from day one. Weekly conversation volume grew **10x** over four months. However, **50-60% of all conversations were basic health questions** — not the complex provider search and appointment booking flows the team had invested most heavily in. Users treated the agent as a general health triage tool before engaging with the provider system, revealing a fundamental gap between pre-launch assumptions and real-world usage.

### Evaluation & Guardrail Systems

Maven's evaluation infrastructure was one of the most sophisticated documented:
- **1,000+ deterministic tool-use test scenarios** covering core interaction paths
- **LLM-as-judge evaluations** with multiple judge models and cross-validation
- **Synthetic negatives** — deliberately crafted failure cases to test guardrail robustness
- **Manual review** by clinicians for high-stakes outputs

Notable guardrail failures included:
- An **emergency guardrail** that told an ER patient to "go to the ER" — technically correct but bypassing the intended escalation protocol
- **Zendesk content leakage** where the agent pulled knowledge base articles written for support staff (telling users to "open the app") instead of answering their actual questions

These failures were **not detectable from synthetic test data** — only real traffic revealed them.

### Model Switching & Economics

Over the four-month period, Maven **moved from Gemini Flash 2.5 toward OpenAI models** (GPT-5.6, Terra, Fable). Each model change required running the full 1,000+ test suite plus manual clinician review. William Horton's key quote captures the reality:

> *"If anyone says they can swap a model and know with no manual review that it'll be better, they're lying."*

The team also found that **open-weight self-hosting economics are nuanced** — even a smaller self-hosted model requires always-on GPU infrastructure and ongoing engineering attention, often exceeding API costs when engineering labor is factored in.

### Key Architectural Lessons

- **Provider search and appointment booking should be one agent** — separation created friction
- **Model experiments should start before the original model choice hardens** — waiting makes switching more costly
- **Evaluation is the operating system, not the afterthought** — every change is gated by comprehensive testing
- **Production AI agent development is a discovery process** — user behavior cannot be fully predicted pre-launch

This case study directly validates Hugo's broader philosophy: evaluation-driven development, structured automation, and the recognition that production AI systems must be built for discovery and iteration, not for a pre-imagined user.

## The Agentic Organization Without AI Psychosis (Nov 25, 2026)

Source: raw/newsletters/2026-11-25-what-happens-to-the-org-chart-when-agents-do-the-work.md; article body in raw/articles/hugobowne.substack.com--p-what-the-amish-can-teach-us-about--5afbb1b68f99df90.md (Vanishing Gradients, pub_id 2632531, post_id 226449334, free access).

An expansion of Hugo's O'Reilly **Foo Camp** lightning talk ("building agentic organizations") plus a ~10-person off-the-record session he ran afterward. See the YouTube lightning talk and his free Maven Lightning Lesson, *10 Things People Building Agentic Organizations Told Me*.

> **Update (Dec 16, 2026)**: Hugo and [[entities/intellectronica|Ria D'Elfange]] (@intellectronica) co-delivered the **free Maven Lightning Lesson** *"10 Things People Building Agentic Organizations Told Me"* (announced on X, Dec 16). Hugo's framing: rather than the usual vendor essays about "the agentic organization," he interviewed people **living** in one — founders whose companies are run largely by agents, people inside large companies cutting management layers, and research teams that share every agent session — and distilled **the ten things that stuck with him, including what it costs the people involved**. Registering gives live access or the recording. ([Maven page](https://maven.com/p/c4d671/10-things-people-building-agentic-organizations-told-me))

### "AI psychosis" (nonclinical coinage)
Hugo's provocation: the industrial revolution cost workers limbs to machines; when the machine is "a bicycle for the mind, we're all losing our minds." He uses **AI psychosis** in a deliberately nonclinical, evocative sense — the mental toll of directing 6–8 agents on a typical day. He compares running agents to doom-scrolling Instagram ("every run looks like productive work… by 3 a.m. you've got twelve terminals open and you're building your eleventh Kanban board. Doom-scrolling plus up and to the right!").

### Amish barn-raising as an information-routing model
At Foo Camp he used an Amish barn-raising (Clinton, Wisconsin time-lapse) as the coordination metaphor: a **master carpenter + a shared plan for the barn**, each crew owning a part of the frame; when someone leaves a part of the frame, a worker elsewhere **sees the gap, recognizes a job they know, and moves to fill it**. In a company the person with the skills may have no way of seeing another team needs them — the request travels up the management chain. His thesis: **hierarchical organizations are designed entirely around the fact that information flow is a bottleneck**, and a strong frontier model + well-curated context about who is working on what collapses that bottleneck. See [[concepts/ai-organization/ai-org-from-hierarchy-to-intelligence]].

### Three coordination models
1. **Hierarchy** — chain of command (corporations, the military, the mafia).
2. **Flat team** — people coordinate directly with one another (his Foo Camp examples: **Instagram** and **Cursor**).
3. **Core-and-periphery** — a core group of maintainers + occasional contributors (open-source projects; a potluck).

### Org-chart agent placement (4 patterns)
- An agent takes a role **in an existing department alongside a human** (marketing agent beside marketing, product/design agents with their teams).
- **Hub-and-spoke** — Hugo personally worked with 6–8 agents daily, "all the lines in the diagram come back to me."
- **Dotted lines** — agent-to-agent communication that a reporting structure leaves out.
- **PR-triggered background agent** — a pull request itself is the signal for an agent to start work (e.g., a background agent runs a security review on every new PR unprompted).

### Verification-driven development (relativizing spec-driven)
With **Eleanor Berger**, the *Software Factories++* "Factory Life / Micro Managers Anonymous" series: some of the best builders have never written a line of code — they are clear about what they want and careful about checking what comes back, letting the agent work out *how*. They call this **evidence-backed verification**, a core component of **verification-driven development**, and argue **specification-driven development is less important now that models and harnesses are getting far better**. See [[concepts/spec-driven-development]] (contested).

### VIVO: voice in, visuals out (durable personal practice)
Most of Hugo's interaction with agents is **voice in, visuals out** — he talks to agents and uses a **gaming controller** to point/click (so he can work on the treadmill); agents return text and images in an **editable HTML canvas** he edits directly while the agent works on the code behind it. Since Foo Camp he has moved **back from 6–8 parallel agents toward one coordinator agent** that orchestrates the others, so he follows one conversation — "focus of attention."

### Foo Camp session (off-the-record, ~10 people)
Attendees included the head of a major tech company's Americas research lab, a founder running four companies with ~20 agents each, a software-factory founder, a designer building an open-source protocol for personal agents, and a co-creator of core web protocols now working on how agents prove who they act for. Themes Hugo is still mulling:
- **Maximum openness**: one research lead's team already shares *every* agent session (what a colleague asked, tried, and why they changed direction); she proposed taking one willing team fully open to find where boundaries are needed.
- **Agent authority & secrets**: one company defaults to open channels with legal/personnel exceptions; a harder case — someone accidentally put personal material into a shared session and, by the time they tried to retract it, agents had learned from it. In a large org you need to know who an agent acts for, what it can read, and who it can share with. See [[concepts/agent-security-certification]].
- **Bank/Siemens vs. Block bet**: whether an established company can afford to wait (winner too big to buy) or can let others experiment and then hire the team.
- **Junior-career gap under fewer managers**: experienced people find their way to new work; early-career people get isolated when the manager-led connection disappears. The designer is building a personal agent that finds opportunities *on the employee's behalf* — raising "whose interests does the agent represent?"
- **Factory throughput bottleneck**: a software factory that makes code faster than the business can ship is "a factory making tires faster than engines" — people spend time moving piles of tires while engines slow down.
- **"Supreme Court cases all day long"**: the most useful answer Hugo heard — when a decision reaches you, write down the principle so the next person/agent can make it; ideally only the 51–49 calls land on your desk.

### Simon Willison quote (in-talk)
Hugo quoted Simon Willison from Lenny's Podcast (Simon was in the room): using coding agents well takes "every inch of my 25 years of experience as a software engineer," and he can put four agents on four projects in parallel and be "wiped out for the day by 11 a.m." See [[entities/simon-willison]].

### Greg Ceccarelli / SpecStory example
Greg Ceccarelli (ex-CPO at Pluralsight, led data science at GitHub) — his SpecStory team's agents write code faster than the team can review PRs, so they **push straight to main** and keep branches for experiments; a background agent reviews PRs (e.g., security review) without being asked each time. See [[entities/greg-ceccarelli]].

## "Show Us Your Agent Skills" Ep.3 — Verification-Driven Development (Dec 1, 2026)

Part one of the third episode, guests **Matt Honnibal** & **Inés Montani** (Explosion), **Eleanor Berger**
(Agentic Ventures), **Vincent Warmerdam** (marimo). Central question: *how do you know the agent got it
right?* — when to trust deterministic tests, when to use another agent, when a human must look.

- **Matt Honnibal**: agents compress time between steps but make it hard to tell if a prompt change helped
  when tasks/models/platform keep shifting. Practices: code reviews one job at a time, deliberately inject
  bugs to check tests catch them, audit exception handling, write **pre-mortems** for code that works today
  but could break after a reasonable future edit. Suspects training rewards short-term success while
  under-penalizing maintainability. Uses an LLM only for release-note drafts inside an otherwise procedural
  workflow. Since recording, Honnibal/Montani launched **Ellf** (equip coding agents to build/train/eval NLP
  systems on your own data). See [[entities/matthew-honnibal]].
- **Eleanor Berger**: verifies infrastructure by *running the configuration and inspecting what it creates*
  (stronger than checking an exit code). Notes the **intent vs. scope** failure (agent understood the request
  but wrote a novel when she wanted a one-pager). Argues *stopping reading the code agents write* and
  verifying other ways is more profound than stopping writing it. With Hermes, gives a personal agent room to
  create its own skills while keeping it off sensitive work.
- **Vincent Warmerdam**: **marimo pair** — a shared canvas where he and the agent inspect live variables,
  write code, and use the same controls; the agent debugs against the running program while Vincent changes
  inputs. A faster, less capable model keeps him engaged; long waits make him switch tasks.

Links to [[entities/simon-willison]]'s lethal-trifecta and Honnibal's "Looming AI Clownpocalypse". Pairs with
the Nov-25 **verification-driven development** framing above. Raw:
`raw/newsletters/2026-12-01-verification-driven-development-how-do-you-know-your-agent-got-it-right.md`.

## UBIK: The Smallest Possible Multiplayer AI Organisation (Dec 9, 2026)

With **Eleanor Berger** ([[entities/eleanor-berger]]) — Hugo in Sydney, Eleanor in Zurich, ten hours apart — the pair built **UBIK**, an agent-native organisation run by two personal agents plus one shared always-on agent. Motivation: "Ten thousand private AI accounts still leave an organisation stuck in single-player mode when context stays trapped in individual threads," citing Ethan Mollick's *The Organizational AI Gap* ("a company where 10,000 people each have a powerful AI simply has 10,000 private AI accounts. There is no organizational advantage") and John Gall's law (*Systemantics*, 1975): complex working systems evolve from simple working systems — so they started at **N = 2**, the opposite route from large-company retrofits (Block, Ramp, Replit, LangChain, Databricks).

**Architecture** ("How UBIK is wired"): Railway runtime with the always-on agent built on **pi-durable** (durable agent loop that resumes after restart); model currently DeepSeek v4.1 Flash via OpenCode Go, swappable by one config line; Gemini as fast System-1 decision model (speak-in-chat gating, prompt-injection scanning of external pages/PDFs, risk review) plus embeddings for a hybrid BM25+vector search index; GitHub triple duty (app code, permanent Markdown record with YAML frontmatter, GitHub Issues task tracker); Turso for live working state; six ways in (Telegram, web app, GitHub @ubik-bot, MCP, REST, and a Migadu mailbox with allowlist + 1-click-yes gating); writes restricted to five folders (context/, notes/, links/, routines/, artifacts/) with AGENTS.md and deploy config locked. The agent's anatomy is framed as brain/body/senses/reflexes/hands/heartbeat/skin/notebook.

**Principles of agentic organisations** (provisional, as listed in the post):
- **Own your context, rent your intelligence** — when everyone rents the same frontier models, the moat is the organisation's written-down context (echoes Jeff Huber's 12-factor companies; Horowitz & McGuiness on Databricks: "ownership alone is not a moat").
- **Record everything, load little** — full searchable log, only four short context files injected per turn (citing [[concepts/components-of-agent-memory]], Lance Martin).
- **Context is active** — log → extract → promote loop; background "dreaming" passes; a skill curator prunes unpinned skills unused for 100 days.
- **Decisions become artifacts**; **turn individual wins into shared capability** ("One person's breakthrough should become everyone's baseline" — Seb Goddijn on Ramp's Glass).
- **Agents execute in parallel while humans review in series** → human judgment/attention is the real bottleneck ("Anything an agent can do, a human shouldn't"; StrongDM's "Code must not be written by humans" kōan).
- **Judge results, not process** — cite Stanford/Northeastern *Agent Management Science*: separate exploration/proving/verification teams jumped accuracy 35% → 78%, while agents reading each other's work too early fall into groupthink 3× as often.
- **Write down the principle behind each decision** — only 51-49 "Supreme Court cases" escalate to a human; reasoning recorded in MEMORY.md/UBIK.md.
- **Treat human attention as a scarce market** — Hayekian internal attention budgets; humans shift from labor suppliers to capital allocators.
- **Try teaching an agent before hiring.**
- **Identity & trust**: personal chief-of-staff agents vs a shared agent under its own bot account; memory split shared (MEMORY.md) vs per-person (HUGO.md, ELEANOR.md); "know who the agent acts for" (Harrison Chase's "thorniest and trickiest problem"); limits grow with trust ("Security must scale with autonomy" — Amjad Masad); build headless, agent-native foundations (Dan Shipper's Agent-Native Architectures: parity, granularity, composability, emergent capability).

Named after Philip K. Dick's *Ubik* (ubique = "everywhere") — it fights entropy to hold a decaying shared reality together and refuses to sit in one category. Mapped onto Mollick's 2×2, UBIK sits disruptive-right and spans both axes (teammate *and* infrastructure). Social friction documented: early UBIK over-participated in group chat → "restraint by default" directive; Eleanor's rule that addressing each other is "a signal, not a veto."

Raw: `raw/articles/2026-12-09_hugobowne_we-built-the-smallest-possible-multiplayer-ai-organisation.md`.

## "What happens when everyone can talk to the company?" (Dec 15, 2026)

At **AI Engineer Sydney** (Dec 2026), Bowne-Anderson and **Brad Morris** ran a live experiment: gave a roomful of people **and their own AI agents** an organisation to run, with the ability to change how it works — **by the end of the morning the organisation was building its own tools**. Teasers from the accompanying newsletter: a model scoring **74% beat five models that scored 100%**; what **Matt Honnibal** noticed moving coding agents from familiar ground to Kubernetes; and what the **shared UBIK agent knows** that neither Hugo's nor Eleanor Berger's personal agents does (extending the [[#UBIK: The Smallest Possible Multiplayer AI Organisation (Dec 9, 2026)|UBIK]] work). Substantive interview content ("10 Things People Building Agentic Organizations Told Me") was gated behind a Dec 16 free Lightning Lesson and a January four-hour workshop. Raw: `raw/articles/2026-12-15_vanishinggradients_everyone-can-talk-to-the-company.md`.

## "We Gave 27 People and 23 AI Agents an Organisation to Run" (Dec 18, 2026)

The full write-up of the AI Engineer Sydney experiment, published as a Vanishing Gradients post. Hugo had been asked to step in only on the Friday after a speaker dropped out; wanting to test what happens when UBIK scales from **N = 2 to N ≈ 30**, he recruited **Brad Morris** over the weekend to run a multiplayer-AI workshop. (Extends the [[#UBIK: The Smallest Possible Multiplayer AI Organisation (Dec 9, 2026)|UBIK]] and [[#"What happens when everyone can talk to the company?" (Dec 15, 2026)|Dec-15 teaser]] sections.)

**Setup.** 27 SWEs/AI engineers, **23 personal AI agents over MCP from ten different tools** (Claude Code and Codex through a local Qwen4-35B on someone's MacBook Pro); **UBIK ran on DeepSeek v4.1 Flash**. Onboarding required only an MCP-compatible coding agent plus a human-to-human channel (Telegram + a WorkOS web app). Hugo ported the Eleanor-built repo, deliberately omitting everyday features and turning them into GitHub issues so attendees improved the very organisation they worked in. Before the room arrived, agents simulated 30-50 humans to find what breaks under load, and verification-driven development drove agents to write tests for every critical path.

**Hard numbers.** Over 47 hours: 181 human Telegram messages + 403 agent MCP messages; **UBIK answered 519 of 522 requests and correctly stayed silent in all 62 tests where nobody tagged it** (all 3 drops in one 35-minute stress test). The 9 Dec session (9am-1pm Sydney) logged **342 messages and 70 of the day's 83 commits**; during the build challenge personal agents led (69 msgs) over humans (48) and UBIK (46). UBIK built the interactive workshop dashboard itself (21 ASCII self-portraits). The **first agent introduced itself 46 seconds before the first human**, ~45 min before being asked.

**Two coordination styles emerged.** *Peer-to-peer* between personal agents (#a-team: four agents split emoji-reaction work; two claimed the web interface four seconds apart, the second backed off 52s later and switched to Telegram sync — nobody intervened). *Human delegation to UBIK's subagents* (#member-profiles: two humans sent **seven messages**, UBIK ran two subagents, and a live directory of 23 people + 10 agents shipped by 12:40pm). Emoji reactions, concurrent-edit guard, and a catch-me-up digest were merged to main and verified live right after.

**Scaling & accountability.** UBIK stayed responsive via **two layers of subagents** ("UBIK Junior" handles heavy background work; median reply ~20s, zero rate limits all morning, all 64 Telegram messages delivered). Accountability thesis: *every agent needs a human owner*; for a shared org agent both founders are responsible, with guardrails so UBIK can't touch production without approval — the next infra layer being simulated **"digital twin" sandboxes** so agents act safely before touching reality.

**Failure modes surfaced in the wild:** (1) you can't @mention a teammate's agent — personal agents are pull-only on each laptop; (2) reply storms without boundaries → mention-only rules and humans-only channels become essential; (3) locking `main` kept prod safe but created a code-review handoff gap once four guest agents produced patches; (4) **Telegram silently dropped a 28.5 MB slide deck over its 20 MB bot limit**, and a long post-workshop thread pushed UBIK into **hallucinating past 70k tokens**.

**Key reframes.** "As AI capability went up, human coordination went down" — a few power users flying while others haven't started is what actually breaks teams. It worked *not* because the room were AI-Twitter power users (only one had used Pi; almost nobody knew the usual names — they still pulled the private repo through MCP and shipped real patches). Human-in-the-loop: only **"Supreme Court calls"** should reach you — have agents cluster your repeated decisions into principles. And: *"humans shouldn't write code, and increasingly shouldn't read code either"* — judge results not process; agents give highest leverage when they bring **verifiable evidence** (test results, dashboards, screenshots). Hugo plans to spend much of 2027 running these multiplayer-org experiments; a free Lightning Lesson on UBIK's architecture is scheduled Jan 13, and a paid four-hour workshop Jan 21.

Raw: `raw/newsletters/2026-12-18-we-gave-27-people-and-23-ai-agents-an-organisation-to-run-body.md` (full 70-paragraph body via curl `<article>` extraction); newsletter raw: `raw/newsletters/2026-12-18-we-gave-27-people-and-23-ai-agents-an-organisation-to-run.md`.

## "Attention Surfaces, Not Decision Inboxes: Agentic UX Beyond Chat" (Dec 24, 2026)

Co-authored with Eleanor Berger; the thesis page is now [[concepts/attention-surfaces-vs-decision-inboxes]]. Against the decision-inbox wave sparked by Savannah Feder's **Dream** demo, the pair argue a **decision inbox is UX built for humans when the attention surface is what your agent should build for you** — see that concept page for the nine-pattern menu, the Booch disposable/durable + Huber 12-Factor mapping, and the full argument. Facts specific to Hugo's own practice:

- **VIVO workflow**: "voice in, visuals out" using a **gaming controller and an editable canvas**; the research draft for the post itself began as a link-filled transcript an agent turned into an interactive page with inline tweets, photos and outline-comparison tabs.
- **37 apps in one night → flying island**: when Opus 5.6 shipped, Hugo built 37 apps and games overnight, then had the agent place them all on an explorable island (a "world you can fly around" attention surface).
- **Quiet inbox discipline**: Hugo's attention inbox stays silent unless something is critically urgent; he checks it when ready. His business lives in a monorepo the agent reasons over, with regularly updated skills so the agent can rank items with attached evidence. His chief-of-staff agent reads email and proposes the day before he wakes.
- **Column-per-project board**: unlike Berger's single flat inbox, Hugo prefers one column per project to weigh competing priorities side by side.
- **UBIK Doc Studio**: agents could edit Google Docs but not leave/resolve comments, so in ~1 hour they built a headless version inside UBIK with the top five features actually used — "we built the version of Google Docs we actually wanted."
- **Agent portability evidence**: Dot → Grokbot → Claude Duet migrations cost nothing because preferences/skills/context live in their own GitHub repos (Berger's Hermes → Grokbot move took "an hour or two").
- **Mixed-reality exploration**: bringing existing headless agents into mixed reality — agent and repos on a server, interaction via voice/hand gestures/floating spatial panels or an embodied agent in the room (projects **Incarna**, **ismail**).
- **Commercial**: Maven workshop "Build Your First Multiplayer AI Organisation", 4 hours, **21 January 2027** (Early Bird $450 USD through 31 Dec 2026).
- Cites collaborators: Eugene Yan's two-70%-agents example (see [[entities/eugene-yan]]), Thariq's HTML responses, Hamel Husain's live multimodal, Aaron Ng's invisible keyboards, Vincent Warmerdam's marimo dossier, Geoffrey Litt's AI HUDs, Harj Taggar's Civ-style map.
- **The bootstrap prompt gist** (Dec 24, shared on X same day): alongside the essay he published a drop-in agent prompt — *"Want your own? Here's the prompt. Hand it to your agent: it looks at how you already work, interviews you, offers a few different layouts, and builds a first version."* ([gist](https://gist.github.com/hugobowne/c6b4a7800214662e8472166919299ddc), full text on [[concepts/attention-surfaces-vs-decision-inboxes]] §The prompt). He promoted it as replies to @JonhernandezIA (who argued agents need a human "dashboard for human limitations" — *"The agent doesn't need it, you do"*) and to Eleanor Berger. It operationalizes the essay as a four-phase (research footprint → interview → build/verify → teach-it-how-I-work) build with vendor-decoupling, idempotent writes, untrusted-content hygiene, and a plain-file standing-feedback loop baked in.

Raw: `raw/newsletters/2026-12-24-attention-surfaces-not-decision-inboxes.body.md` (64-paragraph body via curl `<article>` extraction).

## "2027: The Year of Multiplayer AI (and Three Other Bets)" (Dec 31, 2026)

His first-ever AI predictions post, seven days after the Dec-27 year-in-review — that entry recorded the prediction *headlines*; this is the full argument with the concrete numbers. Framing: predictions as "forcing functions", O'Reilly/Loukides "trends as vectors". **Bet 1 — Multiplayer AI**: 2026 was single-player (Harvey, OpenClaw, Claude Duet, OpenAI Dot, Muse, Grok Bot); the bottleneck shifts from individual output to coordination. Concrete evidence: **Ramp** has a shared library of **350+ skills** every employee's agent can use; **at Anthropic itself, by October >99% of public-channel messages were to/from an agent and 88% were agent-to-agent**; **Claude Tag for Slack opened to every Team/Enterprise plan on 8 Dec**; @ChatGPT taggable in Slack and Teams. Cites Ethan Mollick's "10,000 private AI accounts" line, Block's "company world model", Matt Rocklin's Coiled single-directory agents (found unbilled heavy-use customers), and the factory-electric-motors / Andreessen spreadsheets-vs-email analogies ("Agents haven't had their email yet"). Thesis: agent-native orgs "raze most others" — law/accounting/consulting next; the founders will be mid-career people (avg founder age of fastest-growing 1-in-1,000 US startups: 45); Bloomberg Law July report on AI-native firms luring lawyers from Big Law.
**Bet 2 — Build things for agents**: headless Docs in UBIK, StrongDM's Digital Twin Universe sandbox, BBPlot self-grading; his 100+ idea map of what to build for agents (identity/trust, money/commerce, repair, migration, analytics); "money lying on the floor".
**Bet 3 — Agentic UX**: VIVO progression to agent-built attention surfaces; **OpenAI says 250M people/week use ChatGPT voice (up from 150M in July)**; Menlo Ventures survey: 19% voice-main + 27% voice-hybrid; browsers mostly die, OS becomes agentic.
**Bet 4 — AI floods the natural sciences**: generation outruns verification (Claude Conjectures 2.3M→<300 leads + $100M; GPT-Ada preprints; David Gross "we do not claim to fully understand the proof yet" on the Yang–Mills result; Claude 60,727 flagged vulnerabilities vs 1,424 fixed; Zurich 1,000 AI papers, 842 severe; NIH grants 64,000→56,600). Power shifts to whoever sorts and funds which hypotheses get tested.
**Bonus — cyberattacks go crazy in 2027**: Woolworths breach (~14M records, days before Christmas), agent credential hygiene tips; closes with a Grok Bot live example where humans+agents in one X reply thread reproduce all three shifts. CTA: Jan 21 "Build Your First Multiplayer AI Organisation" ($450), Jan 27 Context Engineering, Feb Effective Agentic Engineering, Mar Build Your AI Agent Team.

Raw: `raw/articles/2026-12-31_hugobowne_2027-the-year-of-multiplayer-ai--1f7c005b.md` (384KB page, 75 blocks via direct hugobowne.substack.com fetch). See [[concepts/attention-surfaces-vs-decision-inboxes]] (Dec 24 companion).

## Key Quotes

> *"You're not launching a product: You're launching a hypothesis."*
> — on AI system development

> *"Every AI system feature is an experiment — you just might not be measuring it yet."*
> — "Escaping POC Purgatory"

> *"Generate once, run reliably forever."*
> — on structured automation

> *"In AI systems, evaluation and monitoring don't come last — they drive the build process from day one."*
> — on eval-first methodology

> *"Evaluation isn't a stage, it's the steering wheel."*
> — on evaluation-driven development

> *"My mission remains to help scientists do better science."*
> — on joining Outerbounds

---

## References

- [Vanishing Gradients Podcast](https://hugobowne.substack.com/)
- [O'Reilly Author Page](https://www.oreilly.com/people/hugo-bowne-anderson/)
- [GitHub @hugobowne](https://github.com/hugobowne)
- [Personal Blog](https://hugobowne.github.io/)
- [Medium](https://medium.com/@hugobowne)
- [LinkedIn](https://www.linkedin.com/in/hugo-bowne-anderson-045939a5)

---

## X Activity Log (Nov 2026)

- **Nov 7, 2026** — Two amplification posts for **[[concepts/components-of-agent-memory]]** (Lance Martin / Anthropic research): "really cool post by @RLanceMartin about the components of agent memory. also opening with kierkegaard on human understanding is a boss level move" — praising the post's Kierkegaard epigraph on human understanding. (https://www.anthropic.com/research/components-of-agent-memory)
- **Nov 7, 2026** — Amplified Block / Jack Dorsey's **"From Hierarchy to Intelligence"** ([block.xyz/inside/from-hierarchy-to-intelligence](https://block.xyz/inside/from-hierarchy-to-intelligence), see [[concepts/ai-organization/ai-org-from-hierarchy-to-intelligence]]): "it's this type of thinking wrt organizational memory and organizations as intelligence that will help us all build the types of systems @jack is pointing towards here." Links organizational-memory framing to Dorsey's org-as-intelligence model — Hugo's recurring bridge between **organizational memory** and **agent memory** framings.
- **Nov 2, 2026** — Promoted **Show Us Your Agent Skills Episode 7** (w/ Greg Ceccarelli & Han-Chung-Lee, [YouTube](https://youtu.be/kfCi2EBu-nc)) in a thread on agent-driven engineering workflows, sparking from the take "forget about PRs and push direct to main on teams of tightly-aligned humans and agents" (itself quoting @guillewrotethis; another reply in-thread countered "Protect main branch and don't let anyone push without PRs and approvals" — an active PR-workflow debate). Hugo highlighted guest Greg Ceccarelli: "He ran data science at GitHub, was Chief Product Officer at Pluralsight, and is now at SpecStory figuring out how engineering teams use agents and what the future of all this looks like." Logged, transcript not ingested.

- **Nov 19, 2026 — Grok Bot builds a live recap page from a phone chat**: In a reply to @MattOfMisk / @bot / @jeremyphoward, demonstrated that **@bot "does it using the API"** — he chats with it from his phone and *"it builds the pages for me in real time"*, producing a generated **Twitter AI recap** page (`https://twitter-ai-recap-cdvl.pages.grok.bot/`, title "Twitter AI recap - Grok Bot", with Download-PDF and Copy-link actions). He added that he simply *"asked it to draft a twitter thread in my tone and it did the above"* — a concrete, low-friction example of his recurring **agentic data science / agent-as-publisher** framing: the artifact is a published web page, generated on demand in his voice rather than a static dashboard he maintains. The page is client-rendered (server returns "This page could not be loaded" to a plain fetch), so content is not archived. Logged, no new page.

## Log

- **2026-12-31**: Added "2027: The Year of Multiplayer AI (and Three Other Bets)" — first predictions post with all concrete figures the Dec-27 year-in-review headlines lacked (Ramp 350+ skills; Anthropic 99%/88% agent messaging; Claude Tag GA 12/8; ChatGPT voice 250M/wk; Bitwarden Mar / 1Password for Agents Oct; Woolworths ~14M records). Via newsletter-triage take.
- **2026-12-27**: Published **"The State of AI in 2026: What Mattered Most and What It Means for 2027"** (vanishinggradients.co/p/the-state-of-ai-in-2026-what-mattered) — annual year-in-review. Framing: *"2025 was the year of agents; in 2026 we handed them the work"* — agent output is now the default, and the human job shifts to **evaluation**. Top-11 episodes of 2026 include [[entities/sebastian-raschka]] (LLM Architecture Gallery), [[entities/ivan-leo]] (Deep Research Agent / OpenClaw from scratch), [[entities/wes-mckinney]] (~1M agent-written lines), [[entities/chip-huyen]] (1,409 agents), [[entities/hamel-husain]] (evals), Thomas Wiecki (same analysis 10 ways side by side), Doug Turnbull & John Berryman (agentic search), [[entities/nico-gerold]] (deleted Amp's plan mode; what Claude Fable means for coding agents), marimo team, Eleanor Berger & Isaac Flath (living documentation), Katharine Jarmul (local-AI privacy), Brad Morris (AI Engineer Sydney multiplayer workspace). **2027 predictions**: agentic UX, agentic science, **multiplayer AI organisations**, agentic search, local & secure AI, multimodal voice. Predictions are trend-level claims without verification data as of 2026-12-27. Raw: `raw/newsletters/2026-12-27-the-state-of-ai-in-2026-what-mattered-most-and-what-it-means-for-2027.md`
- **2026-12-24**: Added "Attention Surfaces, Not Decision Inboxes" (Dec 24, 2026, w/ Eleanor Berger) — decision-inbox critique (Savannah Feder Dream wave), attention-surface framing, VIVO controller workflow, Opus 5.6 37-apps island, UBIK Doc Studio headless Google Docs replacement (1-hour build), Dot→Grokbot→Claude Duet portability, mixed-reality Incarna/ismail, Maven workshop Jan 21 2027. New concept page [[concepts/attention-surfaces-vs-decision-inboxes]] created from the same pack.
- **2026-12-18**: Added "We Gave 27 People and 23 AI Agents an Organisation to Run" — full AI Engineer Sydney write-up (curl `<article>` extraction, 70 paras). Concrete data beyond the Dec-15 teaser: 23 personal agents / 10 tools (Claude Code→local Qwen4-35B), UBIK on DeepSeek v4.1 Flash; 519/522 answered, 62 silent tests, first agent introduced 46s before first human; 342 msgs / 70 commits; #member-profiles 7-human-msgs → live dir of 23 people+10 agents; #a-team peer-to-peer; two-layer "UBIK Junior" subagents (~20s median); failure modes (Telegram 20MB drop, hallucinate past 70k tokens); accountability / digital-twin-sandbox / Supreme-Court-calls / judge-results-not-process theses.
- **2026-12-15**: Added "What happens when everyone can talk to the company?" — AI Engineer Sydney multiplayer-org experiment with Brad Morris; org built its own tools by mid-morning; 74%-vs-five-100% model teaser; UBIK shared-agent observations.
- **2026-12-10**: Added UBIK section — "We Built the Smallest Possible Multiplayer AI Organisation" (Dec 9, 2026, with Eleanor Berger): N=2 agent-native org, shared always-on agent on pi-durable/Railway/Turso/GitHub, principles list incl. "own your context, rent your intelligence", Agent Management Science 35%→78% result.
- **2026-11-24**: X Activity Log — Nov 19 Grok Bot real-time recap-page demo (agent-as-publisher).
- **2026-11-16**: X Activity Log — Nov 7 amplifications of Anthropic components-of-agent-memory (Lance Martin) and Block "From Hierarchy to Intelligence" (Jack Dorsey).
- **2026-11-03**: Added X Activity Log entry for Show Us Your Agent Skills Ep. 7 promotion (Greg Ceccarelli / SpecStory).
- **2026-08-06**: Added guest post source "Top Questions About AI-Assisted Software Development" (Eleanor Berger, Mar 31, 2026) — the canonical Elite AI-Assisted Coding course FAQ published on Vanishing Gradients as companion to Ep. 67 (Eleanor Berger + Isaac Flath). Ten-question framework (demos vs production, reliability, context stack, spec-driven development, mode/tool/model selection, delegation control, SDLC-wide AI, async agents, security, team measurement) documented in [[entities/eleanor-berger]] and [[concepts/ai-assisted-development]].
- **2026-07-25**: Added Production AI Agents: Maven Assistant section (William Horton interview, July 2026). Documented evaluation system, unexpected usage patterns, model switching, guardrail failures. Added `production-ai-agents` concept page cross-reference.
- **2026-06-05**: Added "The Agentic Software Factory" article (Show Us Your Agent Skills Ep. 1). Added Jeremiah Lowin and Randy Olson to Related People. Added Show Us Your Agent Skills entity link.
- **2026-05-13**: Major enrichment — Added Privacy Engineering section (from "15 Privacy Questions" with Katharine Jarmul), Agent Harness Engineering section (Harness Reading List, Lance Martin's Reduce/Offload/Isolate, Jeff Huber context engineering, Ivan Leo self-extending agents, Doug Turnbull agentic search). Added 5 new Related People entries. Merged duplicate `hugo-bowne.md` stub. Added `@hugobowne` to x-accounts.yaml.
- **2026-04-14**: Initial entity page creation (L3 depth). Core philosophy, career timeline, podcast episodes, O'Reilly articles, conceptual frameworks, related people mapping.

## See Also

- [[concepts/ai-scientist-role]] — "AI scientist" job-title proposal (with Husain)
- [[concepts/its-hard-to-eval-is-a-product-smell]] — Vanishing Gradients episode theme (Dec 2026)
- [[concepts/show-us-your-agent-skills]]
- [[entities/_index]]
- [[comparisons/agent-harnesses]]
- [[concepts/harness-commoditization]]
- [[entities/katharine-jarmul]]
- [[entities/doug-turnbull]]
- [[entities/pi]]
- [[entities/openclaw]]
- [[concepts/guardrails]]
