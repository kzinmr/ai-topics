---
title: "GAIA Benchmark"
type: concept
created: 2026-04-25
updated: 2026-12-05
tags:
  - concept
  - benchmark
  - evaluation
  - ai-agents
  - agent-evaluation
aliases:
  - gaia-benchmark
  - GAIA
  - General AI Assistants benchmark
related:
  - "[[concepts/ai-benchmarks/gaia2-are]]"
  - "[[concepts/evaluation/ai-benchmarks-and-evals]]"
  - "[[concepts/agent-harnesses]]"
  - "[[concepts/ai-benchmarks/benchflow-tool]]"
sources:
  - https://arxiv.org/abs/2311.12983
  - https://huggingface.co/gaia-benchmark
  - https://gaia-benchmark.netlify.app/
---

# GAIA Benchmark

**GAIA** ("A Benchmark for General AI Assistants") is a benchmark of **466 real-world assistant questions** designed to be *conceptually simple for humans but extremely hard for AI systems*. Published by Mialon, Fourrier, Craig, Bosschat, LeCun and Artzi (Meta AI + Hugging Face + AutoGPT) as arXiv:2311.12983 and accepted at ICLR 2024, it became one of the standard yardsticks for **agentic capability** — the ability to combine reasoning, web browsing, tool use and multimodal handling on a single task.

This is the canonical page for GAIA; the top-level [[concepts/gaia]] slug is a redirect left over from the 2026-04-25 bulk import. Per this wiki's convention, individual benchmark pages live under `concepts/ai-benchmarks/`.

## Why it exists

Earlier benchmarks rewarded either raw knowledge (trivia, exams) or narrow tool invocation. GAIA targets the **human–machine competence gap** instead: questions a non-expert human can answer in a few minutes with a browser, but that defeat frontier models. The headline result at publication:

| System | Accuracy |
|---|---|
| Human (non-expert) | ~92% |
| GPT-4 with plugins | ~15% |

That gap is the benchmark's whole thesis — general assistant competence is not yet solved, and it is measurable with a small, curated, human-validated set rather than a huge automatically-mined one.

## Design properties

- **Unambiguous, single-scorable answers.** Questions are constructed so that a correct answer is a number, a comma-separated list, or a string — no free-form grading, no judge model. This resists "answer-anyway" behaviour and makes results cheap to reproduce.
- **Human-solvable but AI-hard.** Every question was validated by humans first. If humans can't do it reliably, it is cut.
- **Three difficulty levels**, which isolate *where* capability breaks:

| Level | Requirement | What it isolates |
|---|---|---|
| **1** | Answerable without tools, few steps | Pure reasoning / retrieval from parametric memory |
| **2** | Several tool calls, multi-hop | Tool selection and chaining |
| **3** | Long multi-tool chains, multimodal files | Long-horizon planning and recovery from failed steps |

- **Multimodality and file handling.** Many questions require reading a PDF, spreadsheet, image or webpage, so the benchmark implicitly scores the **agent harness** (browser, file readers, search tools) as much as the model.
- **Leaderboard format.** Submissions report per-level accuracy and both *exact-match* and *formatted* scores; the leaderboard (originally hosted on Hugging Face) became the default public scoreboard for "agentic" model claims in 2024–2025.

## What GAIA measures well — and poorly

**Measures well:** tool-calling discipline, web navigation, multi-step retrieval, robustness to format errors, and the marginal value of a better harness. Score differences between levels localize the bottleneck (Level 1 failures = model; Level 3 failures = scaffolding).

**Measures poorly:** open-ended deliverables (no rubric grading), long-horizon autonomous work beyond ~tens of steps, environments with state (GAIA is read-only — the agent cannot *do* anything, only find out), and collaborative/multi-agent behaviour. Contamination and leaderboard gaming (models memorising answers, "benchmaxxing") are recurring criticisms of the whole static-question genre.

## Successors and siblings

- [[concepts/ai-benchmarks/gaia2-are]] — **Gaia2** (250+ procedural agentic tasks with *execution-based* scoring) plus **ARE**, the Agent Runtime Environment that generates and validates tasks dynamically. Directly answers GAIA's static-question and read-only weaknesses (arXiv:2509.17158).
- [[concepts/ai-benchmarks/theagentcompany]] — stateful, interactive SaaS-company environment; the "GAIA but the agent must act" direction.
- [[concepts/ai-benchmarks/deepresearch-bench]] — long-form research deliverables, the axis GAIA cannot grade.

## Cross-references

- [[concepts/gaia]] — redirect page (top-level slug)
- [[concepts/ai-benchmarks/gaia2-are]] — successor benchmark + runtime
- [[concepts/evaluation/ai-benchmarks-and-evals]] — evaluation landscape overview
- [[concepts/agent-harnesses]] — the scaffolding GAIA implicitly scores
- [[entities/clefourrier]] — Céline Fourrier, GAIA co-creator (Hugging Face evaluation team)

## Sources

- [GAIA: A Benchmark for General AI Assistants](https://arxiv.org/abs/2311.12983) — Mialon et al., arXiv:2311.12983, ICLR 2024
- [gaia-benchmark on Hugging Face](https://huggingface.co/gaia-benchmark) — dataset + leaderboard
- [GAIA leaderboard (netlify mirror)](https://gaia-benchmark.netlify.app/)
