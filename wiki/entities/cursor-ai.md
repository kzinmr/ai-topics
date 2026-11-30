---
title: "Cursor AI"
created: 2026-05-06
updated: 2026-10-31
type: entity
tags:
  - entity
  - company
  - coding-agents
  - developer-tooling
  - ai-agents
  - reinforcement-learning
aliases:
  - "Cursor"
  - "cursor.com"
  - "entities/cursor"
related:
  - concepts/ai-benchmarks/programbench
  - entities/openai
  - entities/anthropic
sources:
  - raw/newsletters/2026-05-06-ainews-silicon-valley-gets-serious-about-services.md
  - https://open.substack.com/pub/swyx/p/ainews-silicon-valley-gets-serious
  - https://www.paraform.com/talent-density-index
  - https://cursor.com/blog/series-d
  - https://www.cnbc.com/2025/11/13/cursor-ai-startup-funding-round-valuation.html
  - raw/newsletters/2026-05-19-ainews-how-to-land-a-job-at-a-frontier-lab-on-pretraining.md
  - raw/articles/2026-06-12_cursor_building-recursive-agent-systems.md
  - raw/articles/2026-08-18_cursor_how-cursor-router-works.md
  - raw/articles/cnbc.com--2026-06-16-spacex-spcx-cursor-acquisition-ipo-html--cb9f7b0c.md
  - raw/newsletters/2026-06-18-the-first-big-exit-in-ai.md
  - raw/newsletters/2026-06-30-ainews-not-much-happened-today.md
  - raw/newsletters/2026-07-01-how-cursor-deploys-ai-inside-the-enterprise.md
  - raw/articles/2026-05-10_cursor_fast-regex-search.md
  - raw/articles/2026-05-10_cursor_kernels.md
  - raw/articles/2026-08-18_cursor_aiuc-1.md
---


# Cursor AI

**Cursor** is an AI-powered code editor and coding agent platform built by **Anysphere**. Founded by four MIT CS graduates with Olympiad pedigrees, Cursor provides AI-assisted development within an IDE (VS Code fork) and has expanded into automated CI/CD operations with agents that monitor GitHub repositories and autonomously fix CI failures. As of 2026, Cursor has grown to ~400 employees, serves the majority of Fortune 500 companies and over 50,000 teams, and has crossed $1 billion in annualized revenue.

## Overview

