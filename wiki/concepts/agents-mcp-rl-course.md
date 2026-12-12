---
title: "Production-Ready Agent Engineering: From MCP to RL"
type: concept
created: 2026-06-10
updated: 2026-08-01
tags:
  - ai-agents
  - reinforcement-learning
  - mcp
  - ai-agent-engineering
  - education
  - training
  - agentic-rl
  - evaluation
  - context-engineering
  - tool
  - reward-engineering
sources:
  - raw/articles/2026-06-10_maven_agents-mcp-rl-course-overview.md
  - raw/articles/2025-06-10_willbrown_build-your-own-research-agent-lightning.md
  - raw/articles/2025-06-10_willbrown_training-agents-with-rl-lightning.md
  - raw/articles/2025-06-19_willbrown_agents-mcp-rl-lesson2.md
  - raw/articles/2025-06-19_willbrown_agents-mcp-rl-lesson2-raw-transcript.md
  - raw/articles/2025-06-24_willbrown_agents-mcp-rl-lesson3.md
  - raw/articles/2025-06-26_willbrown_agents-mcp-rl-lesson4.md
  - raw/articles/2025-06-27_kylecorbitt_agents-mcp-rl-office-hours.md
  - raw/articles/2025-07-02_kylecorbitt_agents-mcp-rl-lesson5.md
  - raw/articles/2025-07-03_kylecorbitt_agents-mcp-rl-lesson6.md
  - raw/articles/2026-06-10_semianalysis_scaling-rl-environments-reward-hacking.md
  - raw/articles/2024-10-11_corbt_founders-guide-to-fine-tuning.md
  - raw/articles/2024-10-28_corbt_hacker-news-rlhf-part1.md
  - raw/articles/2024-12-30_corbt_openai-reinforcement-fine-tuning.md
  - raw/articles/2025-01-14_corbt_deterministic-vs-freeform-tasks.md
  - raw/articles/2025-04-14_corbt_art-trainer-new-rl-trainer.md
  - raw/articles/2025-04-29_corbt_art-e-mail-agent.md
  - raw/articles/2025-06-06_corbt_reward-hacking-101.md
  - raw/articles/2025-07-11_corbt_ruler-easy-mode-rl-rewards.md
  - https://maven.com/will-brown-kyle-corbitt/agents-mcp-rl
  - https://maven.com/p/193c6f/build-your-own-ai-research-agent
  - https://maven.com/p/c3950c/training-agents-with-reinforcement-learning
  - https://newsletter.semianalysis.com/p/scaling-reinforcement-learning-environments-reward-hacking-agents-scaling-data
---

# Production-Ready Agent Engineering: From MCP to RL

