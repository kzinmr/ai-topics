---
title: "Agent Planning & Orchestration"
type: concept
aliases:
  - agents-planning-orchestration
  - agent planning
  - agent orchestration
created: 2026-04-25
updated: 2026-12-11
tags:
  - concept
  - ai-agents
  - orchestration
  - architecture
status: active
related:
  - concepts/agent-loop-orchestration
  - concepts/agent-orchestration-runtime
  - concepts/ai-agents
sources:
  - https://www.anthropic.com/engineering/building-effective-agents
  - https://www.anthropic.com/engineering/multi-agent-research-system
---

# Agent Planning & Orchestration

**Agent planning & orchestration** covers how agent systems decompose goals into steps and coordinate those steps across loops, tools, sub-agents, and humans. It is the layer above the single [[concepts/agent-loop-orchestration|agent loop]]: given that one loop works, *what* should run, *in what order*, *by whom*, and *with what checkpoints*?

## Two Families of Orchestration

| Family | Mechanism | Representative |
|---|---|---|
| **Static / workflow** | Developer-authored control flow: prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer | Anthropic "Building Effective Agents" workflow patterns |
| **Dynamic / agentic** | The model itself plans: chooses next tool, spawns sub-agents, decides when to stop | Claude Code task tool, research systems, [[concepts/agent-orchestration-runtime]] |

Anthropic's core guidance: use the **simplest pattern that works** — most production gains come from workflows with predictable paths; reserve fully autonomous planning for genuinely open-ended tasks where steps cannot be predicted.

## Planning Patterns

- **Decompose-then-execute**: a planner model emits a task graph; workers (possibly same model) execute. Failure mode: plans go stale mid-execution — replanning cost must be budgeted.
- **Orchestrator-workers**: an orchestrator dynamically splits subtasks and dispatches them (e.g., Claude research system spawning parallel search sub-agents; 90%+ improvement over single-agent on breadth-heavy research tasks).
- **Evaluator-optimizer loops**: a generator produces, a critic/evaluator gates; the pair iterates until a rubric passes.
- **Recursive decomposition**: [[concepts/rlm-recursive-language-models|RLM]]-style — recursively spawn sub-models over sub-contexts instead of planning over sub-tasks.
- **Market / blackboard styles**: agents post to shared state and pull work (see diamond topology fan-out → reduce → synthesize in [[entities/0xmovez-ai]]).

## Orchestration Infrastructure Concerns

- **State & context distribution**: what each worker sees (full context vs task card) dominates both cost and quality — see [[concepts/context-engineering]].
- **Parallelism vs dependency**: fan-out only where subtasks are independent; dependency graphs ([[concepts/dependency-graphs]]) decide the schedule.
- **Checkpointing & resumability**: long-horizon runs need durable state — see [[concepts/agent-orchestration-runtime]], [[concepts/durable-execution]] (not yet a page).
- **Failure semantics**: per-subtask retry budgets, error propagation rules, and anti-brute-force timeouts (cf. env_tips-style trajectory prompts).
- **Human checkpoints**: approval gates and interruption points — see [[concepts/agent-human-oversight-failure]].

## Known Failure Modes

1. **Over-planning**: elaborate upfront plans on tasks that needed one tool call — token waste and latency ([[concepts/agent-native-tool-fallacy]] adjacent).
2. **Stale plans**: the world changes during execution; plans without replanning drift.
3. **Sub-agent context starvation**: workers given task titles but not constraints produce plausible-but-wrong output.
4. **Orchestration tax**: multi-agent coordination overhead can exceed its quality gains on short tasks — the "agents vs a bigger model" cost debate.

5. **Interrogative plan mode as a bad decision environment** (Appleton/Neilson, Jan 2027): Maggie Appleton's description — planning with an agent means "answer[ing] 40 multiple-choice questions… you get tired somewhere around question eight and just start picking option A, the recommended option," then approving "a huge wall of Markdown" yes/no — names a structural failure the four above don't cover: plan mode has **no pacing**, no ability to pause on a question and go deeper, prototype, or research mid-stream, unlike a human conversation where unproductive-looking detours reframe the problem. Jim Nielsen's response (blog.jim-nielsen.com, Jan 2027): forgo agent "planning" as the opening move and instead open with **questions of understanding** — no stated objective or revealed intentions, just research questions — and only plan or build once the conversation has surfaced "the million little points of information" that inform any solution. Reframes pre-build dialogue as *building an understanding*, a distinct artifact from the plan. Raw: `raw/articles/blog.jim-nielsen.com--2027-building-an-understanding--21ff996f.md`

## Related Concepts

- [[concepts/agent-loop-orchestration]] — the inner reasoning-action loop this builds on
- [[concepts/agent-orchestration-runtime]] — runtime infrastructure for multi-agent runs
- [[concepts/ai-agents]] — umbrella concept page
- [[concepts/building-effective-agents]] — Anthropic's workflow-vs-agent taxonomy
- [[concepts/qwen-agentworld]] — agentic planning benchmark domain

## Sources

- [Building effective agents (Anthropic Engineering)](https://www.anthropic.com/engineering/building-effective-agents)
- [How we built our multi-agent research system (Anthropic Engineering)](https://www.anthropic.com/engineering/multi-agent-research-system)
