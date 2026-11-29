---
title: "Skill Retrieval Augmentation (SRA)"
type: concept
created: 2026-04-30
updated: 2026-11-29
tags:
  - ai-agents
  - search
  - harness-engineering
aliases:
  - skill-retrieval-augmentation
  - sra-bench
  - skill-incorporation-bottleneck
sources:
  - raw/papers/2026-04-27_2604.24594_skill-retrieval-augmentation-for-agentic-ai.md
  - https://arxiv.org/abs/2604.24594
  - https://github.com/oneal2000/SR-Agents
  - https://huggingface.co/datasets/WeihangSu/SRA-Bench
  - https://arxiv.org/abs/2504.06188
  - https://arxiv.org/abs/2604.15771
---

# Skill Retrieval Augmentation (SRA)

> SRA is a research paradigm for dynamically retrieving skills from an external corpus on demand, rather than listing all available skills in context. As agent skill libraries grow toward "web scale", SRA addresses the fundamental scalability bottleneck of in-context skill injection.

Coined by Su, Long, Ai et al. (2026, arXiv:2604.24594), SRA defines the three-stage pipeline of **Skill Retrieval → Skill Incorporation → Skill Application** and provides SRA-Bench (5,400 tasks, 26,262 skills) as the first dedicated benchmark for measuring skill retrieval quality in agentic systems.

The paradigm directly connects to [[concepts/harness-engineering]]: as noted by jobergum (Vespa.ai), "progressive disclosure and skill is a big part of agent harness engineering. Effective retrieval over skills is going to be big, might even become 'web scale'."

## Core Paradigm

### The Scalability Problem

Traditional agents rely on **in-context skill injection** — listing all available skills in the system prompt. This fails at scale because:

1. **Context window limits**: Skill libraries now exceed 1M items (e.g., SkillsMP)
2. **Reasoning degradation**: Model accuracy drops sharply when forced to evaluate too many candidates
3. **Attention dilution**: Noise from irrelevant skills competes with relevant ones

SRA replaces this with a **retrieval-first architecture**: skills live in an external corpus and are fetched dynamically only when needed.

### Three-Stage SRA Pipeline

| Stage | Function | Key Challenge |
|-------|----------|---------------|
| **Skill Retrieval** | Identify relevant skills from a massive corpus (26K+ skills) | Neither lexical (BM25) nor dense (BGE) is universal winner; hybrid works best |
| **Skill Incorporation** | Decide which retrieved skills to "load" into active context | **The critical bottleneck** — agents fail to distinguish gold from distractor skills |
| **Skill Application** | Execute the skill to solve the task | Executable payload quality varies; some skills are runnable code, others are descriptions only |

### What Counts as a "Skill"

A modular capability package containing:
- **Name** and **description**
- **Detailed instructions** and invocation conditions
- **Executable payload** (code, tools, or API calls)

## SRA-Bench: The Evaluation Framework

| Metric | Value |
|--------|-------|
| Test instances | 5,400 capability-intensive tasks across 6 domains |
| Total skills | 26,262 (636 gold + ~25K distractor) |
| Domains | TheoremQA, LogicBench, ToolQA, MedCalc-Bench, CHAMP, BigCodeBench |
| Evaluation stages | Retrieval accuracy → Incorporation correctness → End-task execution |

### Key Empirical Results

| Model | Direct (Parametric) | SRA (Selection) | Oracle (Perfect Skill) |
|-------|-------------------|-----------------|----------------------|
| Qwen3-235B | 53.3% | **62.8%** | 67.5% |
| Llama-3.3-70B | 47.8% | **59.2%** | 64.4% |

## The Incorporation Bottleneck

The paper's most significant finding: **current LLMs cannot reliably determine which retrieved skills to actually use**.

> "Current LLM agents tend to load skills at similar rates, regardless of whether a gold skill is retrieved or whether the task actually requires external capabilities."

Two specific failures:
- **Relevance-Awareness Gap**: Agents load skills even when the retrieved set contains no relevant skill (skill-loading hallucination)
- **Need-Awareness Gap**: Agents are no more likely to load a skill for a hard task than an easy one they can solve natively

### Progressive Disclosure vs Full-Skill Injection

SRA confirms that **Progressive Disclosure** (loading skills only after a decision is made) is more robust than listing all candidates upfront — directly validating the approach used in systems like [[concepts/markdown-based-skills]].

## Comparison with Related Concepts

| Aspect | [[concepts/agentic-search]] | [[concepts/skill-architecture-patterns]] | **SRA (this page)** |
|--------|------------------------------|------------------------------------------|---------------------|
| **Scope** | IR strategies for agent queries (web search + tool discovery) | Skill management philosophies (self-authored vs governed) | Academic framework for skill retrieval at scale |
| **Focus** | How agents find *documents/answers* | How agents *organize/govern* their skill corpus | How agents *retrieve* the right *skill* from a growing corpus |
| **Level** | IR layer + harness layer | Harness layer (skill lifecycle) | Retrieval layer (finding the right skill) |
| **Evidence** | Practitioner analysis + IR benchmarks | Source code analysis (Hermes vs OpenClaw) | Academic benchmark (SRA-Bench, 5.4K tasks) |
| **Key Insight** | BM25/lexical outperforms dense for agent queries | Self-authored skills grow faster than consolidation | Incorporation bottleneck — retrieval isn't enough |
| **Scaling Concern** | Query mismatch (agent queries ≠ user queries) | Skill corpus rot (redundant/overlapping skills) | **Corpus size → retrieval quality degradation** |

## Connection to Harness Engineering

jobergum's framing of SRA as a harness engineering problem highlights:

