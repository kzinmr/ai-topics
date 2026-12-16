---
title: Google DeepMind
created: 2026-05-15
updated: 2026-12-16
type: entity
tags:
  - company
  - google
  - lab
  - agi
  - agentic-engineering
  - ai-agents
  - tool
sources:
  - raw/articles/2026-10-28_gemini-4-carbon.md
  - raw/articles/2026-05-25_deepmind-agents-at-scale-youtube.md
  - raw/newsletters/2026-05-13-the-ai-cursor-arrives.md
  - raw/newsletters/2026-08-06-ainews-jeff-sanjay-oriol-and-quoc-depart-deepmind-demis-to-chair-koray-to-svp-wh.md
  - raw/newsletters/2026-08-07-ainews-amd-buys-taalas.md
  - https://deepmind.google/blog/ai-pointer/
  - https://blog.google/company-news/inside-google/message-ceo/next-chapter-ai-momentum/
---

# Google DeepMind

| | |
|---|---|
| **Founded** | 2010 (as DeepMind); merged with Google Brain 2023 |
| **Leadership** | Koray Kavukcuoglu (SVP); Sir Demis Hassabis (Chair, GDM & Chief Scientist, Alphabet) |
| **Parent** | Alphabet Inc. |
| **HQ** | London, UK |
| **Known for** | AlphaGo, AlphaFold (Nobel Prize 2024), Gemini, AlphaZero, AI Pointer / Magic Pointer |
| **Mission** | "Solve intelligence, then use that to solve everything else." |

## Overview

Google DeepMind is Alphabet's central AI research laboratory, formed in 2023 by merging the original DeepMind (founded 2010 by Demis Hassabis, Shane Legg, and Mustafa Suleyman) with Google Brain. It is one of the world's most influential AI research organizations, responsible for landmark achievements in reinforcement learning (AlphaGo, AlphaZero), protein folding (AlphaFold, 2024 Nobel Prize in Chemistry), and large language models (Gemini family).

### Leadership Reorganization (August 2026)

On August 5, 2026, Sundar Pichai announced major leadership changes:

