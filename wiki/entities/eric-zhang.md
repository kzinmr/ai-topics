---
title: Eric Zhang
type: entity
created: 2025-11-17 16:10:46
updated: 2026-12-02
aliases: [ekzhang, Eric Zhang]
status: active
description: "Systems hacker and designer. Creator of bore, sshx, rustpad, and Percival. Former founding engineer at Modal, now at Thinking Machines Lab."
tags: [person]
sources: []
---


# Eric Zhang

**X/Twitter:** [@ekzhang1](https://x.com/ekzhang1)
**Website:** [ekzhang.com](https://www.ekzhang.com/)
**Blog:** [notes.ekzhang.com](https://notes.ekzhang.com/)
**GitHub:** [github.com/ekzhang](https://github.com/ekzhang)
**Resume:** [ekzhang.com/resume](https://www.ekzhang.com/resume)
**Role:** Member of Technical Staff, Thinking Machines Lab; formerly Principal Engineer at Modal
**Location:** New York, NY / Cambridge, MA

## Overview

Eric Zhang (known online as **ekzhang**) is a systems programmer, researcher, and designer who builds tools at the intersection of **distributed systems, programming languages, and interactive software**. He is currently a Member of Technical Staff at **Thinking Machines Lab**, working on multimodal AI systems. Previously, he was a founding engineer and Principal Engineer at **Modal**, where he wrote the serverless container runtime in Rust and helped scale the platform from 50 CPUs / 2 GPUs to over 200,000 CPUs / 9,000 GPUs across multiple clouds.

Zhang's open-source projects are characterized by **extreme polish, practical utility, and educational clarity**. His most popular projects include:

- **bore** (11k+ GitHub stars): A simple CLI tool for making tunnels to localhost in ~400 lines of Rust
- **sshx** (7.4k+ GitHub stars): Fast, collaborative live terminal sharing over the web — "like multiplayer Google Docs but for your terminal"
- **rustpad** (4k+ GitHub stars): Efficient, minimal collaborative code editor, self-hosted, no database required
- **percival** (634+ GitHub stars): Web-based, reactive Datalog notebooks for data analysis and visualization
- **graphics-workshop** (2.2k+ GitHub stars): Self-guided projects for learning computer graphics by writing GPU shaders

He holds an AB in Computer Science and Mathematics and an SM in Computer Science from **Harvard University**, graduating *magna cum laude* with highest honors in his field. Before Modal, he worked at Convex (first hired engineer), Jump Trading (quantitative research), Scale AI (ML infrastructure), and Nvidia (applied deep learning research).

Zhang's personal philosophy, articulated in his "Statement of Purpose," is to **"make better interactive software to empower individuals"** — not just in informatics work, but in creativity, education, and community. He views building software in the open as "a mode of creative exploration" and believes that "computers occupy an integral place in all parts of our daily lives."

## Timeline

| Date | Event |
|------|-------|
| 2017 | Texas All-State Symphony Orchestra: Principal Violist |
| 2019 | Enrolled at Harvard University (AB in Computer Science and Mathematics) |
| Dec 2017 - Apr 2020 | Ranked 7th globally at IOI (International Olympiad in Informatics) |
| Jun 2020 - Aug 2020 | Architecture Intern at **Nvidia** — PVA / Applied Deep Learning Research |
| Dec 2019 - Jun 2020 | Undergraduate Researcher at **Harvard Medical School** |
| May 2020 - Aug 2020 | Research Assistant, Programming Languages Group at **Harvard SEAS** |
| Dec 2020 - Jan 2021 | Software Engineering Intern at **Scale AI** — ML infrastructure |
| Jun 2021 - Aug 2021 | Quantitative Research Intern at **Jump Trading** — US equities and decentralized exchanges |
| 2021 | Created **rustpad** — collaborative code editor (1M+ downloads) |
| 2021 | Created **graphics-workshop** — learn computer graphics by writing GPU shaders |
| Jun 2021 - Oct 2021 | Software Engineer at **Convex** — first hired engineer at seed-stage startup |
| 2021 - 2023 | SM in Computer Science at **Harvard University** |
| 2022 | Created **bore** — localhost tunneling CLI in Rust |
| Aug 2022 | Created **classes.wtf** — course catalog with extremely fast full-text search (HackMIT grand prize winner) |
| Nov 2022 | Created **Dispict** — creative aesthetics tool for discovering art museums using language-image ML models |
| Feb 2022 - Oct 2024 | Founding Engineer at **Modal** — wrote serverless container runtime in Rust |
| Sep 2021 | Created **µKanren-rs** — featherweight relational programming language in Rust |
| Nov 2024 - Oct 2025 | Principal Engineer at **Modal** — infra research lead, technical direction |
| Oct 2025 - Present | Member of Technical Staff at **Thinking Machines Lab** |
| 2025 | Created **sshx** — collaborative terminal sharing over the web (7.4k+ stars) |
| 2025 | Created **ssh-hypervisor** — "SimCity for VMs" — Firecracker microVMs provisioned on SSH connection |
| 2025 | Developed **Modal Notebooks** — modern cloud notebooks with real-time collaboration and GPUs |
| 2025 | Published "ssh-hypervisor: SimCity for VMs" — reflecting on building systems projects with AI tools |
| 2026 | Active development on opencode-tools ecosystem |
| Oct–Nov 2026 | Created & iterated on **Resin** — composable library for building LLM inference engines (Rust Engine + pluggable kernels + tiered KV-cache storage) |

## Core Ideas

### Software as Creative Exploration

Zhang views open-source development as **"a mode of creative exploration"** — a way to quickly act on inspiration, delve into new topics, and make tools that improve people's lives. This philosophy manifests in his project choices: rather than building for market demand, he builds what interests him and what he believes will be useful.

> "I view building software in the open as a mode of creative exploration. It lets me quickly act on inspiration, delve into new topics, and make tools that improve people's lives."

His projects span programming languages (µKanren-rs), distributed systems (Modal runtime), computer graphics (graphics-workshop, rpt), creative tools (Dispict), and developer infrastructure (bore, sshx, rustpad). Each project is a learning vehicle as much as a product.

### Extreme Minimalism and Polish

Zhang's projects are characterized by **extreme attention to user experience and code quality**:

- **bore** achieves localhost tunneling in ~400 lines of Rust. The simplicity is deliberate — a single binary with no dependencies, easy to audit and deploy.
- **rustpad** is a collaborative code editor that requires no database — the entire state lives in memory, making it trivially deployable.
- **sshx** provides "multiplayer Google Docs for your terminal" with end-to-end encryption, predictive local echo (inspired by Mosh), and globally distributed relay nodes — all from a single command.

His philosophy: **the best tools are the ones that disappear**. They should work immediately, require no configuration, and get out of the user's way.

### Systems Thinking from First Principles

Zhang's Harvard education in both mathematics and computer science gives him a **first-principles approach** to systems design. At Modal, he:

- Wrote the container runtime from scratch in Rust
- Built a content-addressed file system for container images with tiered caching over petabytes of data
- Designed a serverless HTTP stack with distributed TLS relays
- Implemented container sandboxing via gVisor and eBPF network infrastructure
- Created a WireGuard-based VPN for secure inter-container communication

Each of these systems was built from the ground up rather than assembled from existing components. This reflects his belief that **understanding the fundamentals is essential to building reliable systems**.

### Interactive Software as Empowerment

Zhang's "Statement of Purpose" articulates a vision of software that **empowers individuals** across all domains — not just professional developers:

> "My most fundamental belief is that computers occupy an integral place in all parts of our daily lives: not just in informatics work, but also in creativity, education, community, and the people who rely on it."

This belief manifests in projects like:
- **Dispict**: Using language-image ML models to help people discover and engage with art
- **Percival**: Web-based Datalog notebooks that make logic programming accessible for data analysis
- **Composing Studio**: Collaborative music composition tools
- **classes.wtf**: Making Harvard's course catalog searchable and browsable

### AI-Assisted Systems Programming

In "ssh-hypervisor: SimCity for VMs" (2025), Zhang documented his experience building a hypervisor hooked up to SSH — where users get a fresh Firecracker microVM on each connection — using AI tools. His reflection is nuanced:

> "While AI tools made coding a lot faster (thousands of lines in minutes), they don't replace the need for systems understanding."

He found that AI accelerated the mechanical work of writing code but didn't eliminate the need for architectural thinking, debugging skills, or understanding the underlying systems. The hypervisor project would have taken 1-2 weeks in the past; with AI, he completed it in a weekend — but the design decisions, debugging, and systems thinking were still entirely his.

### The Weekend Project Ethos

Zhang values **small, complete projects** that can be built and shared quickly. His "What's Eric Working On?" page lists current projects, "small bites" (shorter-term experiments), and "indefinitely postponed" ideas — reflecting a creative process that moves fluidly between sustained focus and playful exploration.

> "Back in high school and college, I used to make a lot of smaller, fun projects over the weekend and share them with people. I don't do this as much now with a job... I think that's sad though."

The ssh-hypervisor project was his attempt to recapture this ethos — building something fun and useful in a weekend, sharing it publicly, and letting the creative side take over.

## Key Quotes

> "I view building software in the open as a mode of creative exploration. It lets me quickly act on inspiration, delve into new topics, and make tools that improve people's lives."

> "My most fundamental belief is that computers occupy an integral place in all parts of our daily lives: not just in informatics work, but also in creativity, education, community, and the people who rely on it."

> "While AI tools made coding a lot faster (thousands of lines in minutes), they don't replace the need for systems understanding."

> "Back in high school and college, I used to make a lot of smaller, fun projects over the weekend and share them with people. I don't do this as much now with a job. I think that's sad though."

> "I aim to make better interactive software to empower individuals."

## Key Projects

### Resin (2026)
[[concepts/resin]] — an experimental **library of building blocks for building LLM inference engines** ([github.com/ekzhang/resin](https://github.com/ekzhang/resin)). Core is a headless Rust `Engine` (scheduler + KV cache + metrics server); users write model-specific forward-pass kernels in Python for their own hardware. Ships with **tiered prefix-cache storage** (CPU DRAM out of the box; SSD/remote via the same interface) to expand KV/recurrent-state memory beyond VRAM via async fetches. Zhang's team used it to "vibe-code" standalone engines for DeepSeek-V4.1-Flash and GLM-5.3-Flash on Blackwell GPUs in ~12 hours with throughput rivaling vLLM/SGLang. Explicitly *not* production software — SGLang/vLLM for production; Resin for hacking on new models/hardware.

### bore (11k+ GitHub stars)
A simple CLI tool for making tunnels to localhost. Written in Rust, ~400 lines, no dependencies. Solves the common problem of exposing local services to the internet without complex configuration.

### sshx (7.4k+ GitHub stars)
Fast, collaborative live terminal sharing over the web. End-to-end encrypted (Argon2 + AES), globally distributed mesh via Fly.io, predictive local echo inspired by Mosh. One command generates a shareable URL.

### rustpad (4k+ GitHub stars)
Efficient, minimal collaborative code editor. Self-hosted, no database required. 1M+ downloads. Built as a practical alternative to cloud-based editors that require accounts and subscriptions.

### graphics-workshop (2.2k+ GitHub stars)
Self-guided projects for learning computer graphics by writing GPU shaders. Runs in real time on modern GPUs without extra software. Used by thousands of self-learners after gaining popularity in /r/gamedev.

### percival (634+ GitHub stars)
Web-based, reactive Datalog notebooks for data analysis and visualization. Makes logic programming accessible for interactive data exploration.

### classes.wtf
Harvard course catalog with extremely fast full-text search. Built at HackMIT 2021 (grand prize winner). Uses DuckDB for extremely fast queries.

### ssh-hypervisor
"SimCity for VMs" — a Go-based SSH server that dynamically provisions Firecracker microVMs. Users SSH in and get a fresh or restored VM instance. Built in a weekend using AI tools.

### Dispict
Creative aesthetics tool for discovering art museums using language-image ML models. Helps users curate personalized museum experiences from Harvard Art Museums' 200,000+ digitized works.

### µKanren-rs
Featherweight relational programming language in Rust. Implementation of µKanren for a graduate programming languages design seminar at Harvard.

### rpt
Photorealistic path tracer for rendering 3D scenes. Won top project out of 100 students in MIT's computer graphics class (6.837, Fall 2020).

### Modal Infrastructure
- Serverless container runtime in Rust (original author and architect)
- Content-addressed file system for container images with tiered caching
- Serverless HTTP stack with distributed TLS relays
- Container sandboxing via gVisor and eBPF network infrastructure
- WireGuard-based VPN
- Modal Notebooks with real-time collaboration and GPUs

## Recent Notes

- **"Google published about attention residuals before mHC and Kimi" (Nov 30, 2026):** react
  ed to Google Research's *Supercharging transformer residual connections* post (DeepCrossA
  ttention / DCA, ICML 2025) — "not an arch researcher, but I didn't realize Google publish
  ed about attention residuals before mHC and Kimi! I need to give google more credit in my
  mind, have been desensitized after the TurboQuant thing haha."
  [tweet](https://x.com/ekzhang1/status/2126714350677496074) ·
  https://research.google/blog/supercharging-transformer-residual-connections/
  Notable as a *credit reassessment* rather than a discovery: Zhang's audience treats the
  dynamic-residual wave (Moonshot's attention residuals, DeepSeek's mHC, Thinking Machines'
  Inkling 2) as lab-original work, and he did not know DCA predated them. Also a candid
  warning about how fast credibility is spent — a prior overhyped result ("the TurboQuant
  thing") had flattened his prior on Google's architecture work. See
  [[concepts/dynamic-residual-routing]] and
  [[raw/articles/2026-11-27_google-research_deepcrossattention-residual-connections]].
- **Public Inkling 2 Mini demo endpoint on Modal (Nov 21, 2026):** posted a "just for fun"
  hosted chat UI for **Inkling 2 Mini** at
  `https://ekzhang--inkling2-mini.us-east.modal.run/`, explicitly noting it also exposes a
  `/v1/chat/completions` URL "for your agent" — i.e. an OpenAI-compatible endpoint on top of
  Modal serverless containers. The page's own `<title>` is **Resin**, so the demo is built on
  his Rust inference-engine library ([[concepts/resin]]) rather than a stock server — the same
  project he was iterating on in late October. The endpoint has since been taken down (HTTP 404
  when probed 2026-11-24), consistent with a throwaway demo rather than a maintained service.
  See [[concepts/inkling]] §Inkling 2 Mini.
- **Resin: composable inference-engine library (Oct 30 – Nov 4, 2026):** shipped and
  iterating on [ekzhang/resin](https://github.com/ekzhang/resin), a Rust `Engine`
  (scheduler + KV cache + metrics) plus pluggable Python kernels — "just code" for
  building inference engines. Added **tiered KV-cache storage** (expand GPU KV/recurrent
  state with host CPU memory or other tiers via async fetches; SSD/Mooncake possible via
  the same lookup/store/load interface).
  Docs: https://github.com/ekzhang/resin/blob/main/docs/cache-storage.md
  See [[concepts/resin]].
- **Web-software taxonomy via Bret Victor (Nov 4, 2026):** while reflecting on web
  software, resurfaced a 2021 journal split — (1) information software (documents),
  (2) manipulation software (tools), (3) communication software (chat) — pointing to
  Bret Victor's *Magic Inks* as the best articulation.
  https://worrydream.com/MagicInk/MagicInk.pdf
- **openjev-sglang: open-model Jev clone on SGLang (Sep 20–21, 2026):** shipped
  [ekzhang/openjev-sglang](https://github.com/ekzhang/openjev-sglang), a server
  implementing the TypeSafe/Jev HTTP API with Qwen3.6-35B-A3B on SGLang 0.5.19
  (Rust frontend, radix caching, breakable prefill CUDA graphs), deployed on Modal
  with B200 containers. Inference is prefill-only: N+1 one-token calls read answer
  labels off logits via `token_ids_logprob`, with a radix-cache-warming prefix call.
  Also ran a $5 / 10-minute SFT on Tinker to make Qwen respond better to Jev-style
  prompts, claiming +8% on GPQA Diamond and +12% on MMLU-Pro, and benchmarked
  @jaredpalmer's Kev for comparison. Explicitly flagged that SGLang RadixAttention
  batching is assumed but unverified. See
  [[concepts/system-one-models]] and
  [[raw/articles/2026-09-21_github_ekzhang-openjev-sglang]].
- **jax-js maturity (Sep 4, 2026):** told @JesseMMichel that jax-js is "very ready,"
  supporting broader coverage than TensorFlow.js and running "quite a bit faster";
  also highlighted a differentiable programming-languages demo (Fluent by mlajtos).
  Docs: https://jax-js.com/docs/README
- **"RL is the 2026 big data" (Aug 28, 2026):** while reading for the NY Systems
  Reading Group, quipped that RL resembles the 2014 "big data" wave — "really simple
  ideas, and just scale it up a ton: add fault-tolerance, evolving standards,
  schedulers, observability, queues, 12 competing frameworks." A systems-engineering
  reading of the RL boom: the differentiator is plumbing, not algorithms.
  (NY SRG: https://notes.ekzhang.com/events/nysrg)

## Related Wikilinks

- [[concepts/multimodal]] — Serverless compute platform he helped build
- [[entities/thinking-machines-lab]] — His current employer
- [[concepts/rust-programming]] — His primary systems language
- [[concepts/firecracker]] — Lightweight hypervisor used in ssh-hypervisor
- [[concepts/datalog]] — Logic programming language used in Percival
- [[concepts/rust]] — rustpad, sshx, Percival

## Sources

- [Eric Zhang Website](https://www.ekzhang.com/)
- [Eric Zhang Resume](https://www.ekzhang.com/resume)
- [Eric Zhang Projects](https://www.ekzhang.com/projects)
- [What's Eric Working On?](https://notes.ekzhang.com/software/status)
- [GitHub: @ekzhang](https://github.com/ekzhang)
- [X/Twitter: @ekzhang1](https://x.com/ekzhang1)
- [sshx Blog Post](https://www.blog.brightcoding.dev/2025/09/13/sshx-a-secure-web-based-collaborative-terminal-for-effortless-session-sharing/)
- [ssh-hypervisor Blog Post](https://ss.ekzhang.com/p/ssh-hypervisor-simcity-for-vms)
- [LinkedIn: Eric Zhang](https://linkedin.com/in/ekzhang)
- [Read.cv: Eric Zhang](https://read.cv/ekzhang)
- [The Org: Eric Zhang at Thinking Machines Lab](https://theorg.com/org/thinking-machines-lab/org-chart/eric-zhang)
