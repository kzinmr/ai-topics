---
title: "Noah Ziems"
type: entity
created: 2026-12-02
updated: 2026-12-02
description: "PhD student at Notre Dame and Laude Institute resident; ex-MIT CSAIL with Omar Khattab; DSPy core contributor and creator of tracepress; co-first author of Pedagogical RL"
aliases:
  - Noah Ziems
  - NoahZiems
  - Ziems
twitter: https://twitter.com/NoahZiems
github: https://github.com/Ziems
website: https://noahziems.com/
tags:
  - person
  - researcher
  - developer
  - ai-agents
  - open-source
  - ml-research
  - dspy
related:
  - omar-khattab
  - dspy
  - pedagogical-rl
  - late-interaction
sources:
  - raw/articles/noahziems.com--pedagogical-rl--4d49d100.md
  - https://noahziems.com/
  - https://github.com/Ziems
  - https://www.laude.org/
---

# Noah Ziems

**Noah Ziems** (X: @NoahZiems, GitHub: [Ziems](https://github.com/Ziems)) is a PhD student at the **University of Notre Dame** and a **Resident at the Laude Institute**, previously working at **MIT CSAIL** under [[entities/omar-khattab|Omar Khattab]]. He is a **core contributor to DSPy** (the framework for programming language-model agents, 5M+ monthly downloads) and the **creator of tracepress** ("Squeeze all the juice from your traces"), an agent-trajectory tooling library.

He is best known in the 2026 research cycle as **co-first author of [[concepts/pedagogical-rl|Pedagogical RL]]** (May 14, 2026), the post-training paradigm that attacks the on-policy sampling bottleneck directly.

## Positions & Affiliations

| Role | Organization | Notes |
|---|---|---|
| Resident | **Laude Institute** | Current; "Ship Your Research" institute (Ion Stoica, Omar Khattab among backers) |
| PhD student | **University of Notre Dame** | Current; advisor Meng Jiang (per Pedagogical RL affiliation list) |
| Researcher | **MIT CSAIL** | Previous; under [[entities/omar-khattab|Omar Khattab]] |
| Core contributor | **DSPy** (Stanford NLP) | Framework for programming LM agents |
| Creator | **tracepress** | Trajectory analysis/extraction library |

Contact pattern: `nziems [AT] mit.edu` (MIT alias retained from CSAIL tenure).

## Core Contributions

### Pedagogical RL (co-first author, May 2026)

With Souradip Chakraborty (UMD, co-first author), Furong Huang (UMD), Meng Jiang (ND), Amrit Singh Bedi (UCF), and senior author [[entities/omar-khattab|Omar Khattab]] (MIT), Ziems introduced **Pedagogical RL** — an RL post-training paradigm in which a model *teaches itself how to teach itself*.

The paper's central critique: RL and on-policy distillation use **privileged information** (gold answers, execution feedback) to *evaluate* rollouts but never to *find* them, so training stalls whenever the policy cannot already stumble onto successes. Pedagogical RL instead trains a privileged self-teacher to sample the student's **nearest successes** — trajectories that are simultaneously correct under the reward and legible to the student's current policy — yielding up to ~40% relative gains on AIME with 2-3x fewer rollouts.

Full mechanics in [[concepts/pedagogical-rl]].

### DSPy (core contributor)

Ziems is listed as a **core contributor** on DSPy, Khattab's declarative framework in which language models are *modules in programs* rather than end products. His agent-trajectory work (tracepress) sits in the same DSPy/MIPROv2-GEPA ecosystem of programmatic LM-system optimization.

### tracepress (creator)

`github.com/Ziems/tracepress` — positioned as trace-mining for LM agents: extract structured signal from recorded agent runs. Complements the DSPy optimization loop (traces as the raw material for reflection-based prompt/program optimization) and the [[concepts/agent-trace-evaluation|agent trace]] analysis space.

## Intellectual Position

Ziems' work clusters on one question: **where does the learning signal in an LM system actually come from?**

- DSPy answers it at the **program** level — signal comes from an optimization loop over metric-scored traces, not from hand-written prompts.
- tracepress answers it at the **infrastructure** level — traces are the asset, so mine them properly.
- Pedagogical RL answers it at the **weight** level — the bottleneck is not the reward but the *sampler*, so the model must be trained to produce its own teachable data.

Together they form a coherent "signal-availability" thesis across prompt → program → weights.

## Network

- **[[entities/omar-khattab|Omar Khattab]]** — MIT CSAIL advisor and senior author on Pedagogical RL; DSPy creator.
- **Souradip Chakraborty** (UMD) — co-first author on Pedagogical RL.
- **Meng Jiang** (Notre Dame) — PhD-side coauthor.
- **Furong Huang** (UMD), **Amrit Singh Bedi** (UCF) — Pedagogical RL coauthors.
- **Laude Institute** — research residency; the institute's backer list (Stoica, Liang, Khattab, Lambert, Wolf, Chollet, Karpathy) places Ziems inside the open-frontier AI research orbit.

## Community Links

- **Website**: https://noahziems.com/
- **X/Twitter**: https://twitter.com/NoahZiems
- **GitHub**: https://github.com/Ziems
- **Google Scholar**: `d5yB82MAAAAJ`
- **LinkedIn**: in/noah-ziems-b42482132

## Sources

- [noahziems.com](https://noahziems.com/) — personal homepage (self-reported roles, projects, handles), scraped 2026-12-02
- [github.com/Ziems](https://github.com/Ziems) — GitHub profile
- [laude.org](https://www.laude.org/) — Laude Institute
- `raw/articles/noahziems.com--pedagogical-rl--4d49d100.md` — Pedagogical RL announcement post