- **Demis Hassabis** transitioned from CEO to **Chair of Google DeepMind and Chief Scientist of Alphabet**. He will focus on shaping the future of AGI and continue leading Isomorphic Labs.
- **Koray Kavukcuoglu** (former CTO of GDM and Chief AI Architect) was promoted to **SVP of Google DeepMind**, reporting directly to Sundar Pichai. He oversees Gemini model development, Frontier AI research, and the Gemini app and developer teams.
- **Jeff Dean** departed after 27 years at Google, launching an independent public benefit corporation with **Sanjay Ghemawat** focused on ML, science, and engineering. Google is a founding investor and Cloud partner.
- **Oriol Vinyals** and **Quoc Le** also departed to co-found **Discovery Loop** (see [[entities/discovery-loop]]) alongside Dean and Ghemawat — a Public Benefit Corporation whose mission is to "automate machine research" (announced via Jeff Dean's X post, Aug 5, 2026). The four founders represent ~100 combined years of Google's infrastructure and research leadership (MapReduce, BigTable, TensorFlow, Gemini architecture, Google Brain).

**Key metrics as of August 2026:** Gemini app 950M+ MAU, Gemma 900M+ downloads, upcoming Gemini 4 model.

Source: [Google Blog](https://blog.google/company-news/inside-google/message-ceo/next-chapter-ai-momentum/)

## Agents at Scale (May 2026)

On May 24, 2026, DeepMind engineers Ian Ballantyne and KP Sawhney presented a panel at the AI Engineer Conference on how Google DeepMind runs agents internally.

### Antigravity IDE & Agent Manager
DeepMind uses **Antigravity**, an internal IDE (Visual Studio–like) with a built-in agent manager. Users can spawn multiple agents on different projects, each with their own planning system, to-do lists, and browser interaction capability. A scratch pad reveals the agent's reasoning trace for debugging and intervention.

### Token Quotas & Resource Control
- DeepMind employees have **lower token quotas than paying customers** — by design
- SRE teams monitor clusters 24/7; if an internal team spikes usage, they get a call to stop
- Quota management described as "brute force"

### Skills Libraries
- Large library of skills built by domain experts
- **Darwinian selection**: "making sure that only the best ones survive"

### Deep Research Pipeline Evolution
Moving from passing massive context blobs toward **shared file system collaboration** between pipeline components.

### Model Mixing
Combining cheap models like [[entities/gemma-4|Gemma 4]] ("effectively free from a quota perspective") with advanced models for critical components.

### Code Review Automation
Per-language auto-review models fine-tuned on style guides and good code examples.

**Source:** AI Engineer Conference panel — [YouTube](https://www.youtube.com/watch?v=7gujZrJ9L5I)


## AI Pointer / Magic Pointer (May 2026)

On May 12, 2026, Google DeepMind unveiled an experimental **AI-enabled pointer** powered by Gemini — the first major rethinking of the mouse cursor in over 50 years. The system understands not only *where* the user is pointing, but *what* they are pointing at and *why it matters*.

**Authors:** Adrien Baranes and Rob Marchant

**Core insight:** "Because a typical AI tool lives in its own window, users need to drag their world into it. We want the opposite: intuitive AI that meets users across all the tools they use, without interrupting their flow."

### Four Interaction Principles

1. **Maintain the flow** — AI capabilities should work across all apps, not force users into "AI detours." Point at a PDF for a summary, hover over a table for a chart, highlight a recipe to double ingredients — all without leaving the current application.

2. **Show and tell** — Replace verbose text prompts with visual context. The AI-enabled pointer captures visual and semantic context around the cursor, letting the computer "see" what's important. Point at a word, paragraph, image region, or code block — the AI knows what you need.

3. **Embrace the power of 'This' and 'That'** — Support deictic language (words like "this" and "that" that depend on physical reference). Users can say "Fix this," "Move that here," or "What does this mean?" while pointing — no detailed prompting required.

4. **Turn pixels into actionable entities** — Convert raw screen pixels into structured, typed objects (places, dates, to-do items) that users can interact with. A handwritten note becomes an interactive to-do list; a paused video frame becomes a booking link for a restaurant.

### Product Integrations

- **Google AI Studio demos** (live May 12, 2026): Two interactive demos — edit an image and find places on a map, both operable by pointing and speaking
- **Gemini in Chrome**: Users can point at specific parts of a webpage and ask questions via Gemini, instead of composing full text prompts
- **Magic Pointer on Googlebook**: System-level AI pointer launching on Google's new Gemini-powered laptop line (announced May 12, 2026). Activates when wiggling the cursor, provides contextual suggestions
- **Google Labs' Disco**: Planned future integration for experimental concepts

**YouTube demo:** https://www.youtube.com/watch?v=pZNzfQLgGsA

### Strategic Significance

The AI Pointer represents a shift from **chat-box AI** to **ambient/operating-layer AI** — AI that reads context where work is already happening rather than waiting for prompts in a separate window. This aligns with the broader industry trend toward agentic AI that operates within existing workflows (see also: [[concepts/computer-use]], [[concepts/agentic-engineering/context-window-management]]).

## Key Achievements

| Achievement | Year | Significance |
|---|---|---|
| **AlphaGo** | 2016 | Defeated world champion Lee Sedol 4-1 at Go |
| **AlphaZero** | 2017 | Generalized to chess, shogi; superhuman in hours |
| **AlphaFold 1/2** | 2018/2020 | Solved protein folding (median GDT 92.4 at CASP14) |
| **AlphaFold 3** | 2024 | Extended to DNA, RNA, small molecules |
| **Gemini** | 2023+ | Multimodal LLM family; integration into Google products |
| **AI Pointer** | 2026 | Context-aware cursor; AI at the operating layer |
| **AlphaProof Nexus** | 2026 | LLM+Lean formal proof search; 9 Erdős problems solved |
| **Gemma 4** | 2025-26 | Open-weight models; MTP drafters for 3x faster inference |

### WeatherNext 2 — Cyclone Forecasting Breakthrough (August 2026)

Google DeepMind open-sourced **WeatherNext 2** (published in *Nature*) with **code and model weights** — a high-impact AI-for-science release:

- **~1 extra day of lead time** on tropical cyclone forecasting — described as "about a decade of forecasting progress in a single jump"
- **Probabilistic ensemble**: ~1,000 forecast members per storm
- **Validated real-world case**: predicted Hurricane Melissa's **Category 5 landfall 5 days ahead with 80% confidence**
- **Significance**: a concrete demonstration of DeepMind's weather/AI-science lineage (continuing GraphCast/GenCast work) now shipping as open weights

See also [[concepts/open-science]] and [[concepts/ai-mathematics-theorem-proving]] for adjacent AI-for-science themes. (Source: AINews via DeepMind blog, 2026-08-07)

### Genie 4 — Real-Time Multimodal World Model (October 2026)

DeepMind announced **Genie 4** (Oct 27, 2026), its fourth-generation world model: real-time interactive simulation with photorealism, physics/human-action realism, **native audio + interactive dialogue**, and natural-language steering. Architecture splits planner and renderer: **Gemini 3.8 Flash runs as an in-the-loop guiding agent** (goal decomposition, frame verification, re-planning), Gemini Omni grounds appearance/behavior; Gemini 4 Argon + Gemini Robotics experiments interleave task steps as captions (Apptronik Apollo checkers demo). Research preview via Project Genie (AI Ultra) and Gemini API/AI Studio early access. Stated research direction: **hybrid world models** (code/language reasoning + pixel-level simulation). See [[concepts/genie-4]]. (Source: DeepMind blog, HN 920 pts)

### Gemini 4 Carbon — Cyber/Long-Horizon Frontier Model (October 28, 2026)

Two days after Genie 4, DeepMind announced **Gemini 4 Carbon**, its strongest model, marketed on cybersecurity defense and long-horizon endurance: #1 on Artificial Analysis Intelligence Index v5.0 (59), SEC-bench Pro **88.2%**, ExploitGym **54.8%**, CWE-bench **71.0%**, WebDev Arena #4 (1768 elo), with internal teams running it **for days** on multi-step engineering tasks. Released at Argon's introductory price ($2/$10 per 1M) and **capability-gated** — cyber defenders first via the Fairwind Program, under the U.S. government's voluntary pre-release testing process. Alignment claims are quantified as product features (Terminal-Bench 4.0 cheating 0.0% success, Gray Swan IPI 0.0% ASR, overreach −26% / under-service −29%); all are vendor-reported. See [[concepts/gemini/gemini-4-carbon]]. (Source: Google blog, HN 943 pts)

## 2026-11-27: agents running Gemini experiment compute

On Google's podcast (reported 25 Nov, The Decoder), **Koray Kavukcuoglu** (VP of Research, Gemini development) said AI agents now control part of DeepMind's compute to run their own experiments for the next Gemini model, while insisting the lab remains far from full recursive self-improvement. Two other claims in the same appearance: DeepMind has consolidated specialized project teams (AlphaFold, nuclear fusion) onto **a single general-purpose algorithm** for both science and products, and each Gemini generation is a **hand-built one-off** rather than a fixed architecture, with parallel teams on successors.

Stated safety measure: DeepMind does **not reward the agents' internal Chain of Thought** during training, so intentions stay unfiltered and reviewable. HN context (samuelknight): once models run experiments better than humans, "the last ingredient for RSI is research taste"; theptip links METR's 2026-11-05 and 2026-11-24 posts on interpreting recent AI R&D acceleration as the adjacent evidence base. Company framing, single source - confidence medium on the quotes, low on how much autonomy "control part of the compute" actually implies. Raw: `raw/articles/2026-11-25_the-decoder_deepmind-agents-control-compute.md`.

## 2026-12-15: Melvin Johnson on DeepMind's frontier turnaround (Lenny's Podcast)

Lenny's Newsletter ran "**Google is cooking: Inside DeepMind's non-stop push to win the frontier**" (Dec 15, 2026) — a podcast episode with **Melvin Johnson** subtitled "How on earth did Google take the AI lead?", framing the arc from "cooked" to shipping **the model of the year with Neon** ([[concepts/gemini/gemini-4-neon]]). The free page exposes only the shownotes, which anchor the story in: Elon Musk's "Neon seems to be a banger" endorsement, developers daily-driving Gemini Neon in Cursor, Logan Kilpatrick's "most ambitious pre-training run" announcement, and links to the [[concepts/gemini/gemini-4-carbon]] and Gemini 4 Argon launch posts. Substance of the interview is audio-gated, so organizational claims are not captured here — logged as a reference candidate for a future DeepMind-organization section if a transcript surfaces.

Source: https://www.lennysnewsletter.com/p/google-is-cooking (raw: `raw/newsletters/2026-12-15-google-is-cooking-inside-deepmind-s-non-stop-push-to-win-the-frontier.md`)

## Related Entities

| [[entities/demis-hassabis]] — Chair, Google DeepMind & Chief Scientist, Alphabet
| [[entities/koray-kavukcuoglu]] — SVP, Google DeepMind
| [[entities/jeff-dean]] — Former Google Senior Fellow; launching independent PBC
- [[entities/mustafa-suleyman]] — Co-founder; now Microsoft AI CEO
- [[entities/sara-hooker]] — Researcher; "The Hardware Lottery" author
- [[entities/ivan-leo]] — Google DeepMind researcher; self-extending agents
- [[entities/gemma-4]] — Open-weight model family from DeepMind
- [[concepts/gemini/gemini-enterprise-agent-platform]] — Google Cloud's enterprise AI agent platform

## Related Concepts

- [[concepts/alphaevolve]] — DeepMind's Gemini-powered evolutionary coding agent
- [[concepts/alpha-proof-nexus]] — DeepMind's LLM+Lean formal proof search system (May 2026)
- [[concepts/agents/computer-use]] — Computer use as an agent modality
- [[concepts/agentic-engineering]] — AI moving from chat boxes into operating layers
- [[concepts/deep-research-agent-from-scratch]] — Ivan Leo's research agent workshop