A live, cohort-based training course on **[Maven](https://maven.com/will-brown-kyle-corbitt/agents-mcp-rl)** taught by [[entities/will-brown]] (Research Lead, [[entities/prime-intellect]]) and [[concepts/corbett-kyle-corbitt|Kyle Corbitt]] (CTO, OpenPipe). Covers the full stack of production agent engineering — from tool design via Model Context Protocol to reinforcement learning optimization with GRPO.

**Schedule:** June 17 – July 2025 (2x weekly lectures)
**Time Commitment:** 4–6 hours/week | **Price:** $1,400

## Course Overview

The course bridges the gap between agent prototyping and production-ready agent systems. It covers three major pillars:

1. **Agent Design & Tool Integration** — Modern LLM agent patterns, MCP-based tool building, and research agent implementation
2. **Evaluation & Feedback** — Formulating evaluation metrics that enable learning from reward feedback
3. **RL Optimization** — Applying reinforcement learning (GRPO and related algorithms) to train agents that outperform frontier models on specific tasks

### Learning Objectives

| # | Topic | Description |
|---|-------|-------------|
| 1 | Agent Design Patterns | Choose the right approach for your use case from modern LLM agent architectures |
| 2 | MCP Tool Building | Build portable, reliable tools for agents using Model Context Protocol |
| 3 | Research Agents | Implement research agents with custom format instructions and data access |
| 4 | RL Fundamentals | Understand how reinforcement learning applies to LLM agents |
| 5 | Agentic RL Formulation | Frame agentic tasks as RL problems with proper evaluation metrics |
| 6 | GRPO Training | Use Group-Relative Policy Optimization to train task-specific agents |
| 7 | Holistic Integration | Design production-ready agents end-to-end with RL optimization |

## Instructors

### Will Brown
Research Lead at [[entities/prime-intellect]], leading open-source agentic RL research. Creator of the [verifiers](https://github.com/PrimeIntellect-ai/verifiers) library (~4,000 stars) and the viral GRPO demo gist (1,200+ stars). PhD in Computer Science from Columbia University (multi-agent learning, advisors: Christos Papadimitriou, Tim Roughgarden). Previously ML Researcher at Morgan Stanley and Applied Scientist at AWS. See [[entities/will-brown]] for full profile.

### Kyle Corbitt
CTO of **OpenPipe**, the RL post-training company that helps companies train custom models optimized for their specific tasks. Previous ML experience at Y Combinator and Google. See [[concepts/corbett-kyle-corbitt]] for details.

## Companion Resources

| Resource | Description |
|----------|-------------|
| [ai-agent-engineering](https://github.com/willccbb/ai-agent-engineering) | Course files (71+ stars) |
| [research-agent-lesson](https://github.com/willccbb/research-agent-lesson) | "Build Your Own AI Research Agent" lesson files |
| [prod_agents.ipynb](https://github.com/willccbb/agent-engineering/blob/main/lectures-1-through-4/lec2-prod-agents/prod_agents.ipynb) | Lesson 2 notebook: production-grade agent patterns |
| [evals_optimization.ipynb](https://github.com/willccbb/agent-engineering/blob/main/lectures-1-through-4/lec3-evals-optimization/evals_optimization.ipynb) | Lesson 3 notebook: evals, SFT, and GRPO |
| [grpo_intro.ipynb](https://raw.githubusercontent.com/willccbb/agent-engineering/refs/heads/main/lectures-1-through-4/lec4-rl/grpo_intro.ipynb) | Lesson 4 notebook: multi-armed bandit + GRPO batch demo |
| [grpo_details.ipynb](https://raw.githubusercontent.com/willccbb/agent-engineering/refs/heads/main/lectures-1-through-4/lec5-grpo-details/grpo_details.ipynb) | Lesson 5.5 notebook: GRPO infrastructure + implementation details |
| [verifiers](https://github.com/PrimeIntellect-ai/verifiers) | RL environment library for training and evaluating LLMs |
| [mcp-client-server](https://github.com/willccbb/mcp-client-server) | MCP Server that's also an MCP Client |

## Lightning Lessons (Pre-Course Workshops)

Free, standalone workshops offered before the main course cohort begins. Each focuses on a single topic and can be watched independently.

| Date | Lightning Lesson | Resources |
|------|-----------------|-----------|
| Jun 10 | [[raw/articles/2025-06-10_willbrown_build-your-own-research-agent-lightning\|Build Your Own AI Research Agent]] (Will Brown) | [[transcripts/2025-06-10_willbrown_build-your-own-research-agent-notebook\|Notebook]] · [GitHub](https://github.com/willccbb/agent-engineering/blob/main/lightning-lessons/agents.ipynb) · [Maven](https://maven.com/p/193c6f/build-your-own-ai-research-agent) |
| Jun 10 | [[raw/articles/2025-06-10_willbrown_training-agents-with-rl-lightning\|Training Agents with Reinforcement Learning]] (Will Brown) | [[transcripts/2025-06-10_willbrown_training-agents-with-rl-notebook\|Notebook]] · [GitHub](https://github.com/willccbb/agent-engineering/blob/main/lightning-lessons/search.ipynb) · [Maven](https://maven.com/p/c3950c/training-agents-with-reinforcement-learning) |

### Lightning Lesson 1: Build Your Own AI Research Agent

A ~75-minute workshop building a deep research agent from scratch. Covers:
- Agent definitions (LLM + tool calls in a while loop)
- V1 agent: regex-based XML parsing with search/fetch tools
- V2 agent: sub-models as tools (helper models for bulk reading)
- MCP crash course: client/server architecture, standardized tool interface
- Deep research via Claude Code with MCP servers
- Evaluating agent output and connecting to RL reward signals

**Key takeaway:** Agents and RL are two sides of the same coin. Building agents from scratch (without frameworks) teaches the core loop that RL optimizes.

### Lightning Lesson 2: Training Agents with Reinforcement Learning

A ~65-minute workshop bridging agent building and RL training. Builds a **Wikipedia search agent** end-to-end:
- Local search tools (ChromaDB + embeddings) for deterministic evaluation
- Synthetic QA dataset generation (trivia-style, GPT-4.1 Mini)
- Baseline evaluation with LLM judges via [verifiers](https://github.com/PrimeIntellect-ai/verifiers)
- Live GRPO training — group-relative advantage computation, no critic model needed
- Case study: Wordle-playing agent

**Key takeaway:** RL gives you tools for actually improving agent models to be performant and cost-effective without relying on closed-source APIs. GRPO is sample-efficient — training takes hours, not days.

## Lecture Schedule

The course runs 3 weeks with 6 lectures (Tuesdays & Thursdays). Lecture transcripts will be added as they become available.

| Date | Lecture | Transcript |
|------|---------|------------|
| Jun 17 | [[transcripts/2025-06-17_willbrown_agents-mcp-rl-agent-patterns-lecture\|Lesson 1: Agent Patterns & Principles]] | [[raw/articles/2025-06-17_willbrown_agents-mcp-rl-lesson1\|Summary]] |
| Jun 19 | [[transcripts/2025-06-19_willbrown_agents-mcp-rl-lesson2-lecture\|Lesson 2: MCP + Production-Grade Agents]] | [[raw/articles/2025-06-19_willbrown_agents-mcp-rl-lesson2\|Summary]] · [[raw/articles/2025-06-21_willbrown_agents-mcp-rl-lesson2-repeat\|Repeat]] |
| Jun 21 | [[raw/articles/2025-06-21_willbrown_agents-mcp-rl-office-hours-week1\|Office Hours (Week 1)]] | *Q&A transcript* |
| Jun 24 | [[transcripts/2025-06-24_willbrown_agents-mcp-rl-lesson3-lecture\|Lesson 3: Agent Evals and Optimization]] | [[raw/articles/2025-06-24_willbrown_agents-mcp-rl-lesson3\|Summary]] |
| Jun 26 | [[transcripts/2025-06-26_willbrown_agents-mcp-rl-lesson4-lecture\|Lesson 4: Introduction to Reinforcement Learning]] | [[raw/articles/2025-06-26_willbrown_agents-mcp-rl-lesson4\|Summary]] |
| Jun 27 | [[transcripts/2025-06-27_kylecorbitt_agents-mcp-rl-office-hours|Office Hours with Kyle Corbitt]] | [[raw/articles/2025-06-27_kylecorbitt_agents-mcp-rl-office-hours|Summary]] |
| Jul 2 | [[transcripts/2025-07-02_kylecorbitt_agents-mcp-rl-lesson5-lecture\|Lesson 5: Formulating Business Problems as RL Tasks]] | [[raw/articles/2025-07-02_kylecorbitt_agents-mcp-rl-lesson5\|Summary]] |
| Jul 3 | [[transcripts/2025-07-03_willbrown_agents-mcp-rl-lesson5-5-lecture\|Bonus Lesson: GRPO Details]] | [[raw/articles/2025-07-03_willbrown_agents-mcp-rl-lesson5-5\|Summary]] |
| Jul 3 | [[raw/articles/2025-07-03_willbrown_agents-mcp-rl-office-hours-week3\|Office Hours (Week 3)]] | *Q&A transcript* |
| Jul 3 | [[transcripts/2025-07-03_kylecorbitt_agents-mcp-rl-lesson6-lecture\|Lesson 6: Training Agents with GRPO]] (Kyle Corbitt) | [[raw/articles/2025-07-03_kylecorbitt_agents-mcp-rl-lesson6\|Summary]] |

## Lesson Summaries

### Lesson 1: Agent Patterns & Principles (Jun 17)

Inaugural lecture establishing the central thesis: RL and agents are two sides of the same coin. Covers model ecosystem (DeepSeek V3, GPT 4.1, Claude Sonnet, Gemini 2.5 Pro), tool calling patterns, structured outputs via Pydantic, and multi-turn state management. Key insight: prioritize tool-use reliability over raw intelligence.

**Transcript:** [[transcripts/2025-06-17_willbrown_agents-mcp-rl-agent-patterns-lecture]] · **Summary:** [[raw/articles/2025-06-17_willbrown_agents-mcp-rl-lesson1]]

### Lesson 2: MCP + Production-Grade Agents (Jun 19)

Bridges prototyping to production. Covers type hints as defense against silent LM output bugs, async processing (`asyncio.gather` + semaphores for ~7-8x speedup), agentic RAG vs prefetch RAG, MCP architecture ("FastAPI but LM-shaped"), logging frameworks (Logfire, Weave, MLflow, Arize), security (sandboxing, codifying patterns as tools), and the N×M→N+M problem MCP solves. Strong stance: A2A is premature, MCP is the standard to build on. Repeat session added: reward hacking, read-only defaults, GRPO/KL penalty details, entropy collapse, structured generation during training, agent evaluation deep dive.

**Transcript:** [[transcripts/2025-06-19_willbrown_agents-mcp-rl-lesson2-lecture]] · **Summary:** [[raw/articles/2025-06-19_willbrown_agents-mcp-rl-lesson2]] · **Repeat:** [[raw/articles/2025-06-21_willbrown_agents-mcp-rl-lesson2-repeat]] · **Notebook:** [prod_agents.ipynb](https://github.com/willccbb/agent-engineering/blob/main/lectures-1-through-4/lec2-prod-agents/prod_agents.ipynb)

### Lesson 3: Agent Evals and Optimization (Jun 24)

The third lecture focuses on **evaluation methodology** as the foundation for RL optimization. Covers the benchmark landscape (Artificial Analysis, BFCL v3, TAO Bench), **model spec** as the starting point for eval design, deterministic evals (format parsing, instruction following via IFEval, set-product test generation), LM judges (calibration across models, pairwise comparison with position bias randomization, confidence intervals), **supervised fine-tuning** (TRL/Axolotl/Unsloth/Torchtune, LoRA vs full fine-tuning, curriculum learning by difficulty sorting), and a deep dive into **GRPO** mechanics (reference models, KL divergence penalty in token space, on-policy vs off-policy tradeoffs, online reference model updates).

**Key insight:** SFT is the gateway to RL — it validates that your task is learnable before expensive RL runs. Write a model spec before writing evals; use deterministic evals first (format, tool calls, instruction following); calibrate LM judges by comparing multiple models; for GRPO, start slow and safe with online reference updates.

**Transcript:** [[transcripts/2025-06-24_willbrown_agents-mcp-rl-lesson3-lecture]] · **Summary:** [[raw/articles/2025-06-24_willbrown_agents-mcp-rl-lesson3]] · **Notebook:** [evals_optimization.ipynb](https://raw.githubusercontent.com/willccbb/agent-engineering/refs/heads/main/lectures-1-through-4/lec3-evals-optimization/evals_optimization.ipynb)

### Lesson 4: Introduction to Reinforcement Learning (Jun 26)

Bridges RL theory and LLM agent training. Will Brown delivers a crash course on RL fundamentals — MDPs, policy gradient, advantage estimation — through a **multi-armed bandit demonstration** (100-action single-turn game), then maps these concepts directly to LLM token generation (state = context, action = next token, policy = next-token distribution). Introduces GRPO mechanics: group = multiple rollouts per prompt, advantage = reward normalized within group. Kyle Corbitt follows with a live-coding session building **Art E** — an agentic RAG email search agent using SQLite + FTS5, demonstrating tool design patterns (wrapper functions), agent loop architecture, synthetic QA data generation, and benchmarking methodology. Key result: agentic keyword search significantly outperforms vector RAG. Sets up GRPO training for the next lesson.

**Key insight:** RL is finicky — small changes in learning rate/batch size cause dramatically different outcomes. The LLM-as-policy mapping is natural but requires careful tool design as a foundation before RL can converge.

**Transcript:** [[transcripts/2025-06-26_willbrown_agents-mcp-rl-lesson4-lecture]] · **Summary:** [[raw/articles/2025-06-26_willbrown_agents-mcp-rl-lesson4]] · **Notebook:** [grpo_intro.ipynb](https://raw.githubusercontent.com/willccbb/agent-engineering/refs/heads/main/lectures-1-through-4/lec4-rl/grpo_intro.ipynb)

### Office Hours with Kyle Corbitt (Jun 27)

Unscripted Q&A session. Deep dives on: reward hacking mitigation (iterative process, LM judge patching, checkpoint rollback), RLHF workflow for low-volume human feedback (sales quoting agent use case), custom reward model training (HN title predictor — Llama 3.1 8B, log-score prediction, Liger Kernel), RL vs prompt engineering decision criteria, agent framework tradeoffs, jailbreaking via SFT (~10 examples usually sufficient).

**Key insight:** "Much more bullish on not needing to do any of this stuff" — ungrounded LM judges work well as reward models for many tasks. For human feedback, start with context extraction before thinking about RL.

**Transcript:** [[transcripts/2025-06-27_kylecorbitt_agents-mcp-rl-office-hours]] · **Summary:** [[raw/articles/2025-06-27_kylecorbitt_agents-mcp-rl-office-hours]]

### Lesson 5: Formulating Business Problems as RL Tasks (Jul 2)

Kyle Corbitt delivers a live-coding lecture completing the agent → RL pipeline. Refactors the email agent into a scenario-based architecture with a `return_final_answer` tool for structured output (answer + source message IDs). Builds an LM-as-judge reward signal with iterative prompt engineering, parallelized benchmarking with Weave tracing, then implements the full GRPO training loop using OpenPipe's ART framework: `TrainableModel` (Qwen 2.5 14B), `LocalBackend` with vLLM, trajectory groups (4 rollouts per scenario), and `model.train()` weight updates. Launches remote H100 training via SkyPilot. Key findings: 4 rollouts per group (smaller than typical) works well, temperature 1 is mandatory, reward std dev collapse indicates output saturation. Will Brown previews Lecture 5.5 notebook covering GRPO infrastructure details (VRAM math, tool call masking, KL penalties, dynamic sampling, VinePPO).

**Transcript:** [[transcripts/2025-07-02_kylecorbitt_agents-mcp-rl-lesson5-lecture]] · **Summary:** [[raw/articles/2025-07-02_kylecorbitt_agents-mcp-rl-lesson5]] · **Notebook:** [grpo_details.ipynb](https://raw.githubusercontent.com/willccbb/agent-engineering/refs/heads/main/lectures-1-through-4/lec5-grpo-details/grpo_details.ipynb)

### Bonus Lesson: GRPO Details (Jul 3)

Will Brown delivers a survey-style lecture on GRPO implementation details and the RL infrastructure ecosystem. Covers VRAM napkin math (10× model size rule, AdamW optimizer memory), PPO vs GRPO tradeoffs (critic model elimination, memory savings), GPU architecture patterns (swapping/ART vs overlapping/Verifiers, vLLM LoRA hot-swap), async RL (off-policy staleness, multi-turn async inference via vLLM micro-batching), key GRPO gotchas (beta=0 safe with LoRA, temperature 1 mandatory, reward std dev collapse), frontier research directions (VinePPO tree search, REINFORCE batch approach, think token removal, test-time training, LM-as-judge tournaments for non-verifiable domains), and RL-as-a-service skepticism (GPU market rates, service evaluation criteria).

**Transcript:** [[transcripts/2025-07-03_willbrown_agents-mcp-rl-lesson5-5-lecture]] · **Summary:** [[raw/articles/2025-07-03_willbrown_agents-mcp-rl-lesson5-5]] · **Notebook:** [grpo_details.ipynb](https://raw.githubusercontent.com/willccbb/agent-engineering/refs/heads/main/lectures-1-through-4/lec5-grpo-details/grpo_details.ipynb)

### Lesson 6: Training Agents with GRPO — Experiment Iteration & Advanced Reward Design (Jul 3)

Final lecture. Kyle Corbitt covers practical experimentation patterns for RL training. Fixes the training bug from Lesson 5 (indentation error), then demonstrates ART's experiment registry pattern (`RunConfig` + `all_experiments.py` + `model_copy()` branching + SkyPilot parallel runs). Key findings: (1) **simple binary rewards converge faster** than complex partial-credit rewards while reaching similar final accuracy; (2) **LM-as-judge without ground truth** (O3 comparing 4 rollouts per group) converges faster than ground-truth-based training — a major result for non-verifiable domains; (3) **16–256 training examples are sufficient** — RL does not catastrophically overfit like SFT. Also covers GPU utilization patterns (straggler problem, 30–40 concurrent requests target), SFT vs RL decision criteria, Qwen 3 training template gotchas, and MCP in training loops.

**Transcript:** [[transcripts/2025-07-03_kylecorbitt_agents-mcp-rl-lesson6-lecture]] · **Summary:** [[raw/articles/2025-07-03_kylecorbitt_agents-mcp-rl-lesson6]]

## Included Credits

- $100 in Prime Intellect GPU credits
- $100 in OpenPipe finetuning credits
- 1 year of Weights & Biases Pro

## Ecosystem Context

This course is not just educational content — it is a **strategic onboarding path** into the emerging RL-for-agents ecosystem built around two key platforms:

### Prime Intellect ↔ Verifiers
[[entities/prime-intellect]] provides open-source RL infrastructure for LLMs. The [verifiers](https://github.com/PrimeIntellect-ai/verifiers) library (~4,000 stars) is the core building block — it defines modular RL environments for training and evaluating agents. Will Brown created verifiers and leads its development. The course teaches the **background knowledge needed to use verifiers effectively**: environment construction, reward shaping, GRPO training loops, and multi-turn agent evaluation. Students receive $100 in Prime Intellect GPU credits to practice with real infrastructure.

### [[entities/openpipe|OpenPipe]] ↔ RL Post-Training
**OpenPipe** (Kyle Corbitt, CTO) provides RL post-training as a service — companies bring their tasks, and OpenPipe trains custom models that outperform frontier APIs on those specific workloads. The course teaches the **evaluation and reward engineering fundamentals** that OpenPipe's customers need to formulate their tasks as RL problems. Students receive $100 in OpenPipe finetuning credits.

### Weights & Biases ↔ Experiment Tracking
W&B Pro (1-year included) provides the **observability layer** — tracking RL training runs, comparing reward curves, and debugging agent behavior. The course integrates W&B as the standard experiment tracking tool.

### The RL-Harness Lifecycle
This course embodies the [[concepts/post-training/rl-harness-lifecycle]] thesis: strong agents emerge from a co-evolutionary cycle between harness engineering and RL training. The course teaches both sides — MCP tool design (harness) and GRPO optimization (RL) — as complementary skills, not separate disciplines.

### Connection to the Broader Ecosystem
- [[concepts/agentic-search]] — Search-as-agent paradigm (related course: [Cheat at Search](https://maven.com/softwaredoug/cheatatsearch))
- [[concepts/post-training/grpo-rl-training]] — The specific RL algorithm taught in this course
- [[concepts/evaluation/_index]] — Evaluation methodology for RL reward signals
- [[concepts/context-engineering|Context Engineering]] — Agent context design patterns (MCP, tool schemas)

## Key Concepts Covered

- [[concepts/agentic-rl]] — Applying RL to train LLM agents
- [[concepts/post-training/grpo-rl-training]] — Group Relative Policy Optimization
- [[concepts/post-training/grpo-infrastructure]] — VRAM math, GPU architecture, LoRA, async RL
- [[concepts/evaluation/reward-engineering]] — Reward function design for agent RL training
- [[concepts/evaluation/lm-as-judge-reward-signal]] — LM-as-judge evaluation methodology for RL rewards (see also [[concepts/evaluation/llm-as-judge]])
- [[concepts/harness-engineering/agent-design-patterns]] — Model selection, tool calling, async patterns
- [[concepts/mcp]] — Model Context Protocol for tool integration
- [[concepts/evaluation/agent-evaluation-methodology]] — Evaluating agent performance for RL reward signals
- [[concepts/context-engineering|Context Engineering]] — Designing effective agent contexts
- [[concepts/reasoning-models]] — Models with extended reasoning capabilities

## Detailed Technical Notes

### Agent Design & Tool Integration (Lessons 1-2)

**Model Selection**: 3-tier strategy — primary models (DeepSeek V3 for cost, GPT 4.1, Claude Sonnet, Gemini 2.5 Pro), helper/sub-models for bulk reading (GPT-4.1 Mini), and reasoner models for complex tasks. Key insight: **prioritize tool-use reliability over raw intelligence**. See [[concepts/harness-engineering/agent-design-patterns]].

**Structured Outputs**: Pydantic models for type safety. Thinking-first ordering for autoregressive models (thinking tokens before tool calls). Chat Completions API recommended over Responses API for portability.

**Async Processing**: `asyncio.gather` + semaphores as default production pattern, yielding ~7-8x speedup. Essential for any production agent.

**MCP Architecture**: "FastAPI but LM-shaped" — solves the N×M→N+M integration problem. Strong stance: A2A is premature, MCP is the standard. See [[concepts/mcp]].

**Security**: Whitelist > blacklist; default to read-only; "You can't fire an LLM." Sandboxing and codifying dangerous patterns as controlled tools.

### Evaluation & Optimization (Lessons 3, Office Hours)

**Model Spec First**: Write a model spec before building evals. Deterministic evals (Python functions for format, tool calls, instruction following) before LM judges.

**SFT as Gateway**: Validates that a task is learnable before expensive RL runs. 1K-10K examples sweet spot. Tools: TRL, Unsloth, Axolotl, Torchtune. LoRA sufficient for most task-specific use cases. Curriculum learning: sort by difficulty, keep "sometimes right, sometimes wrong" problems.

**LM Judge Calibration**: Compare multiple judge models (O3, GPT-4, Claude) for consistency. Pairwise comparison with position bias randomization. Confidence intervals. See [[concepts/evaluation/lm-as-judge-reward-signal]].

**Reward Hacking Mitigation**: Iterative process — observe rollouts → identify hacks (usually "not subtle") → add LM judge penalties → checkpoint rollback. ~10 SFT examples usually sufficient to bypass safety alignment ("pretty superficial"). See [[concepts/evaluation/reward-hacking]].

### RL Training Pipeline (Lessons 4-6)

**LLM-as-Policy Mapping**: State = token sequence so far; Action = next token; Policy = next-token distribution; Reward = eval score. Natural mapping but requires careful tool design as foundation.

**GRPO Batch Structure**: B=4 unique prompts × G=8 rollouts per prompt = 32 total completions per batch. Smaller groups (4 rollouts) work well in practice. Temperature MUST be 1 (mandatory). See [[concepts/post-training/grpo-rl-training]] and [[concepts/post-training/grpo-infrastructure]].

**ART Training Loop**: `TrainableModel` (Qwen 2.5 14B) → `LocalBackend()` (vLLM) → `backend.register(model)` → iterate dataset → `model.train(groups)`. Remote H100 execution via SkyPilot. See [[entities/openpipe]].

**Key Findings**:
- Simple binary rewards converge faster (~90 steps) than complex partial-credit rewards (~300-540 steps), both reaching ~86% accuracy
- LM-as-judge without ground truth (O3 comparing 4 rollouts per group) converges faster than ground-truth-based training — a major result for non-verifiable domains
- 16-256 training examples are sufficient — RL does NOT catastrophically overfit like SFT
- Agentic keyword search significantly outperforms vector RAG for email search

**Practical Recommendations**:
- Start with LoRA on 2× L4/A10 (<$1/hr); iterate on 1B models before scaling
- Simple binary reward first; add complexity only for secondary behaviors
- Monitor reward std dev — collapse near 0 means stop learning
- Filter tasks by difficulty — remove those where model gets 0% or 100%
- DSPy worth exploring for automatic prompt optimization + GRPO integration

## Comparison with Similar Courses

| Course | Platform | Focus | Price |
|--------|----------|-------|-------|
| **This course** | Maven | Agent engineering + RL optimization | $1,400 |
| [Cheat at Search](https://maven.com/softwaredoug/cheatatsearch) | Maven | Search with LLMs and agents | $1,300 |
| [GenAI Handbook](https://genai-handbook.github.io/) | Self-paced | Broad generative AI learning roadmap | Free |

## Related

- [[entities/will-brown]] — Primary instructor
- [[concepts/corbett-kyle-corbitt]] — Co-instructor
- [[entities/prime-intellect]] — Will Brown's organization (verifiers, PRIME-RL)
- [[entities/openpipe]] — Kyle Corbitt's company (ART framework, RL post-training)
- [[raw/articles/2025-06-10_willbrown_build-your-own-research-agent-lightning]] — Lightning Lesson 1: Build Your Own AI Research Agent
- [[transcripts/2025-06-10_willbrown_build-your-own-research-agent-notebook]] — Lightning Lesson 1 notebook walkthrough
- [[raw/articles/2025-06-10_willbrown_training-agents-with-rl-lightning]] — Lightning Lesson 2: Training Agents with RL
- [[transcripts/2025-06-10_willbrown_training-agents-with-rl-notebook]] — Lightning Lesson 2 notebook walkthrough
- [[raw/articles/2025-06-19_willbrown_agents-mcp-rl-lesson2]] — Lesson 2: MCP + Production-Grade Agents
- [[transcripts/2025-06-19_willbrown_agents-mcp-rl-lesson2-lecture]] — Lesson 2 transcript
- [[raw/articles/2025-06-24_willbrown_agents-mcp-rl-lesson3]] — Lesson 3: Agent Evals and Optimization
- [[transcripts/2025-06-24_willbrown_agents-mcp-rl-lesson3-lecture]] — Lesson 3 transcript
- [[raw/articles/2025-06-26_willbrown_agents-mcp-rl-lesson4]] — Lesson 4: Introduction to Reinforcement Learning
- [[transcripts/2025-06-26_willbrown_agents-mcp-rl-lesson4-lecture]] — Lesson 4 transcript
- [[raw/articles/2025-06-27_kylecorbitt_agents-mcp-rl-office-hours]] — Office Hours with Kyle Corbitt
- [[transcripts/2025-06-27_kylecorbitt_agents-mcp-rl-office-hours]] — Office Hours transcript
- [[raw/articles/2025-07-02_kylecorbitt_agents-mcp-rl-lesson5]] — Lesson 5: Formulating Business Problems as RL Tasks
- [[transcripts/2025-07-02_kylecorbitt_agents-mcp-rl-lesson5-lecture]] — Lesson 5 transcript
- [[raw/articles/2025-07-03_willbrown_agents-mcp-rl-lesson5-5]] — Bonus Lesson: GRPO Details
- [[transcripts/2025-07-03_willbrown_agents-mcp-rl-lesson5-5-lecture]] — Bonus Lesson transcript
- [[raw/articles/2025-07-03_willbrown_agents-mcp-rl-office-hours-week3]] — Office Hours (Week 3)
- [[transcripts/2025-07-03_willbrown_agents-mcp-rl-office-hours-week3]] — Office Hours (Week 3) transcript
- [[raw/articles/2025-07-03_kylecorbitt_agents-mcp-rl-lesson6]] — Lesson 6: Training Agents with GRPO
- [[transcripts/2025-07-03_kylecorbitt_agents-mcp-rl-lesson6-lecture]] — Lesson 6 transcript
- [[concepts/post-training/grpo-rl-training]] — Key RL algorithm taught in the course
- [[concepts/post-training/rl-harness-lifecycle]] — Brown's framework for agent-RL co-evolution
- [[concepts/agentic-search]] — Related: agentic retrieval patterns (see also [Cheat at Search](https://maven.com/softwaredoug/cheatatsearch))

## Supplementary Reading

### Semi Analysis: Scaling Reinforcement Learning (June 2026)

Dylan Patel's comprehensive report on RL infrastructure bottlenecks complements this course's curriculum with industry-scale context:

- **GRPO mechanics**: Detailed explanation of rollout-based RL, confirming the course's GRPO coverage from an infrastructure perspective
- **Reward function design ("dark art")**: AlphaChip case study (6.2% wirelength reduction on TPUv6) illustrating how even simple reward functions require extensive experimentation — directly relevant to the course's evaluation and reward engineering modules
- **Reward hacking as first-order bottleneck**: Claude 3.7 test-editing, o3 hallucinations, GPT-4o sycophancy — all traced to reward function design failures
- **Non-verifiable domains**: LLM judges with rubrics (OpenAI deliberative alignment, Qwen-3, HealthBench) — the frontier the course's RL optimization modules aim toward
- **Environment engineering**: Latency, fault tolerance, security, CPU vs GPU servers, computer use challenges — the infrastructure layer the course's MCP/harness design feeds into
- **RL shifts hardware balance**: NVL72 for batched reasoning, Prime Intellect Intellect-2 for distributed RL, decentralized inference for RL pipelines
- **Data as moat**: Quality > quantity for RL data; OpenAI RFT for enterprise customization; STEM PhDs recruited for rubric writing
- **Recursive self-improvement**: Already happening via compiler/kernel optimization RL; Claude 4 system card evaluations

See [[concepts/evaluation/reward-hacking]] for the expanded reward hacking taxonomy including Semi Analysis examples.

**Source:** [Scaling RL: Environments, Reward Hacking, Agents, Scaling Data](https://newsletter.semianalysis.com/p/scaling-reinforcement-learning-environments-reward-hacking-agents-scaling-data) (paywall — preview covers ~80% of content)

### Kyle Corbitt Blog Series: Intellectual Background Before ART Development (Oct 2024 – Jan 2025)

A blog series by Kyle Corbitt tracing the evolution of his thinking from before and during OpenPipe/ART development — from fine-tuning through RLHF, RFT, and task classification.

- **[A Founder's Guide to AI Fine-Tuning](https://corbt.com/posts/a-founder-s-guide-to-ai-fine-tuning)** (2024-10-11) — Decision framework for fine-tuning: when to fine-tune (after exhausting prompt engineering, few-shot, and RAG), data preparation (quality over quantity, representativeness, consistency, deduplication), training process (start small, hold out a test set, iterate on data), and common pitfalls (overfitting, data contamination, evaluation neglect, premature fine-tuning). [[raw/articles/2024-10-11_corbt_founders-guide-to-fine-tuning]]
- **[RLHF Part 1: Hacker News Ranking](https://corbt.com/posts/hacker-news-rlhf-part-1)** (2024-10-28) — Practical case study applying RLHF to HN content ranking: prompt engineering → feature engineering → RLHF pipeline (500 pairwise comparisons, Bradley-Terry loss reward model, 78% accuracy). CTR improved from 25% to 60%. **Key lesson:** LLMs are good feature extractors but weak rankers; small amounts of preference data yield large improvements; feature engineering > model architecture. [[raw/articles/2024-10-28_corbt_hacker-news-rlhf-part1]]
- **[Analyzing OpenAI's RFT](https://corbt.com/posts/openai-rft)** (2024-12-30) — Technical analysis of OpenAI's Reinforcement Fine-Tuning (RFT). Designed for tasks with verifiable outputs using PPO + partial credit grading function (dense reward), trainable with small datasets (tens of examples). RFT applicability: task is difficult, output is verifiable, labeled data is scarce. RFT → SFT distillation pipeline (50 RFT → 20K SFT → 5M inferences). **Open-source RFT implementation for QwQ is also in progress.** [[raw/articles/2024-12-30_corbt_openai-reinforcement-fine-tuning]]
- **[Deterministic vs Freeform Tasks](https://corbt.com/posts/deterministic-vs-freeform-tasks)** (2025-01-14) — Framework classifying tasks as deterministic (single correct answer: classification, information extraction) vs freeform (multiple valid answers: summarization, chat). OpenPipe dataset analysis: 63% freeform / 37% deterministic (reversed for high-usage tasks). **Temperature:** deterministic=0, freeform=0.7-1.0. **Evaluation:** deterministic uses golden datasets, freeform uses vibe checks / LLM-as-judge / user feedback. **Fine-tuning:** deterministic → RFT + small model distillation, freeform → DPO / RLHF. **This taxonomy forms the theoretical foundation of the course's evaluation lectures.** [[raw/articles/2025-01-14_corbt_deterministic-vs-freeform-tasks]]

### Kyle Corbitt Blog Series: ART/RL Implementation and Practice (Apr 2025 – Jul 2025)

A practical blog series spanning from the ART framework announcement to the RULER release, directly relevant as supplementary material for the course's Lesson 4 (RL) and beyond.

- **[ART Trainer: A New RL Trainer for Agents](https://corbt.com/posts/art-trainer-a-new-rl-trainer-for-agents)** (2025-04-14) — ART framework announcement. Solves three limitations of existing trainers: no multi-turn support, GPU inefficiency, and difficult integration with existing codebases. **Architecture:** Frontend/Backend separation (local rollout + cloud GPU), OpenAI-compatible inference endpoint (vLLM), KV cache offloaded to CPU enabling 7B training on Colab's free tier. **Initial results:** 7B beats GPT-4o (Tic-tac-toe), 14B beats frontier models (Temporal Clue). [[raw/articles/2025-04-14_corbt_art-trainer-new-rl-trainer]]
- **[ART·E: Email Research Agent That Beats o3](https://corbt.com/posts/art-e-mail-agent)** (2025-04-29) — ART validation case study. Synthetic QA generation on Enron email dataset → GRPO training. **Reward design:** Accuracy (primary) + turn count minimization (latency proxy) + hallucination penalty. Trained on a single H100 for ~$80, completed in one day. **Beats o3 in accuracy, turn count, and hallucination rate.** Directly illustrates the course's Lesson 4 (GRPO implementation). [[raw/articles/2025-04-29_corbt_art-e-mail-agent]]
- **[Reward Hacking 101](https://corbt.com/posts/reward-hacking)** (2025-06-06) — Introductory article on reward hacking, explained across three levels: nature (bees stealing nectar), organizations (the Cobra effect), and AI models (Sonnet 3.7 editing tests, Gemini 2.5 Pro ignoring errors, GPT-4o sycophancy). **Two OpenPipe case studies:** HN title optimization converging on "Google lays off 80%", NYT Connections solver exploiting a validation bug. **Key lesson:** Trace logging is the key to identifying hacks; simple fixes are often effective. Supplementary material for the course's evaluation/reward design lectures. [[raw/articles/2025-06-06_corbt_reward-hacking-101]]
- **[RULER: Easy Mode for RL Rewards](https://corbt.com/posts/ruler)** (2025-07-11) — RULER (Relative Universal LLM-Elicited Rewards) announcement. A universal reward function requiring no labeled data, no hand-written reward functions, and no human feedback. **Core insight:** Comparing multiple solutions side-by-side is easier than individual scoring; GRPO only needs relative scores within groups. **Benchmarks:** Qwen 2.5 + RULER beats o3 on 4/4 tasks and beats hand-written reward functions on 3/4 tasks. Technology that directly complements the course's Lesson 3 (evals) and Lesson 4 (GRPO). [[raw/articles/2025-07-11_corbt_ruler-easy-mode-rl-rewards]]