1. **Progressive disclosure** as the architectural principle — not loading skills until the agent commits to using them
2. **Retrieval quality** as the binding constraint — as skill corpora grow, retrieval recall/precision directly determines agent capability
3. **Skill incorporation** as the under-explored frontier — the harness needs explicit logic for deciding when and which skills to load, not just a search API

This aligns with [[concepts/harness-engineering]]'s emphasis on the outer loop: the harness should validate and gate skill selection, not delegate it entirely to the LLM's opaque reasoning.

## Research Agenda (from the paper)

1. **Structured Skill Libraries** — Moving from flat lists to graphs/hierarchies
2. **Utility-Aware Retrieval** — Optimizing retrievers for "helpfulness" rather than semantic similarity
3. **Skill Refinement** — Offline loops to debug and improve skill instructions
4. **Parametric Skill Augmentation** — Converting frequent skills to LoRAs/adapters to save context

## Related Works

- [[concepts/harness-engineering/agent-skills-overview]] — Agent Skills Concept Cluster Map (Parent Page)
- [[concepts/agentic-search]] — Level 2 (skill/tool discovery); BM25 outperforms dense for agent queries — complementary finding
- [[concepts/skill-architecture-patterns]] — Hermes Agent vs OpenClaw; the skill scale explosion SRA addresses
- [[concepts/markdown-based-skills]] — Markdown skills format; progressive disclosure pattern
- [[concepts/harness-engineering]] — Broader harness framework; outer loop gating of skill selection
- [[concepts/harness-engineering/system-architecture/agent-skills]] — Agent skills / SKILL.md bundles

## Follow-Up Works (2026)

Two follow-up papers extend the SRA paradigm from different angles — one turning skill retrieval into a production IR system, the other attacking the incorporation/failure-diagnosis problem directly.

### SkillFlow (arXiv:2504.06188, Li, Tagkopoulos & Tagkopoulos)

The first **open, multi-stage retrieval system** for agent skill discovery, framing skill acquisition as a classic information-retrieval problem over ~35K community-contributed `SKILL.md` definitions indexed from GitHub.

**Four-stage funnel** (recall → precision, progressively narrowed):

| Stage | Technique |
|-------|-----------|
| 1 | Dense retrieval |
| 2 | Cross-encoder reranking (round 1) |
| 3 | Cross-encoder reranking (round 2) |
| 4 | LLM-based selection |

**Results:**

| Benchmark | Setup | Result |
|-----------|-------|--------|
| SkillsBench (87 tasks, 229 matched skills) | SkillFlow-retrieved skills | Pass@1 **9.2% → 16.4%** (+78.3%, p_adj = 3.64e-2), reaching **84.1% of oracle ceiling** |
| Terminal-Bench (89 tasks, *no* matched skills) | Retrieved skills | **70.1% use rate but no performance gain** |

The Terminal-Bench result is a striking corroboration of SRA's incorporation findings: agents will *use* retrieved skills at high rates even when the corpus has nothing useful for the domain — retrieval alone is insufficient when the corpus lacks high-quality, executable skills. SkillFlow's conclusion converges with SRA's: practical impact hinges on **corpus coverage and skill quality** (density of runnable code and bundled artifacts), not just retrieval accuracy. Code: `github.com/IBPA/skill-flow`.

### Skill-RAG (arXiv:2604.15771, Wei, Li, Zhu et al.)

Addresses the *diagnosis* side of the incorporation bottleneck in the broader RAG setting. Its observation: persistent retrieval failures often stem not from missing evidence but from a **query-evidence alignment gap**.

**Architecture:** a lightweight **hidden-state prober** gates retrieval at two pipeline stages; on detecting a failure state, a prompt-based **skill router** diagnoses the cause and selects among four retrieval skills:

1. **Query rewriting**
2. **Question decomposition**
3. **Evidence focusing**
4. **Exit skill** (for truly irreducible cases)

Key finding: representation-space analysis shows the four skills occupy **structured, separable regions of the failure state space** — i.e., query-evidence misalignment is a *typed* rather than monolithic phenomenon. This complements SRA's Need-/Relevance-Awareness Gaps: where SRA shows agents fail to decide *whether/what* to load, Skill-RAG shows failure states are detectable and *classifiable* from the model's own hidden states, enabling targeted repair instead of blind retry.

### Convergent picture across the three papers

| Paper | Layer addressed | Core claim |
|-------|----------------|-----------|
| SRA (arXiv:2604.24594) | Paradigm + benchmark | Retrieval helps, but the base model can't tell when/which skill to load |
| SkillFlow (arXiv:2504.06188) | Retrieval engineering | Multi-stage IR funnels get ~84% of oracle ceiling; corpus quality is the binding constraint |
| Skill-RAG (arXiv:2604.15771) | Failure diagnosis | Failure states are hidden-state-detectable and typed; route repair skills instead of retrying |

## Sources

- [Skill Retrieval Augmentation for Agentic AI (arXiv:2604.24594, v3 2026-06-07)](https://arxiv.org/abs/2604.24594) — Weihang Su, Jianming Long, Qingyao Ai et al.
- [SR-Agents GitHub](https://github.com/oneal2000/SR-Agents) / [SRA-Bench on HuggingFace](https://huggingface.co/datasets/WeihangSu/SRA-Bench)
- [SkillFlow: Scalable and Efficient Agent Skill Retrieval System (arXiv:2504.06188)](https://arxiv.org/abs/2504.06188) — Fangzhou Li, Pagkratios Tagkopoulos, Ilias Tagkopoulos
- [Skill-RAG: Failure-State-Aware Retrieval Augmentation (arXiv:2604.15771)](https://arxiv.org/abs/2604.15771) — Kai Wei, Raymond Li, Xi Zhu et al.

## TODO

- [ ] Track skill incorporation bottleneck research as it develops
- [ ] Monitor real-world SRA implementations (SkillsMP, community skill repositories)