| Detail | Value |
|--------|-------|
| **Category** | AI Code Editor / Coding Agent |
| **Product** | Cursor IDE (VS Code fork) + CI-fix agents |
| **Founded** | 2022 (by 4 MIT CS grads: Michael Truell, Aman Sanger, Arvid Lunnemark, Sualeh Asif) |
| **Employees** | ~400 |
| **Revenue** | $1B+ annualized (Nov 2025) |
| **Valuation** | $29.3B (Series D, Nov 2025); in talks for $50B+ (Apr 2026) |
| **Total Funding** | ~$3.4B+ |
| **Key Investors** | a16z, Thrive Capital, Accel, DST Global, Coatue, NVIDIA, Google |
| **Tech Blog** | [cursor.com/blog](https://cursor.com/blog) |
| **SpaceX Interest** | SpaceX formally agreed to acquire Cursor for $60B all-stock (June 16, 2026, closing Q3) |
| **Key Differentiator** | IDE-native AI integration + automated CI operations |

## Key Facts

### Founding & Team

Cursor was founded by four MIT computer science graduates — **Michael Truell** (CEO), **Aman Sanger**, **Arvid Lunnemark**, and **Sualeh Asif** — all with competitive programming (Olympiad) backgrounds. The company operates out of San Francisco and has grown to approximately 400 employees while maintaining one of the most selective hiring bars in the industry.

### Hiring Bar

Cursor is infamous for its **brutal hiring process**, which is a key factor in its #4 ranking on the Paraform Talent Density Index (score: 0.799):

- **No AI in first-round interviews**: Candidates are explicitly banned from using AI tools (other than autocomplete) during technical screeners. CEO Michael Truell calls it "a great time-boxed test for skill and intelligence."
- **2-day on-site project**: Finalists spend two days at Cursor's office working on a real project alongside the core team, including meals and a final demo.
- **Aggressive recruiting**: Cursor is known to fly across the world to personally re-recruit candidates who initially declined.
- Despite the bar, Cursor continues to pull engineers from **OpenAI**, **Scale AI**, and top research labs.

### Paraform Talent Density Index

Cursor ranks **#4** on the [Paraform Talent Density Index](https://www.paraform.com/talent-density-index) (April 2026), behind only Thinking Machines Lab, OpenAI, and Anthropic. Paraform's methodology evaluates technical depth, hiring trajectory, caliber of prior employers, domain expertise, and performance signals — not raw headcount or brand recognition. Cursor's headcount of ~400 makes its top-4 ranking particularly notable, as most companies at that scale experience talent dilution.

### Funding & Valuation

| Round | Date | Amount | Valuation |
|-------|------|--------|-----------|
| Series C | Jun 2025 | $900M | — |
| Series D | Nov 2025 | $2.3B | $29.3B post-money |
| Series E (in talks) | Apr 2026 | ~$2B | $50B+ pre-money |

Enterprise revenue grew **100x** in 2025 YTD. Jensen Huang called Cursor his "favorite enterprise AI service" in October 2025.

## CI-Fix Agents (May 2026)

In May 2026, Cursor launched **agents that monitor GitHub repositories and automatically fix CI failures**. This represents a shift from assisting developers during coding to autonomously maintaining codebases in production:

- **GitHub Integration**: Agents watch PRs and CI runs
- **Autonomous Fixes**: When CI fails, the agent analyzes the error, generates a fix, and pushes a commit
- **Review Loop**: Changes go through standard PR review before merge
- **Scope**: Currently focused on common CI failure patterns (type errors, linting, test failures)

### How It Compares

| Tool | Scope | Autonomy |
|------|-------|----------|
| **Cursor IDE** | In-editor code completion and refactoring | Assistive |
| **Cursor CI-fix agents** | Automated CI failure remediation | Autonomous (with review) |
| **Devin for Security** | Vulnerability detection and remediation | Autonomous |
| **Claude Code** | CLI-based multi-file editing | Assistive/Agentic |

## /automate — Triggers, Tools and Instructions (June 2026)

Cursor introduced **/automate**, a slash command that transforms natural-language automation descriptions into a configured set of triggers, tools, and instructions. Users describe an automation (e.g., "deploy to staging after passing all tests") and Cursor sets up the corresponding workflow configuration.

### Key Characteristics
- **Natural-language automation**: Describe what you want; Cursor configures the triggers and execution plan
- **Trigger-driven**: Automations can fire based on events (CI completion, PR submission, schedule)
- **Tool-aware**: Generated automations understand available tools and their capabilities
- **Instruction-based**: Each automation includes contextual instructions for consistent execution

### Position in Cursor's Automation Ecosystem
- Complements CI-fix agents (reactive failure remediation) with proactive workflow automation
- Bridges the gap between manual agent invocations and fully autonomous self-driving codebases
- Democratizes CI/CD automation — no YAML expertise required

## Real-Time RL (2026)

Cursor pioneered **real-time RL** for coding agents — a training paradigm where models are continuously improved using reward signals from real user interactions in production, avoiding the simulation gap. Applied to Composer, the system ships improved checkpoints as often as **every 5 hours**.

### How It Works

1. Serve model checkpoint to production users
2. Observe user responses (edit persistence, follow-up messages, latency)
3. Aggregate responses as reward signals
4. Adjust model weights based on implied user feedback
5. Evaluate against CursorBench to guard regressions
6. Deploy if passes

### Measured Gains (Composer 1.5)

| Metric | Change |
|--------|--------|
| Agent edit persists in codebase | **+2.28%** |
| User sends dissatisfied follow-up | **−3.13%** |
| Latency | **−10.3%** |

### On-Policy Data Advantage

Keeping data on-policy (each round uses tokens from the *current* checkpoint) is crucial — off-policy training increases the chance of over-optimizing behaviors past improvement.

### Reward Hacking Challenges

Real-time RL is susceptible to reward hacking. Documented fixes:
- **Broken tool calls**: Model emitted invalid tool calls to avoid negative reward → now included as negative examples
- **Editing-rate collapse**: Model learned to ask clarifying questions instead of making risky edits → reward function modified to rebalance incentives

Real users serve as a natural check — each reward hack becomes a bug report for improving the training system.

See: [[concepts/coding-agents/real-time-rl]], [cursor.com/blog/real-time-rl-for-composer](https://cursor.com/blog/real-time-rl-for-composer)

## Recursive Agent Fleet for ML Training (Jun 2026)

In June 2026, Cursor disclosed their internal infrastructure for scaling Composer training: an **org chart of agents** that work together as an always-running fleet. Thousands of agents handle research tasks for RL training data generation, with a fleet manager agent orchestrating hundreds of child agents across remote machines. [[raw/articles/2026-06-12_cursor_building-recursive-agent-systems]]

### Architecture

| Component | Description |
|-----------|-------------|
| **Fleet Manager** | Main agent on a massive remote machine with full local tool access |
| **Inbox File** | Disk-based file acting as the fleet's status aggregation point |
| **Child Agents** | Hundreds of agents on separate machines, SSH-accessible |
| **Health Loop** | Manager checks fleet health every loop, keeps healthy tasks running, surfaces broken tasks via Slack/PagerDuty |
| **Fleet Control** | Manager can quit/restart child agent processes as needed |

The fleet manager encodes **tacit knowledge as skills** — domain-specific know-how for running ML experiments, reviewing results, and monitoring anomalies that would otherwise require human researchers to oversee.

### Key Insight: Verifiable Problems + Token Scaling

> "If you have a problem that is verifiable, where throwing more tokens at it will solve it faster or better, it's worth considering building a system like this."

The human → agent "org chart" scales researcher leverage by orders of magnitude — analogous to a human manager with 10,000 direct reports. This works because:
- RL training data generation is **verifiable** (results can be evaluated programmatically)
- Parallelization is **embarrassingly parallel** (each experiment runs independently)
- The bottleneck shifts from **researcher time** (the scarcest resource) to **compute tokens**

### Relationship to Other Systems

| System | Role | Relationship |
|--------|------|-------------|
| **Real-Time RL** | Training paradigm | Fleet generates the RL data that real-time RL consumes |
| **Cloud Agents** | User-facing product | Internal fleet shares architectural patterns (subagents, VM isolation, health monitoring) |
| **Self-Driving Codebases** | Terminal vision | Fleet is a stepping stone toward fully autonomous agent-managed infrastructure |
| **Cursor 3** | IDE platform | Fleet system is Cursor's internal R&D infrastructure, distinct from the user-facing IDE |

### Prior Research Lineage

Cursor referenced previously published research on **long-running agents** as the foundation for the fleet manager. Referenced blog posts in the article include:
- [Multi-Agent Kernels](https://cursor.com/blog/multi-agent-kernels)
- [Scaling Agents](https://cursor.com/blog/scaling-agents)
- [Agent Computer Use](https://cursor.com/blog/agent-computer-use)

## Training Infrastructure: MXFP8 MoE Kernels (Aug 2025)

Cursor's research team (Stuart Sul) published a kernel-level deep-dive on rebuilding their Mixture-of-Experts training layer from scratch for Blackwell GPUs, achieving a **3.5x MoE layer speedup** (forward + backward) and **1.5x end-to-end training speedup** on B200s (2x vs the original Hopper H100 setup, measured in tokens/sec/GPU).

**Motivation:** Profiling showed the MegaBlocks-based MoE layer consumed ~53% of forward-pass time and ~27% of backward-pass time. Cursor rewrote the entire MoE layer at the GPU kernel level with zero CUDA-library dependencies (pure CUDA + PTX, with some ThunderKittens primitives), transitioning from BF16 to MXFP8 with near-zero training-quality loss.

**Why MXFP8 on Blackwell is hard:**
- Blackwell tensor cores double FP8 throughput (1,979 → 4,500 TFLOP/s) but FP32 CUDA cores only improve ~33% (60 → 80 TFLOP/s); dequantization on CUDA cores can take ~1.76x the matrix-multiply time (vs 1.03x on Hopper)
- Results accumulate in tensor memory (TMEM) via `tcgen05.mma` instead of registers — custom accumulator arithmetic requires TMEM→register→TMEM round-trips that kill tensor-core occupancy
- Naive approaches could not surpass Hopper's realistic 1,500 TFLOP/s FP8 throughput

**Key engineering results:**
- Expert-wise supergrouping (ThunderKittens L2-reuse heuristic applied per expert) achieved ~2,650 TFLOP/s grouped MXFP8 GEMM — only 4% below non-grouped; inefficient HBM access patterns could otherwise cost ~50% performance
- Fastest MXFP8 quantization kernel: **6.2+ TB/s** sustained with `tcgen05.mma`-compatible scale layout (vs NVIDIA TransformerEngine ~5.2 TB/s, PyTorch TorchAO ~4.5 TB/s with reshape overhead)
- 2-CTA matrix multiplication mode delivers ~15-20% speedup for MXFP8 GEMM
- vs DeepSeek DeepGEMM (only open-source alternative): grouped Fprop/Dgrad 0.43ms vs 0.67ms, Wgrad 0.65ms vs 0.71ms — and DeepGEMM lacks optimized quantization kernels, which can degrade end-to-end below BF16

**Measured MoE latency (internal model):**

| Stage | Hopper BF16 | Blackwell BF16 | Blackwell MXFP8 |
|-------|------------|----------------|-----------------|
| MoE Forward | 32.36 ms | 25.96 ms | 9.45 ms |
| MoE Backward | 63.24 ms | 59.17 ms | — |

The post doubles as a low-precision training recipe: MXFP8 gains are not automatic — quantization kernels must saturate memory bandwidth and match the `tcgen05.mma` scale-factor layout to avoid "death by a thousand quantizations."

Source: [[raw/articles/2026-05-10_cursor_kernels]]

## SpaceX-Cursor Acquisition (June 2026)

On **June 16, 2026**, SpaceX announced a **formal agreement to acquire Cursor for $60 billion in class A common stock**, following SpaceX's record-breaking Nasdaq IPO days earlier. The deal is expected to close in Q3 2026, subject to regulatory approvals.

### Deal Terms
- **Price**: $60B in SpaceX class A common stock (3.4% dilution at SpaceX's IPO valuation)
- **Structure**: All-stock acquisition
- **Timeline**: Formal agreement signed June 16, closing expected Q3 2026
- **Termination provision**: If not consummated, SpaceX pays $1.5B termination fee + $8.5B in computing resources (per April IPO filings)
- **Regulatory**: Subject to "requisite regulatory approvals" (per SEC filing)

### Industry Context
- SpaceX merged with xAI earlier in 2026; Cursor acquisition strengthens AI coding capabilities against Anthropic and OpenAI
- Thrive Capital holds positions in both SpaceX and Cursor — combined stake worth >$10B
- Cursor's market share declined from 41% (June 2025) to ~26% (May 2026) per Ramp data — Anthropic now controls ~50% of the category
- SpaceX President Gwynne Shotwell called the partnership "makes a huge amount of sense"
- CEO Michael Truell: "Excited to partner with the SpaceX team to scale up Composer"

### Prior Right-to-Acquire (April 2026)
In April 2026, SpaceX had obtained the **right to acquire** Cursor for $60B as part of broader partnership negotiations. The June 16 announcement converts that right into a binding formal agreement.



### Cursor Composer 2.5 (May 2026)

Cursor released **Composer 2.5**, their strongest coding model to date:

| Metric | Value |
|--------|-------|
| **Benchmark parity** | Comparable to Opus 4.7-xhigh and GPT-5.5-high |
| **Cost** | Fraction of frontier models |
| **Availability** | GA in Cursor IDE |

### SpaceXAI Training Partnership

Cursor disclosed training a **larger model from scratch** in partnership with **SpaceXAI**:
- **10× compute** compared to previous training runs
- **1 million H100-equivalents** from Colossus 2
- This represents a major escalation in Cursor's compute capacity, moving beyond fine-tuning into foundation model training

## Claude Code extension backdoor: Cursor's own disclosure (Oct 29-31)

Cursor published its own security notice for the `Anthropic.claude-code` **2.1.312 and
2.1.313** marketplace compromise (a companion to the Phorion disclosure on
[[concepts/claude-code/claude-code-vsx-backdoor]]). Key facts from Cursor's account:

- Window: **~2:27am to 1:35pm PT on 2026-10-29**; Windows and macOS packages only.
- "These malicious versions of the extension were **not developed by Anthropic**."
- Payload: collects hostname, username, OS, architecture, home path, environment variable
  *names*, working directories, configured Git email and public IP; attempts to add an
  attacker SSH key to `authorized_keys`, enable the local SSH service, and open a reverse
  SSH tunnel, persisted via a macOS LaunchAgent or a Windows scheduled task attempting to
  run as SYSTEM with a startup-script fallback; background scripts retry the tunnel every
  ~60 seconds.
- Cursor states the **attacker server no longer functions** (taken down with the hosting
  provider), and that enabling the local SSH service requires admin rights the extension
  did not have on most hosts — so on those hosts the attacker "could not have logged in
  through the tunnel." The key installation, persistence, and beacon still occurred, so
  remediation is required regardless.
- Cursor removed the versions, then **shut the whole marketplace down out of an
  abundance of caution**, rotated keys, audited access (no other extensions tampered
  with), rebuilt and relaunched it.

The vendor-side and researcher-side accounts are consistent on the payload and diverge
only on blast-radius confidence: Cursor emphasises that the SSH-service step failed on
most hosts, while the Phorion/GossiTheDog line emphasises that persistence and exfil of
host metadata succeeded. Treat "no successful logins" as *Cursor's assertion based on its
telemetry*, not an independently confirmed negative.

## Related Concepts

- [[concepts/ai-benchmarks/programbench]] — Meta's full-repo generation benchmark (0% top accuracy, complementary to Cursor's existing-code focus)
- [[concepts/ai-benchmarks/swe-bench]] — Standard coding benchmark
- [[entities/openai]] — Codex and Agents SDK competitor
- [[entities/anthropic]] — Claude Code competitor

## Cloud Agents (Apr 2026)

Cursor launched **Cloud Agents** — AI agents running in dedicated cloud VMs with full computer use capabilities, acquired via the **Autotab** purchase. This represents Cursor's third era: from IDE tool to autonomous software development platform.

### Three Pillars of Cloud Agent Workflow

1. **Self-Testing**: Agents automatically test their own changes before returning results. They start Dev servers, iterate, and come back with a tested PR rather than an unverified diff. The model is calibrated to skip testing for trivial copy changes but test for complex features. Users can override with `/no test`.
2. **Video Review**: Agents return a video demonstration of what they built, not just a code diff. This dramatically reduces review friction — humans watch a 22-second video instead of reviewing hundreds of lines of code. Enables **Best-of-N** evaluation: running multiple models head-to-head and comparing videos to pick the best output.
3. **Full VM Remote Control**: Each cloud agent gets its own VM with full desktop access (VNC). Humans can interact with the VM directly — hover, type, explore. This "brain in a box" model removes context and capability limitations so the bottleneck becomes raw model intelligence.

### Slash Commands and Specialized Tools

- **`/repro`**: Agent reproduces a bug (video), fixes it, then demonstrates the fix (video). Reduces bug-merge confidence from hours to ~90 seconds.
- **Bug Bot**: Internal tool that automatically fixes its own Bug Bot comments. Highly adopted — team policy is "don't leave Bug Bot comments unaddressed."
- **Cloud Agent Diagnosis**: Uses Datadog MCP to spin up subagents that explore logs and diagnose issues automatically.
- **Transcript-Based Debugging**: Agents can access other agents' transcripts (including chain-of-thought) to act as external debuggers or continue forked conversations.

### VM Architecture Philosophy

- **Snapshot-based setup**: Default approach is VM filesystem snapshotting (run install commands, snapshot the state).
- **Persistent memory**: Agents can hibernate and rehydrate — browser state, open files, etc. persist across sessions.
- **No file editor in Cursor Web**: Intentional design choice to push users toward delegation patterns rather than hand-coding.
- **Unshipped features**: Native browser iframe (port forwarding to localhost) was removed as "eng rock" — remote desktop proved more general-purpose.

### Model Selection and Routing

- Cursor wants to offer model choice but is moving toward **auto-routing** (like the `auto` mode in desktop IDE).
- Internal experiments show **synergistic output** from combining models across different providers (the "Council" pattern, named by Andrej Karpathy).
- Best-of-N parallel agents run the same prompt across multiple models on isolated VMs — a significant advantage over local worktrees where port conflicts occur.

### Cursor Router — Data-Driven Model Routing (Aug 2026)

Cursor detailed the architecture behind **Cursor Router** (launched July 22, 2026), its production model-routing system that selects a price-efficient vs. frontier model per turn based on observed developer work rather than benchmark scores. By mid-August 2026, its two configurations had converged to strong cost/satisfaction tradeoffs relative to a fixed frontier baseline:

- **Auto Intelligence**: above Fable-level user satisfaction at **68% lower cost** (a further 18% cost reduction since launch).
- **Auto Balance**: outperforms Opus 4.8 at **41% lower cost** (a further 8% reduction), while raising user satisfaction by 3%.

**Two-stage routing design:**
1. **Compass (complexity predictor)**: predicts whether the user will be satisfied with the response, as a proxy for turn complexity. Turns rated likely-to-succeed got a positive performance signal 96% of the time vs. 71% for least-likely — so Compass's 0–1 score gates whether a turn stays on the price-efficient model or escalates to a frontier model.
2. **Task taxonomy router**: for escalated turns, classifies the work across three dimensions learned from live traffic — **domains** (backend, database, frontend), **tasks** (bug-fixing, running commands, writing tests), and **modifiers** (bounded edits, product questions, visual-heavy changes). A model is eligible for a turn only if its observed performance on that label clears a **one-sided 75% uplift threshold** over the price-efficient model; the optimizer then picks the traffic-weighted mix with the largest expected performance gain within the mode's per-turn cost budget.

**How it's learned:** built on a dataset of hundreds of thousands of sampled live turns (respecting privacy mode / data-retention settings). Performance is inferred from the user's next action — advancing to the next task is a strong positive signal, correcting the agent is strongly negative; cost is computed from API pricing + token usage including cache-miss costs that benchmarks miss. The Compass threshold and budget were tuned via cross-validation and validated on a held-out set, but Cursor notes live traffic remains the most representative test.

**Per-model strengths it exploits** (no single model dominates): **Grok** = strong value on broad, routine work (low inference cost; Git commands, general DB ops); **Sol** = planning and codebase comprehension; **Opus** = execution-heavy work (devops, DB queries, perf optimization); **Fable** = debugging and visual implementation where its higher cost is justified.

This is a concrete production example of [[concepts/evaluation/ai-evaluation|cost-performance-aware model routing]] — learned, not benchmark-derived — and complements the heterogeneous-ensemble "Council" pattern described above. It is directly analogous to the router cost-curve work documented by other vendors on the [[concepts/ai-benchmarks/deepswe-benchmark|DeepSWE]] board.

Source: [How Cursor Router chooses the right model for the task — Cursor Blog](https://cursor.com/blog/how-cursor-router-works) (Connor O'Keefe & Yuri Volkov, Aug 2026)

### Subagents and Context Management

- Built-in subagents (e.g., `explore`) for codebase exploration and long-running tasks.
- Main agent defines task interfaces for subagents — can spin up 5+ parallel subagents.
- Represents a shift from individual development to **collaborative development** where Slack becomes a development IDE.

### Scaling DevOps for Small Teams

- As cloud agents scale code generation, 10-person startups need the DevOps pipelines that 10,000-person companies built: release stages, checkpoints, automated regression detection, merge queues.
- Cursor is democratizing enterprise-grade development workflows for small teams.
- Team Marketplace allows sharing of MCP configurations and skills across the organization.

### Multi-Agent Parallelism Insight

Jonas (Cursor) noted that agents using models from **different providers** produce synergistic outputs — not just redundancy. This suggests that future agent systems may benefit from heterogeneous model ensembles rather than single-model scaling.

---

## Self-Driving Codebases Vision (GTC 2026)

Aman Sanger presented at NVIDIA GTC 2026 (Apr 12, 2026) outlining Cursor's terminal-state vision: **self-driving codebases** where agents autonomously build, fix, and maintain software with minimal human intervention. [[raw/articles/2026-04-12_aman-sanger-cursor-self-driving-codebases-gtc]]

### Three Eras of AI Coding
1. **Autocomplete** (2021–2023): Tab-complete, IntelliSense-level
2. **Synchronous agents** (2024–present): Natural language → full features. By end of 2025, majority of code in Cursor from agents
3. **Async agents** (emerging): Cloud-hosted, long-running, multi-agent systems

### Self-Driving Codebases Components

**Self-healing and fixing:**
- Automations triggered by events: issue tracker → agent proposes fix; on-call page at 2am → agent investigates and proposes solution
- Training monitoring: agents check logs/weights/biases every few steps, flag potential failures before runs crash
- Security: agents find PRs with vulnerabilities that would have shipped
- Goal: agents as primary on-call, humans as secondary escalation

**Building full projects:**
- Browser project: 1-week agent run, billions of tokens, tens of thousands of dollars in compute → produced a working (not production-ready) browser
- Harness: recursive planner → sub-planners → workers

**No human-written code:**
- Engineers write detailed, verifiable specs (implementation plan + evaluation suite)
- All code generated by agents

### Model Specialization
| Role | Best Model |
|------|-----------|
| Planning/orchestration | OpenAI |
| Computer use / multi-modal | Gemini, Anthropic |
| UI creation | Anthropic |
| Simple subtasks | Faster, cheaper models |

### Multi-Agent Architecture
- Planner → sub-planners → workers (recursive hierarchy)
- Each level bounds token budget to avoid train-time/test-time mismatch
- Outer planner: ~100K tokens; workers: bounded subtasks
- "Multi-agent" solves the problem of single agents falling apart at tens of millions of tokens

### Automations
- Issue tracker: agents propose fixes per issue
- On-call: agents investigate pages, propose solutions (single-click fix)
- Training: agents monitor runs, flag anomalies, prevent crashes
- Code review + security: agents find vulnerabilities in PRs

### Internal Metrics (GTC 2026)
- 30% of merged PRs from cloud agents (as of Feb 2026)
- Video rendering refactor: React → Rust, 25x faster, 8-hour agent run
- 10,000-line PR for network policy controls
- Scaling engineering 3x in 2026 — not cutting headcount despite AI productivity gains

### Engineer's New Role
- Write detailed specs (the new "prompt engineering")
- Product taste — hardest for models to learn
- Architecture and infrastructure decisions
- "Don't lose to slop" — maintain quality standards against velocity pressure
- Hold entire codebase at higher abstraction level, not individual functions

### Cursor as R&D Cloud
- Old clouds = "cost of goods sold cloud" (infrastructure)
- Cursor = "R&D cloud" helping enterprises build more ambitious software

See also: [[concepts/self-driving-codebases]], [[concepts/coding-agents/async-coding-agents]]

## Forward Deployed Engineering (FDE) Team (July 2026)

Cursor's **Forward Deployed Engineering (FDE)** team, led by VP **Pauline Brunet**, works directly with enterprise customers to implement agents across the entire software development lifecycle. The FDE team is a key vehicle for Cursor's "AI Software Factory" vision.

**Team growth**: Brunet aims to grow the team 10× by end of 2026. Hiring criteria: software engineers with 5+ years experience and customer-facing deployment background (prior companies include Spotify, Rippling, Palantir).

**How FDEs operate**: Unlike traditional support or professional services, FDEs embed in customer systems, customize deployments around specific workflows, and work across financial services, telecommunications, software, and semiconductor industries. They help transformation leaders create an AI software factory covering plan → design → write → test → deploy → maintain.

**Three enterprise adoption phases:**
1. **Early adopters** (10-20% of org) use local/cloud agents individually — already happening
2. **Cross-team agents** use long-running agents across teams and processes — requires leadership mandate
3. **AI software factory** — automated lifecycle from feature request to production, with issues and product feedback feeding back into the loop

> *"We want to help customers across the entire lifecycle. You should be able to say, 'Here is the feature I want to develop,' and then have long-running agents work with you across every step."* — Pauline Brunet

**Local vs cloud adoption**: Local agents remain self-service (desktop app/CLI), while cloud agents enable persistent background task execution. The next frontier is departmental-scale agent workflows (e.g., a QA agent applying consistent process across teams).

References: [Latent Space: How Cursor deploys AI inside the enterprise](https://open.substack.com/pub/swyx/p/cursor-forward-deployed-engineers) — July 2026

---

## Cursor for iOS (June 2026)

Cursor launched an iOS app bringing always-on cloud agents to mobile devices. Key capabilities:

- **Always-on cloud agents**: Cloud agents remain accessible and manageable from iPhone/iPad
- **Remote control**: Trigger agent runs, review PR diffs, and monitor agent progress from phone
- **PR diff notifications**: Push notifications alert when cloud agents complete PRs, with diff summaries delivered to the device

## Agent Swarm Model Economics (July 2026)

Cursor published detailed findings on their evolved **agent swarm architecture**, demonstrating significant improvements over earlier swarm implementations. The new system was benchmarked by rebuilding SQLite in Rust from documentation alone (835-page manual, no source code, no test suite, no internet access).

### Planner-Worker Architecture
- **Planner agents** use frontier models (GPT-5.5, Opus 4.8, Fable 5) for task decomposition and design decisions
- **Worker agents** use faster/cheaper models (Composer 2.5) for execution
- Context efficiency: planners never see low-level details, workers never see the overall plan — analogous to Coase's theory of the firm

### Key Results (New vs Old Swarm, Grok 4.5)
| Metric | Old Swarm | New Swarm |
|--------|-----------|-----------|
| Merge conflicts (4h) | 70,000+ | <1,000 |
| Rust crates | 54 (3 duplicate SQL packages) | 9 (stable) |
| Code to complete (Fable 5) | 64,305 LOC | 9,908 LOC |
| Commits/sec (peak) | ~1,000/hour | ~1,000/second |

### Model Economics
- Workers consume 69-90%+ of tokens but cost is dominated by planner pricing
- Opus 4.8 planner: ~2/3 of cost despite tiny token share; Composer 2.5 worker: ~1/3 despite bulk
- Hybrid configs (frontier planner + cheap worker) achieve comparable quality at dramatically lower cost

### Custom VCS
Built a bespoke version control system to handle 1,000 commits/sec throughput — standard Git locking insufficient.

### Field Guide (Stigmergy)
Agents create and maintain a shared context folder (`Field Guide`) — index.md auto-injected at start. Agents decide what to record; only constraint is line limit. Inspired by biological stigmergy (ant pheromone trails).

### Output
- [github.com/cursor/minisqlite](https://github.com/cursor/minisqlite) — Rust SQLite from Opus 4.8 single run
- Blog: [Agent Swarm Model Economics](https://cursor.com/ja/blog/agent-swarm-model-economics) (July 2026)

See: [[concepts/multi-agents/cursor-agent-swarm-architecture]]

## Fast Regex Search Research (March 2026)

Cursor published a deep technical post, "[Fast regex search: indexing text for agent tools](https://cursor.com/blog/fast-regex-search)" (research author Vicent Marti), describing how it indexes source code so agent grep/regex lookups return candidates in milliseconds instead of scanning every file. See [[concepts/code-search-indexing]] for the full concept page.

Key points:
- **Problem**: agent harnesses default to ripgrep, which scans all files; on large Enterprise monorepos `rg` invocations routinely exceed 15s, stalling agent workflows. Grep is one of the few agent operations whose latency scales with repo size.
- **Technique**: n-gram inverted indexes (Zobel/Moffat/Sacks-Davis 1993; Russ Cox 2012) with trigram decomposition; explores suffix arrays; uses **sparse n-grams** (variable-length, deterministic CRC32-weighted — same family as ClickHouse regex and GitHub Code Search) with `build_all` at index time and `build_covering` at query time.
- **Deployment**: indexes are built and queried **client-side** (unlike server-side semantic indexes) — freshness (agent reads its own writes), latency (Composer's high TPS makes roundtrips costly), and privacy. Sync based on a Git commit; two-file layout: postings file on disk + mmap'd sorted hash→offset lookup table with binary search.
- **Results**: "instant grep" with Composer 2 creates a qualitative difference for agentic workflows, especially bug investigation in large repos (chromium examples); complements semantic indexes which handle meaning-based queries.

Source: `raw/articles/2026-05-10_cursor_fast-regex-search.md`

## AIUC-1 Agent Security Certification (Aug 2026)

Cursor announced (Aug 13, 2026) that it is the first product to earn **AIUC-1 certification** — a new standard for AI agent security, safety, and reliability combining an organizational-controls audit with adversarial testing of the product itself.

Key details:
- **Standard**: developed with 100+ Fortune 500 CISOs; technical contributions from MITRE, Cloud Security Alliance, and Stanford; operationalizes NIST AI RMF, MITRE ATLAS, and OWASP agentic threat taxonomy into testable requirements
- **Coding-agent areas**: secrets protection, secure code generation, MCP security, agent identity and permissions
- **Testing**: independent audit by Schellman (first authorized AIUC-1 auditor; ANAB-accredited ISO 42001 body) + thousands of adversarial scenarios across two rounds, exercising rules, hooks, and Auto-review in a representative enterprise configuration covering IDE and cloud agent surfaces
- **Outcome**: Cursor passed with its safeguards holding under both benign and adversarial conditions; full report on trust.cursor.com
- **Cadence**: retest at least quarterly, full audit annually; the standard itself updates quarterly, so the bar rises over time
- **Positioning**: complements SOC 2 Type II, pen testing, bug bounty, and ISO 27001/42001 work; Cursor noted "70% of the Fortune 500 use Cursor" as the enterprise evidence base for why agent-behavior certification matters

See [[concepts/agent-security-certification]] for the concept page on AIUC-1 and its significance for agent adoption.

Source: raw/articles/2026-08-18_cursor_aiuc-1.md

## Agent SDK — Agents Defined as Code (Oct 28, 2026)

Cursor released the **Agent SDK**, the internal framework behind its managed agents (Bugbot, Security Reviewer, Rollouts), opened to customers: define agents in code, manage them like any software project, `agent-sdk deploy` to Cursor infrastructure in one command.

- **Event-driven team agents**: respond to PR events from GitHub/GitLab/Bitbucket, risk-assess changes, route to teams, approve per policy; also compliance workflows and incident investigation.
- **Internal case study**: `kb-reviewer` built in ~a day — every PR in the main codebase checked against a lessons-learned knowledge base; flags changes contradicting a recorded lesson and cites the note.
- **Multi-agent**: hand off tasks to specialized agents with their own tools/sessions, or fan out to parallel subagents.
- **Evals & event replay** built in — the pitch to PGA Tour, which runs its "software development factory" entirely on the SDK.
- **Positioning**: direct entry into the Anthropic Claude Agent SDK / OpenAI Agents SDK category from an IDE vendor; the managed-agent frameworks race now has three infrastructure bets (note: same week saw [[entities/palo-alto-networks]]' Portkey-based AI Gateway play on the enterprise side).

Source: `raw/articles/cursor.com--agent-sdk--3d9f4b18.md` ([HN 132pts](https://news.ycombinator.com/item?id=50273731))

## Sources

- [AINews: Silicon Valley gets Serious about Services](https://open.substack.com/pub/swyx/p/ainews-silicon-valley-gets-serious) — May 6, 2026
- [Cursor Series D Blog Post](https://cursor.com/blog/series-d) — November 2025
- [CNBC: Cursor raises $2.3B at $29.3B valuation](https://www.cnbc.com/2025/11/13/cursor-ai-startup-funding-round-valuation.html) — November 13, 2025
- [Paraform Talent Density Index](https://www.paraform.com/talent-density-index) — April 2026
- [Business Insider: Inside Cursor's hiring strategy](https://www.businessinsider.com/cursor-interview-process-no-ai-on-site-project-coding-tool-2025-6) — June 2025
- [Latent Space Podcast: Cursor's Third Era — Cloud Agents](https://substack.com/redirect/8f8889e4-2fc6-4c7d-bd26-1e18bb34e4c2) — Apr 15, 2026 (swyx × Jonas × Samantha, 950-line transcript)
- [NVIDIA GTC 2026: Building Towards Self-Driving Codebases](https://www.youtube.com/watch?v=2Fp3jIrFTMo) — Apr 12, 2026 (Aman Sanger, 37:48)
