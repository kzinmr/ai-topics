---
title: "Introducing Kimi K2 Thinking"
source: "Moonshot AI (official blog)"
url: "https://moonshotai.github.io/Kimi-K2/thinking.html"
scraped: "2026-12-04"
scrape_method: "Jina Reader (r.jina.ai)"
type: "official-announcement"
---

# Introducing Kimi K2 Thinking

**Source**: [https://moonshotai.github.io/Kimi-K2/thinking.html](https://moonshotai.github.io/Kimi-K2/thinking.html)

Today, we are introducing **Kimi K2 Thinking**, our best open-source thinking model.

Built as a **thinking agent**, it reasons step by step *while* using tools, achieving state-of-the-art performance on Humanity's Last Exam (HLE), BrowseComp, and other benchmarks, with major gains in reasoning, agentic search, coding, writing, and general capabilities.

Kimi K2 Thinking can execute up to **200–300 sequential tool calls** without human interference, reasoning coherently across hundreds of steps to solve complex problems.

It marks our latest efforts in **test-time scaling**, by scaling both thinking tokens and tool calling steps.

K2 Thinking is now live on kimi.com under the chat mode, with its full agentic mode available soon. It is also accessible through the Kimi K2 Thinking API.

## Evaluations

Kimi K2 Thinking sets new records across benchmarks that assess reasoning, coding, and agent capabilities. K2 Thinking achieves **44.9% on HLE with tools**, **60.2% on BrowseComp**, and **71.3% on SWE-Bench Verified**, demonstrating strong generalization as a state-of-the-art thinking agent model.

### Agentic Reasoning

On Humanity's Last Exam (HLE) — expert-level questions across 100+ subjects — K2 Thinking achieved a state-of-the-art score of **44.9%** with search, python, and web-browsing tools. In one instance, it solved a **PhD-level mathematics problem** (hyperbolic-space wrapped-normal distribution, requiring parallel transport + exponential map derivations) through **23 interleaved reasoning and tool calls**, exemplifying deep, structured reasoning and long-horizon problem solving.

### Agentic Coding

K2 Thinking achieves **61.1% on SWE-Multilingual**, **71.3% on SWE-Bench Verified**, **47.1% on Terminal-Bench**, with notable improvements on HTML/React/component-intensive front-end tasks. It builds component-heavy websites and Word-clone apps from a single prompt.

### Agentic Search and Browsing

On **BrowseComp**, K2 Thinking scored **60.2%**, significantly outperforming the human baseline of 29.2%. Also evaluated on BrowseComp-ZH, Seal-0, FinSearchComp-T3.

K2 Thinking executes **200–300 sequential tool calls**, driven by long-horizon planning and adaptive reasoning. It performs dynamic cycles of *think → search → browser use → think → code*, continually generating and refining hypotheses, verifying evidence, and constructing coherent answers. This **interleaved reasoning** allows it to decompose ambiguous, open-ended problems into clear, actionable subtasks.

## Inference Efficiency

Thinking models use excessive decoding lengths, and quantization often causes substantial performance drops. To overcome this, Moonshot adopted **Quantization-Aware Training (QAT)** during post-training, applying **INT4 weight-only quantization to the MoE components**. K2 Thinking supports native INT4 inference with roughly **2x generation speed improvement** while achieving state-of-the-art performance. **All benchmark results are reported under INT4 precision.**

## Testing Details (methodology notes)

- All benchmarks at **temperature = 1.0** and 256K context length (except SciCode at 0.0).
- Thinking-token budgets: 96k (HLE no-tools, AIME25, HMMT25, GPQA), 128k (IMO-AnswerBench, LiveCodeBench, OJ-Bench), 32k completion budget (Longform Writing).
- AIME/HMMT no-tools: avg@32; with Python: avg@16; IMO-AnswerBench: avg@8.
- HLE w/ tools: max 120 steps, 48k-token reasoning budget per step; agentic-search tasks: 300 steps, 24k-token budget per step. Tools: search, code-interpreter, web-browsing.
- Context management: when tool outputs exceed the 256k context, previous tool outputs are hidden.
- **HLE data-leakage control**: web access to Hugging Face can leak HLE answers — K2 Thinking scores **51.3 on HLE without blocking HF**; HF was blocked for fair comparison (hence the reported 44.9).
- Judge: o3-mini, prompts verbatim from official HLE repo.
- Coding evals: Terminal-Bench via Terminus-2; other coding tasks via in-house harness derived from SWE-agent (clamped Bash/Edit context windows); coding scores averaged over 5 runs.
- **Heavy Mode**: rolls out **eight trajectories in parallel**, then reflectively aggregates outputs into the final result (compared against GPT-5 Pro).
- Baselines quoted from official GPT-5 / Claude-4.5-sonnet / Grok-4 / DeepSeek-V3.2 posts and public leaderboards (Terminal-Bench, Vals AI, Artificial Analysis).

## Community reception (Fireworks AI roundup, Nov 2025)

- Chatbot Arena ELO ~1438, frontier-tier placement.
- Advent of Code test: Kimi K2 Thinking scored **92/100**, outperforming Gemini 3 Pro's 90/100.
- Community: first open-weights model to match Claude 4.5 Sonnet in complex agentic workflows; occasional loops when tool chains exceed context limits in some IDEs; temperature must be 1.0; generates up to 2.5x more tokens than competitors due to extended thinking.
