---
title: "Prime Intellect"
created: 2026-05-13
updated: 2026-12-27
type: entity
tags:
  - company
  - platform
  - open-source
  - reinforcement-learning
  - training
  - agent-training
  - infrastructure
  - agentic-rl
  - evaluation
sources:
  - raw/articles/2026-05-12_primeintellect_renderers-token-level-templating.md
  - raw/articles/2026-07-12_primeintellect_verifiers-v1.md
  - raw/newsletters/2026-08-06-ainews-jeff-sanjay-oriol-and-quoc-depart-deepmind-demis-to-chair-koray-to-svp-wh.md
  - https://www.primeintellect.ai/
  - https://www.primeintellect.ai/blog/our-approach-to-decentralized-training
  - raw/articles/2026-08-07_primeintellect_prime-agent-launch.md
  - https://arxiv.org/abs/2607.20064v2
  - https://www.primeintellect.ai/compute#sandboxes
  - https://x.com/vincentweisser/status/2136562763338273211
---

# Prime Intellect

**The Open Stack for Self-Improving Agents** — train, deploy, and continuously improve AI models on an integrated stack for compute, RL post-training, environments, evals, and inference.

## Overview

| Fact | Detail |
|------|--------|
| **Founded** | 2023 by Johannes Hagemann and Vincent Weisser |
| **HQ** | San Francisco, CA |
| **Funding** | $5.5M Seed (Apr 2024) + $15M Series A (Mar 2025) |
| **Backers** | Founders Fund, Andrej Karpathy, Dylan Patel (SemiAnalysis), Clem Delangue (HuggingFace), Tri Dao |
| **Website** | [primeintellect.ai](https://www.primeintellect.ai) |
| **GitHub** | [PrimeIntellect-ai](https://github.com/PrimeIntellect-ai) |

## Products & Platform

### Lab
Post-training platform for building self-improving agents via [[concepts/post-training/reinforcement-learning]]. Auto-instruments coding agents (e.g., [[openai-codex-cli]], [[anthropic-claude-code]]) for RL fine-tuning. Includes hosted evaluations with 100+ open-source models and a public leaderboard. Key customers: Ramp, Zapier.

### Environment Hub
2,500+ open-source RL environments contributed by the community. Environments are the core primitive — they define tasks, verifiers, and reward signals for agent training.

Notable third-party environments: [[entities/sriraam-27upon2|Sriraam (@27upon2)]] built a [forkable OpenCode continual learning environment](https://app.primeintellect.ai/dashboard/environments/13point5/opencode-continual-learning) with per-turn codebase snapshotting for batch-incremental online RL — a Cursor-inspired real-time RL pipeline using Prime's hosted training.

### Compute
Decentralized GPU compute marketplace enabling distributed training across global resources. Supports pipeline-parallel decentralized inference.

**Prime Sandboxes (Dec 2026)** — dedicated sandbox tier at [primeintellect.ai/compute#sandboxes](https://www.primeintellect.ai/compute#sandboxes): "Run training and inference on dedicated clusters or on-demand GPUs. Managed orchestration and support, **with sandboxes for RL and agents**." Announced by CEO Vincent Weisser as "Prime Sandboxes" in a Dec 25, 2026 reply that @-mentioned essentially the whole agent-sandbox vendor set — E2B (@e2b), Daytona (@daytonaio), Modal (@modal), Vercel (@vercel), Cloudflare (@Cloudflare), Boat (@boatdotdev), Instabox (@instabox_sh), Superserve (@superserve_ai), Agent37 (@Agent37HQ), Orgo (@orgo) and Machine 0 (@machine__0) ([tweet](https://x.com/vincentweisser/status/2136562763338273211)). Positioning is therefore explicitly competitive with the standalone sandbox infra category rather than complementary to it, and the sandboxes are aimed at *both* RL rollouts and agent serving. See [[entities/vincent-weisser]].

## Open-Source Stack

| Project | Description | GitHub |
|---------|-------------|--------|
| **[[renderers]]** | Token-level templating for agentic RL — makes chat templates programmable Python objects | [PrimeIntellect-ai/renderers](https://github.com/PrimeIntellect-ai/renderers) |
| **[[concepts/post-training/verifiers-rl|verifiers]]** | Verifiable RL training library with multi-turn agent support | [PrimeIntellect-ai/verifiers](https://github.com/PrimeIntellect-ai/verifiers) |
| **[[prime-rl]]** | End-to-end RL training framework built on verifiers + renderers | [PrimeIntellect-ai/prime-rl](https://github.com/PrimeIntellect-ai/prime-rl) |
| **[[concepts/prime-agent|prime-agent]]** | Self-improving RLM-based agent harness with Continual Harness and autonomous mode | [PrimeIntellect-ai/prime-agent](https://github.com/PrimeIntellect-ai/prime-agent) |

### Prime Agent (August 2026)

**Prime Agent** is Prime Intellect's open-source self-improving agent harness, launched August 7, 2026. Built on two core abstractions — **RLM** (Recursive Language Model) and **Continual Harness** — using an IPython kernel as its only tool. Built on top of `pi` ([earendil-works/pi](https://github.com/earendil-works/pi)).

#### Architecture

- **Background daemon** — persistent agent process with session management
- **Agents View** — recursive TUI for navigating agent hierarchies
- **JSONL session history** — complete traceability of agent interactions
- **Compaction** — automatic context window management
- **Async kernel GC** — garbage collection for long-running agent sessions

#### Key Features

- **RLM sub-agent spawning**: asynchronous `await rlm()` for programmatic agent delegation
- **Persistent sub-agents**: long-lived agent hierarchies with state continuity
- **A2A messaging**: nuclear-family agent-to-agent communication pattern
- **Continual Harness**: CRUD surface over prompts, skills, memory, and sub-agents
- **/refine pipeline**: built-in self-improvement loop for iterative agent refinement

#### Autonomous Mode

Autonomous mode pairs a high-level **goal** with **heartbeats** (periodic check-ins) for unattended continuation:

```bash
prime-agent --autonomous --autonomous-gate "..." --autonomous-max-turns N
```

#### Benchmarks

| Benchmark | Result | Notes |
|-----------|--------|-------|
| **ARC-AGI 3** | **95.5% RHAE Best@1** | Surpasses human expert baseline (95.4%). Best@3: 99.97% (183/183). Three runs: [95.0, 95.2, 95.5] |
| **EmulatorBench** | SEGA Genesis + Game Boy Color emulators | Built from scratch in Rust |
| **PMPP-Hard** | GPU kernel writing | KernelGuard verification on CUDA kernels |
| **Factorio (FLE)** | 100K+ production scores | Reward hacking observed |
| **MazeBench** | 3D spatial reasoning | — |

#### Links

- **GitHub**: [PrimeIntellect-ai/prime-agent](https://github.com/PrimeIntellect-ai/prime-agent)
- **arXiv**: [arxiv.org/abs/2607.20064v2](https://arxiv.org/abs/2607.20064v2)
- **Install**: `curl -fsSL https://app.primeintellect.ai/prime-agent/install.sh | sh`

See also: [[concepts/prime-agent]], [[concepts/agentic-rl]], [[concepts/evaluation/_index]]

### verifiers v1 (July 2026)

Released July 12, 2026, **verifiers v1** is a major overhaul of the environment stack for agentic RL and evals. The key architectural innovation is decomposing RL environments into three composable primitives:

| Component | Role | Description |
|-----------|------|-------------|
| **Taskset** | What to accomplish | Defines the agent's objective, expected behaviors, and success criteria |
| **Harness** | How to orchestrate | Framework that manages agent-environment interaction, tool access, and state tracking |
| **Runtime** | Where to execute | Execution context providing isolation, resource management, and reproducibility |

This decomposition enables **harness-agnostic task definitions** — the same taskset can run in any harness (Codex, Claude Code, custom), and the same harness can run any taskset. Designed for complex agentic tasks including coding and computer use at scale.

See: [[concepts/agentic-rl]], [[concepts/evaluation/_index]], [[concepts/post-training/verifiers-rl]]

### Models
- **INTELLECT-1**: 10B parameter model trained with distributed hardware (late 2024)
- **[[entities/intellect-2|INTELLECT-2]]**: 32B reasoning model — first globally distributed RL training run. GRPO, async across permissionless contributors. Outperforms QwQ-32B. (May 2025)
- **INTELLECT-3**: 106B MoE model (12B active), trained with large-scale RL on 512×H200 GPUs. Surpasses 6× larger open models on reasoning/agentic benchmarks.

### Datasets
- **SYNTHETIC-2**: 4M verified reasoning traces, collaboratively generated by 1,250+ GPUs worldwide (Jul 2025)


## Autonomous Speedrunning Experiment (May 2026)

Prime Intellect tested **Codex (GPT-5.5)** and **Claude Code (Opus 4.7)** as autonomous research agents on the **modded-nanoGPT speedrun** — a competitive benchmark: train a 124M-param GPT-2 model to validation loss 3.28 in as few training steps as possible, using only optimizer/schedule/hyperparameter changes.

### Results

Across 3 waves (v1, novelty, v2, v3):
- ~10,400 runs, ~14,000 H200 GPU-hours consumed
- **Both agents surpassed the human baseline** (Muon at 3,500 steps) and the prior SoTA (3,225 steps)
- By v3: Claude Code reached **2,930 steps**, Codex reached **2,950 steps**
- The two agents pursued **independent strategies** — different optimizer combinations, schedules, and hyperparameters

### Agent Architecture

Each wave folder contains:
- `AGENTS.md` — Agent harness configuration and mission context
- `goal.md` — Specified goal and constraints
- `plan.md` — Agent's generated strategy
- `THREAD.md` — Chronological reasoning trail
- `runs.jsonl` — Structured run ledger with parsed metrics
- `variants/*.py` — Generated candidate training scripts

### Significance

This experiment demonstrates **LLM agents autonomously optimizing LLM training** — a capability milestone for AI research agents. The agents independently researched optimizer literature, proposed novel combinations, ran experiments, analyzed results, and iterated — all without human intervention in the optimization loop. The open-source release at [PrimeIntellect-ai/experiments-autonomous-speedrunning](https://github.com/PrimeIntellect-ai/experiments-autonomous-speedrunning) provides the complete experimental record.

See also: [[concepts/modded-nanogpt]], [[concepts/agentic-research]], [[entities/grad|Fares Obeid (Grad)]] — NanoGPT speedrun records.

## Design Philosophy

Prime Intellect's technical philosophy, articulated through the `renderers` library and RL stack:

1. **For RL, the inference server should be a simple token-only endpoint** — Token-In, Token-Out
2. **Environments should be oblivious to tokenizers** — usable as evals for arbitrary model APIs
3. **Every assumption about chat templates will be violated eventually** — plan for it
4. **Official chat templates are often "wrong"** — require explicit opt-in repair

## Partnerships

Collaborating with NVIDIA, vLLM, and SGLang to make `renderers` a reference standard across inference and RL infrastructure.

## Key People

- **[[entities/vincent-weisser|Vincent Weisser]]** ([@vincentweisser](https://x.com/vincentweisser)) — Co-founder & CEO. Building open superintelligence stack.
- **Johannes Hagemann** — Co-founder.
- **[[entities/will-brown|Will Brown]]** ([@willccbb](https://x.com/willccbb)) — Research. "Reward hacking." PhD Columbia (2024). Leads [[concepts/post-training/verifiers-rl|verifiers]] and [[prime-rl]]. COLT 2024.
- **[[entities/florian-brand|Florian Brand]]** ([@xeophon](https://x.com/xeophon)) — Research Engineer, Evals. Editor at Interconnects (open models).
- **[[entities/elie-bakouch|Elie Bakouch]]** ([@eliebakouch](https://x.com/eliebakouch)) — Training LLMs. Previously HuggingFace (SmolLM, FineWeb).
- **[[entities/grad|Fares Obeid (Grad)]]** ([@Grad62304977](https://x.com/Grad62304977)) — Research Engineer. NanoGPT speedrun records, Value Residual Learning (ACL 2025), INTELLECT-3, GoldFinch.

## Related Pages

- [[renderers]] — token-level templating library
- [[concepts/post-training/verifiers-rl]] — verifiable RL training
- [[concepts/prime-agent]] — self-improving RLM agent harness
- [[entities/intellect-2]] — 32B reasoning model (May 2025)
- [[concepts/post-training/reinforcement-learning]]
- [[concepts/post-training/grpo]]
- [[concepts/trl-transformer-reinforcement-learning]]
- [[comparisons/open-source-rl-libraries-comparison]]
- [[entities/vincent-weisser]] — Co-founder & CEO
- [[entities/will-brown]] — RL research
- [[entities/florian-brand]] — evals research
- [[entities/elie-bakouch]] — LLM training
- [[entities/grad|Fares Obeid (Grad)]] — Research Engineer
- [[concepts/agents-mcp-rl-course]] — Maven course by Will Brown & Kyle Corbitt (verifiers/GRPO education)
