---
title: "AI Robotics & Autonomous-Science Benchmarks (WorldLeague, MatScope)"
type: concept
created: 2026-12-01
updated: 2026-12-01
tags:
  - benchmark
  - robotics
  - ai-in-science
  - materials-science
  - self-driving-labs
  - anthropic
  - openai
  - deepseek
  - frontier-models
sources:
  - raw/newsletters/2026-11-30-import-ai-483-google-s-self-healing-datacenter-autonomous-electrical-engineering.md
---

# AI Robotics & Autonomous-Science Benchmarks

Two November 2026 benchmarks probe the two frontiers Jack Clark frames as prerequisites for a
self-accelerating ("singularity") science loop: whether LLMs can **operate physical robots**
([[#WorldLeague|WorldLeague]]) and whether they can **run autonomous materials-science experiments**
([[#MatScope|MatScope]]). Both find today's frontier models competent at narrow, well-defined sub-tasks
but brittle when tasks must be chained, recovered from, or updated with new evidence.

## WorldLeague (robotics-in-simulation)

**WorldLeague** (National University of Singapore) benchmarks AI systems at operating robots in
simulation across **60 tasks** in three buckets:

- **WorldSeek** — plan routes to destinations or gather evidence to identify an object.
- **WorldShape** — manipulate the world (arrange objects, reason about motion).
- **WorldShift** — track the state of the world and respond (e.g. resetting a scene).

Leaderboard (success score):

| Model | Score |
|-------|-------|
| Claude Fable 5.2 | **21.67%** |
| GPT-6.1-Sol | 15% |
| GPT-6-Astra | 13.33% |
| DeepSeek-4.1-Flash | 8.33% |

Different models spike on different buckets: Fable is very strong at navigation, the GPT series better
at constraint-optimization tasks. The proprietary/open gap is stark — the top open-weight model
(DeepSeek-4.1-Flash) sits at a third of the leader.

- Sources: leaderboard `xyangzhou.github.io/WorldLeague`, code `github.com/xyangzhou/WorldLeague`, arXiv:2611.12014.

## MatScope (autonomous materials science)

**MatScope** (Shanghai Jiao Tong University + Nanyang Technological University) tests how well AI systems
perform materials-science tasks and, crucially, whether narrow skills **chain** into autonomous
experimentation. Three stacked tests:

- **M1** — unaided, condition-specific reasoning over **200 tasks / 1,124 prediction targets** (aluminium
  and high-entropy alloys). Success rate **13.5%–19%**; top models Fable 5.1 and Astra.
- **M2** — agent-assisted transfer: agents re-attempt failed M1 problems with search/read/calculate tools
  over a held-out literature corpus. Improvements are "limited and uneven": Astra 17.82% → 19.42%,
  Fable 15.19% → 19.41%.
- **MatEvoBench-20** — 20 investigations testing initial forecasts across scientific dependency chains and
  revision as hidden observations accumulate. Numerical rubric scores rise 32% → 37.5% (Astra) and
  21.42% → 37.67% (Fable) between initial and last-hidden assessments.

Researchers' conclusion: "strong performance in established calculations and physical explanations does
not translate into reliable discrimination of material states, effective transfer of related knowledge, or
stable prediction updates as experimental evidence accumulates." Three connected limitations: inaccurate
condition-specific estimates, incomplete knowledge transfer, unstable predictions during evidence updates.

- Source: "Benchmarking language models and agents for scientific reasoning in evolving materials
  laboratories", arXiv:2611.23398.

## Why it matters

Clark's framing: the moment LLMs can do useful work in the physical world, science-and-technology progress
"starts to massively compound." These benchmarks are the measuring stick for that moment — and both say it
has not arrived. They sit alongside (and give a reality-check to) the lab-marketing narrative of the
autonomous ("virtual") scientist; see [[concepts/autoscientist]] and the self-driving-lab programs it covers.
Clark reads the brittleness as *reassuring*: human-in-the-loop AI science is already fast, and dramatic
autonomous-science gains would be "a warning shot for massive changes."

## Related

- [[concepts/recursive-self-improvement]] — the compounding-progress thesis these benchmarks qualify
- [[concepts/robotics]] — embodied/foundation robotics models
- [[concepts/autoscientist]] — autonomous science programs
- [[concepts/google-hardware-dx]] — Google's self-healing datacenter (same Import AI #483 issue)
- [[entities/jack-clark]] — Import AI author
- [[concepts/complexity-theory-ai-breakthrough-2026-11]] — sibling "AI cracks hard problems" story arc
