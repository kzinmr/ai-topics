---
title: Lance Martin
type: entity
handle: "@RLanceMartin"
created: 2026-04-10
updated: 2026-11-28
tags:
  - person
  - model
  - anthropic
  - langchain
  - rag
  - ai-agents
  - context-engineering
  - open-source
  - ambient-agents
  - agent-training
  - model
  - prompting
  - coding-agents
sources:
  - "[[raw/articles/2025-06-23_rlancemartin_context-engineering-for-agents]]"
  - "[[raw/articles/2026-01-09_rlancemartin_agent-design-patterns]]"
  - "[[raw/articles/2025-06-10_rlancemartin_state-of-ai-agents-aie-2025]]"
  - "[[raw/articles/2026-05-28_rlancemartin_claude-mid-conversation-system-messages]]"
  - "[[raw/articles/2026-05-28_rlancemartin_claude-prompting-best-practices]]"
---


# Lance Martin (@RLanceMartin)

| | |
|---|---|
| **X** | [@RLanceMartin](https://x.com/RLanceMartin) |
| **Blog** | [rlancemartin.github.io](https://rlancemartin.github.io) |
| **GitHub** | [rlancemartin](https://github.com/rlancemartin) |
| **LangChain Blog** | [blog.langchain.com/author/lance](https://blog.langchain.com/author/lance/) |
| **LinkedIn** | [Lance Martin](https://www.linkedin.com/in/lance-martin-64a33b5/) |
| **Role** | AI Engineer & Researcher, Anthropic (prev. LangChain / LangGraph) |
| **Known for** | Context engineering for agents, RAG systems, LangGraph agent design, multi-agent orchestration |
| **Bio** | Lance Martin is an AI engineer at Anthropic, previously a key contributor to the LangChain and LangGraph ecosystems. He specializes in agent architecture, retrieval-augmented generation (RAG), and context engineering. His blog posts and podcast appearances have made him one of the most cited voices on how to build effective, long-running AI agents. He has contributed core documentation to the LangChain framework and created influential open-source projects including auto-evaluator and claude-diary. |

## Overview

Lance Martin has established himself as one of the leading thinkers in **AI agent engineering**, particularly around the challenge of **context engineering** — the art and science of filling an LLM's context window with just the right information at each step of an agent's trajectory. Now at **Anthropic**, Martin previously worked within the **LangChain** and **LangGraph** ecosystems, where he produced foundational research, blog posts, and open-source tools that shape how developers build production-grade AI agents.

His influence extends across the broader AI engineering community. Martin was a featured guest on the **Latent Space: The AI Engineer Podcast** (Sep 2025) for an episode entirely dedicated to "Context Engineering for Agents," where he laid out a comprehensive framework that has since been widely adopted. His blog at  consistently produces some of the most-read technical content in the space, with posts on agent design patterns, the "bitter lesson" applied to AI engineering, and RAG benchmarking.

Martin's open-source contributions include **auto-evaluator** (an evaluation tool for LLM QA chains with 1,088 stars), **claude-diary** (a memory system for Claude Code with 351 stars), **lex-gpt** (338 stars), and **llmstxt_architect** (238 stars). He is also a core contributor to the **LangChain** GitHub repository, having authored the RAG conceptual guide (PR #22790, merged June 2024) and contributed to agent-from-scratch frameworks.

## Core Ideas

### Context Engineering for Agents

Martin's most influential contribution is his framework for **context engineering**, which he defines as *"the delicate art and science of filling the context window with just the right information for the next step"* (borrowing from Andrej Karpathy's framing). In his seminal post ["Context Engineering for Agents"](https://rlancemartin.github.io/2025/06/23/context_engineering/) (June 2025), he organizes the field into four core strategies:

1. **Write** — Saving context outside the window (memory, plans, instructions, few-shot examples)
2. **Select** — Pulling the right context into the window (RAG, tool retrieval, semantic search)
3. **Compress** — Retaining only the tokens needed (summarization, compaction, attention sinks)
4. **Isolate** — Splitting context across sub-agents (multi-agent systems with independent contexts)

His analysis draws on production patterns from leading agents including Claude Code, Manus, Cognition's Devin, and Anthropic's multi-agent researcher. A key insight:

> *"Many agents with isolated contexts outperformed single-agent, largely because each subagent context window can be allocated to a more narrow sub-task."* — Martin on Anthropic's multi-agent research

### Agent Design Patterns

In ["Agent design patterns"](https://rlancemartin.github.io/2026/01/09/agent_design) (Jan 2026), Martin synthesizes emerging patterns across the agent landscape:

- **Give agents a computer** — Agents need OS-level primitives (filesystem, shell) beyond just tool calling
- **Multi-layer action space** — Keep tool definitions minimal (~12-20); push complexity to the shell layer
- **Progressive disclosure** — Reveal details only when needed via , , or semantic tool retrieval
- **Offload context to filesystem** — Write old tool results to files; read back selectively to prevent context rot
- **Cache aggressively** — Manus calls "cache hit rate" the most important production metric; high-capacity models + caching can beat cheap models without it
- **Isolate with sub-agents** — Use the "Ralph Wiggum loop" (coined by Geoffrey Huntley) where agents iterate on plans stored in files
- **Evolve context over time** — Continual learning in token space: reflect on trajectories, distill into memories, save as skills

Martin frames these through the lens of the **Bitter Lesson** (Rich Sutton): that hand-crafted context management will likely be overtaken by model scaling, but that in the near term, good context engineering is the highest-leverage skill for agent builders.

### RAG and Retrieval

Martin has deep expertise in **Retrieval-Augmented Generation**, having authored the official RAG conceptual guide for LangChain (merged June 2024). His work on **auto-evaluator** provides a benchmarking framework for LLM QA chains, helping developers measure the impact of different retrieval strategies on agent performance.

## Key Work

### LangChain / LangGraph Contributions

| Contribution | Description | Date |
|---|---|---|
| **RAG Conceptual Guide** | Official documentation for RAG in LangChain (PR #22790) | Jun 2024 |
| **Agent Design Patterns** | Comprehensive analysis of production agent architectures | Jan 2026 |
| **Context Engineering for Agents** | Four-strategy framework (write, select, compress, isolate) | Jun 2025 |
| **LangGraph Bigtool** | Semantic search over tool descriptions for large tool collections | 2025 |
| **Agents-from-scratch** | Human-in-the-loop + memory framework for building agents | 2025 |
| **Open Deep Research** | LangChain deep research agent implementation | 2025 |

### Open-Source Projects

| Repository | Description | Stars | Language |
|---|---|---|---|
| **auto-evaluator** | Evaluation tool for LLM QA chains | 1,088 | Python |
| **claude-diary** | Memory system for Claude Code | 351 | Shell |
| **lex-gpt** | AI-powered legal research tool | 338 | Jupyter Notebook |
| **llmstxt_architect** | LLM.txt file generation and management | 238 | Python |
| **generative_agents** | Interactive simulacra of human behavior | 105 | Python |
| **besties-gpt** | Multi-agent personality simulation | 62 | Jupyter Notebook |

### Podcast Appearances

- **High Signal with Hugo Bowne-Anderson** (Dec 2025) — "Context Engineering to AI Agent Harnesses" — Articulated the **Reduce, Offload, Isolate** playbook, the Bitter Lesson applied to harness design, and production evidence from Claude Code and Manus. Covered the shift from model training to orchestration, context rot, and the agentic spectrum (workflows vs agents). [[concepts/reduce-offload-isolate|Full concept page]].
- **Latent Space: The AI Engineer Podcast** (Sep 2025) — "Context Engineering for Agents" — 57-minute deep-dive covering context management, multi-agent coordination, the bitter lesson, and framework abstractions
- Multiple appearances on AI engineering podcasts discussing RAG benchmarking, LangGraph patterns, and agent observability

## The Reduce, Offload, Isolate Framework

On the High Signal podcast (Dec 2025), Martin articulated a three-part playbook used by leading agentic systems — Claude Code and Manus — to manage context effectively. This became one of the most cited frameworks in agent harness engineering. See [[concepts/reduce-offload-isolate]] for the full treatment.

**The 3 principles:**
1. **Reduce** — Actively shrink the context passed to the model. Compacting older tool calls, trajectory summarization.
2. **Offload** — Move information and complexity OUT of the prompt. Save full tool results to filesystem. Give agents few atomic tools (bash terminal) instead of 100 specialized ones.
3. **Isolate** — Multi-agent architectures to delegate token-heavy sub-tasks. Sub-agents work in their own isolated context, returning only concise results.

**Key production observations Martin shared:**
- **Manus** has been re-architected **5 times** since March 2024, driven by improving models
- **LangChain's Open Deep Research** was rebuilt multiple times in a year to keep pace
- **Anthropic strips features from Claude Code's harness** as models get smarter — the Bitter Lesson applied to harness design: complexity should *decrease* as models improve

## Blog / Recent Posts

| Date | Title | Summary |
|---|---|---|
| Jan 2026 | [Agent design patterns](https://rlancemartin.github.io/2026/01/09/agent_design) | Synthesizes 7 design patterns across production agents (Claude Code, Manus, Cognition); covers context offloading, caching, isolation, and evolution |
| Jul 2025 | [Learning the Bitter Lesson in AI Engineering](https://rlancemartin.github.io/2025/07/30/bitter_lesson/) | Applies Rich Sutton's "Bitter Lesson" to AI agent design; argues that compute scaling will eventually overtake hand-crafted context management |
| Jun 2025 | [The state of AI agents — AIE 2025 takeaways](https://rlancemartin.github.io/2025/06/10/aie/) | Conference summary from AI Engineer World's Fair 2025: ambient agents, agent UX (Bitter Lesson debate), agent training (RLVR, Art-E $80 email agent), agent tools (MCP origins), agent evaluation | [[raw/articles/2025-06-10_rlancemartin_state-of-ai-agents-aie-2025]]
| Jun 2025 | [Context Engineering for Agents](https://rlancemartin.github.io/2025/06/23/context_engineering/) | Foundational framework organizing context management into write, select, compress, and isolate strategies |
| Apr 2025 | [RAG benchmarking](https://rlancemartin.github.io/2025/04/03/vibe-code/) | Analysis of retrieval strategies and their impact on agent QA performance |
| Mar 2025 | [How to think about agent frameworks](https://blog.langchain.com/how-to-think-about-agent-frameworks/) | Philosophical post on when and why to use agent orchestration frameworks vs. building from scratch |

## Related People

- [[entities/andrej-karpathy]] — Frequently cited by Martin for framing LLMs as operating systems and emphasizing context engineering
- [[entities/nader-dabit]] — Overlapping interests in cloud agent architecture and developer tooling evolution
- [[entities/drew-breunig]] — Cited for work on context failure modes and how they degrade agent performance
- **Hyung Won Chung** — Referenced by Martin for the original "Bitter Lesson" thinking applied to AI engineering
- **Sylvain Gugger (sgugger)** — LangChain colleague; collaborated on documentation and framework development
- **Jacob Lee (jacoblee93)** — LangChain colleague; merged Martin's RAG conceptual guide PR

## X Activity Themes

- **Agent architecture** — Deep technical threads on context engineering, memory systems, and multi-agent coordination
- **LangChain/LangGraph updates** — Sharing new features, documentation, and best practices for the ecosystem
- **Industry analysis** — Commentary on major AI product launches (Meta/Manus acquisition, Claude Code milestones, Cognition/Devin)
- **RAG and retrieval** — Posts on benchmarking, hybrid search, and retrieval strategies for production systems
- **Open-source advocacy** — Promoting community tools, sharing code, and encouraging collaboration
- **Developer education** — Tutorials, frameworks, and practical guidance for building AI agents
- **Conference talks** — Sharing presentations from AI engineering events and meetups

## Claude Opus 4.8 Tips (May 2026)

Martin shared a series of practical tips for Claude Opus 4.8 usage on X, drawing on his deep experience with Anthropic's API and agent harness engineering. These tips focus on three areas: mid-conversation system messages, long-horizon agent patterns, and tool triggering.

### Mid-Conversation System Messages Without Breaking Prompt Cache

Martin highlighted a key Claude Opus 4.8 feature: **mid-conversation system messages**. Unlike the top-level `system` field (which sits at the beginning of the prompt and whose modification invalidates the entire cached prefix), mid-conversation system messages are appended as `{"role": "system"}` messages at the point in the conversation where the new instruction becomes relevant. This preserves the prompt cache for everything before the new instruction. See [[raw/articles/2026-05-28_rlancemartin_claude-mid-conversation-system-messages|the Claude Platform docs]] for full details.

Key use cases Martin emphasized:
- **Mid-session policy changes** — Adding constraints ("write all SQL as parameterized queries") after dozens of cached turns without re-processing history
- **Per-turn authoritative context** — Injecting freshness notes, session deadlines, or tool-availability changes with system-level weight
- **State changes observed by the application** — Files changed on disk, auto-approve toggles, remaining token budget thresholds
- **User input during agentic loops** — Folding follow-up user input into ongoing work without interrupting tool execution

### Long-Horizon Work: Pair Opus 4.8 with Outcomes or /goal

For long-horizon autonomous coding work, Martin recommends pairing Claude Opus 4.8 with explicit **outcome specifications** (such as the `/goal` directive in Claude Code or structured Outcomes documents). Opus 4.8's adaptive thinking and high effort settings enable it to maintain coherence across extended multi-step trajectories.

Martin's production observations:
- **Start at xhigh effort** for most coding and agentic use cases — this is the best single setting for quality
- **Set a large max output token budget** (64k tokens minimum) at max or xhigh effort so the model has room to think and act across sub-agents and tool calls
- **High effort as minimum** — for most intelligence-sensitive use cases, use at least `high` effort
- Opus 4.8 calibrates response length to task complexity rather than defaulting to fixed verbosity, which benefits long-horizon work
- The model provides more regular, higher-quality progress updates throughout long agentic traces; remove scaffolding that forces interim status messages

### Explicit Triggering Guidance for Custom Tools and Sub-Agents

Martin noted that Claude Opus 4.8 has a tendency to favor reasoning over tool calls, which produces better results in most cases but requires **explicit prompting** when you want more tool use. His recommendations:

- **Effort as the primary lever** — `high` or `xhigh` effort settings show substantially more tool usage in agentic search and coding
- **Explicit instruction in prompts** — When you find the model is not using tools enough, clearly describe why and how it should use them. For example, for web search tools: "When the user asks a question about recent events, use the web search tool to get current information before answering."
- **Literal instruction following** — Opus 4.8 interprets prompts literally and explicitly, particularly at lower effort levels. It does not silently generalize instructions from one item to another. This means tool-triggering guidance must be explicit and comprehensive.
- **Adaptive thinking steering** — The triggering behavior for adaptive thinking is steerable. If the model thinks more often than desired (which can happen with large or complex system prompts), add guidance: "Thinking adds latency and should only be used when it will meaningfully improve answer quality — typically for problems that require multi-step reasoning. When in doubt, respond directly."

These tips align with Martin's broader **context engineering** and **reduce-offload-isolate** frameworks, particularly the principle of providing agents with precise, context-appropriate instructions rather than overloading the top-level system prompt. See [[concepts/reduce-offload-isolate]] for the full framework.

## AI Engineer 2026 talk: 1,000-agent FLT formalization + agent memory & "dreaming" (Nov 25, 2026)

Martin's AI Engineer conference talk told two frontier-capability stories (transcript: `raw/articles/2026-11-25_ai-engineer_lance-martin-1000-claude-agents-fermat.md`):

1. **1,000 Claude agents formalized Fermat's Last Theorem in Lean** with no domain-specific harness (no Prove2Me) and no researcher steering — only Git + a SQL database as primitives, one lead + 999 helpers, ~30-hour runs. Five minutes in, the lead agent had *invented its own coordination schema* (announcements/roles/notes/landed tables). Details on the [[concepts/fable-5-2-1000-agent-flt-formalization]] page. Martin's takeaway: agents increasingly **orchestrate themselves** using simple primitives for very long-horizon tasks; scaffolding requirements keep collapsing.

2. **Memory as a second frontier capability**, built around the Kierkegaard line "life can only be understood backwards, but it must be lived forwards" — agents write memory greedily/myopically mid-task, but memory must be globally coherent in hindsight (the hippocampus→neocortex sleep-consolidation analogy). Key results:
   - **CL Bench** (open-source continual-learning benchmark; 40 DB questions, fresh session between each, free memory directory): the *same* minimal "a memory directory is available" instruction yields monotonically better memory use from Sonnet 4.6 → Sonnet 5 → Opus 5.5. Weak models neither reliably write nor read memory; strong models write verified, predictive statements.
   - **Pokémon salience test**: Claude 3.7 writes an indiscriminate, bloated memory directory and plays poorly; Fable 5 keeps a tight directory of strategic/tactical insights and progresses much further — better models have better **salience instincts**.
   - **"Dreaming"** = offline reflection over transcripts + notes that fixes poisoned memories (a wrong landmark note trapped Claude in a fall-down-the-trapdoor loop until dreaming corrected it), fills wiki gaps/placeholders, builds indices, and promotes memories to injected context. On an anonymized **Stainless acquisition corpus** (25 questions answerable only from docs + Slack), raw semantic search scores ~53%; a **Claude-built wiki improves with more dreaming tokens**, and wiki+search beats either alone.

## Recent X Activity

- **2026-11-28** — Announced the AI Engineer talk is online (https://youtu.be/wrfbI5eyLAI) and pointed to the two source posts: the [[concepts/components-of-agent-memory]] research post and the Fable 5.2 multi-agent FLT blog ([[concepts/fable-5-2-1000-agent-flt-formalization]]).
- **2026-11-28** — Shared the new Anthropic engineering post on migrating the Messages API from Python to Rust (see the Rust migration section on [[entities/rlancemartin]]).

