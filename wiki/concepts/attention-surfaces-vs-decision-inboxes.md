---
title: "Attention Surfaces vs Decision Inboxes (Agentic UX Beyond Chat)"
type: concept
created: 2026-12-24
updated: 2026-12-24
confidence: high
tags: [concept, ai-agents, human-ai-interaction, generative-ui, personal-software, agent-design-patterns, human-in-the-loop, agent-orchestration, ai-product, human-agent-collaboration]
aliases: ["attention surface", "decision inbox", "agentic UX"]
sources:
  - raw/newsletters/2026-12-24-attention-surfaces-not-decision-inboxes-agentic-ux-beyond-chat.md
  - raw/newsletters/2026-12-24-attention-surfaces-not-decision-inboxes.body.md
  - https://open.substack.com/pub/hugobowne/p/attention-surfaces-not-decision-inboxes
  - raw/articles/2026-12-24_hugobowne_attention-surface-prompt-gist.md
related:
  - concepts/attention-bottleneck
  - concepts/malleable-software
  - concepts/agent-economics
  - entities/hugo-bowne-anderson
  - entities/eugene-yan
  - concepts/anthropic-agent-team-scaling-evidence
---

# Attention Surfaces vs Decision Inboxes

**Attention surface** is the term Hugo Bowne-Anderson and Eleanor Berger (Vanishing Gradients, Dec 24, 2026) propose for *whatever your agent puts in front of you to show what needs you next* — an inbox, a board, a clickable page. Their argument is a critique of the "decision inbox" wave sparked by Savannah Feder's **Dream** demo (replacing AI chat threads with a ranked queue of decisions): decision inboxes are directionally right but wrong in construction, because they are **UX built for humans when the attention surface is something your agent should build for you**. The design question is what to build for humans versus what to build for agents.

## Why chat hits a ceiling: attention, not tokens, is the scarce resource

- Chat "scales linearly with human time": if every unit of work requires prompting, reading, and deciding the next ask, the number of exchanges per day is capped by the human (Hugo's question on the High Signal podcast, Feb 2025).
- Background agents remove the execution bottleneck and create a consumption bottleneck: ten agents, ten overnight reports — by report seven you can no longer track which assumption in report 2 would change your mind about report 5. Authors' formulation: *"Agents execute in parallel while humans review in series, which makes human judgment and attention the real bottleneck."*
- **Eugene Yan's two-70%-agents example**: an agent that is right on the *same* 70% of tasks can be left alone once you know which; an agent that is right on a *random* 70% requires checking every answer. Yan: "cost per task is a misleading metric; the scarce resource is human attention, not token cost." See [[concepts/agent-economics]].
- Lab-internal evidence: in Anthropic's December 2026 report on scaling agents internally, **over 99% of public messages involve an agent, and reading one week of agent output would take more than ten workweeks** (see [[concepts/anthropic-agent-team-scaling-evidence]]). Outside labs, the same wall ("I'm seriously tired of reading LLM outputs" — Shayan, @ImSh4yy).
- Distinct from [[concepts/attention-bottleneck]] (the model-side context-capacity wall): this is the *human-side* consumption wall.

## Output modality: from walls of text to interactive surfaces

- Thariq (Anthropic): ask the agent for an interactive HTML page instead of Markdown — compare designs side by side, click through diagrams, leave feedback in place.
- Karpathy's progression raw text → Markdown → HTML → interactive simulations: audio is the human-preferred *input* to AIs, vision the preferred *output* (the "10-lane superhighway" into the brain); he wants to point and gesture at things on screen.
- Hugo works "voice in, visuals out" (VIVO) with a gaming controller and editable canvas; Eleanor is the counterexample — "give me text, lists, tables, numbers, yes/no or multiple choice. Show me a canvas and I just feel seasick." Two people on the same projects no longer need the same interface.
- Maggie Appleton's counter: making the pattern work is blocked on agents getting better at concise writing, visual explanation and graphic design; the authors reply it is not blocked, based on their own practice.

## The nine patterns in the "menu"

1. **Single attention inbox** — agents push items from across apps into one prioritized queue worked down to zero (Eleanor's **Flashboard**, run for ~1 year).
2. **Multi-column project board** — one column per project to weigh competing priorities side by side (Hugo's preference; Eleanor tried swimlanes and dropped them).
3. **Generated HTML responses** — interactive page instead of Markdown (Thariq).
4. **Interactive canvas** — collaborate on editable HTML or a marimo notebook (Vincent Warmerdam's guest dossier).
5. **In-context AI HUDs** — Geoffrey Litt's spellcheck analogy: help appears inside the tool you're already in.
6. **Spatial / game-like map** — Harj Taggar turned OpenClaw open loops into a 3D Civilization-style game.
7. **A world you can fly around** — Hugo built 37 apps/games in one night with Opus 5.6, then put them on an explorable island.
8. **An LLM wiki** — agent-maintained linked knowledge base (Karpathy's pattern; cf. this very wiki).
9. (Implicit 9th in the post: the **disposable surface** meta-pattern — when your work changes, the old inbox stops fitting, which is the reason to keep surfaces rebuildable.)

## Architecture: disposable surfaces, durable context

- Split two layers: shared, durable context in markdown files, Git repos and databases (human- and agent-readable, parity via APIs/MCP/GitHub) + ephemeral, personalized interface on top. "The context is the head of the organization" (Berger).
- Maps onto **Grady Booch's disposable vs durable software** and **Jeff Huber's 12-Factor Companies**: disposable software = your personal attention surfaces, agent-built (build your tools); durable software = databases, cloud primitives, Git, shared context (buy your infrastructure, own your context, rent your intelligence) — avoiding SaaS "data jails". Han Chung Lee's gloss: product engineering vs platform engineering; as surfaces become personal, **the UI stops being a moat**.
- Infrastructure precursor: Mitchell Hashimoto's **Rex**, where blocks advertise multiple UI paradigms (terminal vs native GUI) over the same underlying state.
- **Agent-side motto**: Berger's "stupid surface, smart agents" — keep the app plain, push adaptation into agents ("next time give me this in a different format / less frequently / broken down").
- Portability precondition: when Bowne-Anderson moved Dot → Grokbot → Claude Duet, and Berger Hermes → Grokbot, no restart was needed because preferences/skills/context live in their own GitHub repos.
- Maintenance caveat: agent-built software can turn you into your own sysadmin; mitigated by KISS — durable infrastructure bought, personal surfaces simple and disposable.
- Field-validated while writing the post: agents could edit Google Docs but not leave/resolve comments, so in ~1 hour they built a headless **UBIK Doc Studio** with the five features actually used ("the version of Google Docs we actually wanted").
- Future interface mutations cited: Hamel Husain on live multimodal (keyboard-less tasks), Aaron Ng's invisible keyboards, mixed-reality headless agents (Incarna, ismail) — one more reason to own context and keep surfaces disposable. Related: [[concepts/malleable-software]].

## Open questions raised

- The goal is not clearing the queue faster but **shrinking it**: writing down the principle behind each recurring decision extracts you from a loop; as agents improve, which decisions should humans be making at all?
- The post ships a four-phase agent prompt (silent read-only scan → adaptive interview → build plan → build) to bootstrap a personal attention surface.

## The prompt (shipped alongside the essay, Dec 24 2026)

Bowne-Anderson published the actual bootstrap prompt on a gist ([raw](../raw/articles/2026-12-24_hugobowne_attention-surface-prompt-gist.md)), framed as a one-liner you hand to your agent: *"Want your own? Here's the prompt. Hand it to your agent: it looks at how you already work, interviews you, offers a few different layouts, and builds a first version."* The prompt opens:

> Build me a personal attention surface where my AI agents and apps can send updates, alerts, digests, and items that need my attention, and where I can review what matters, respond or act, and hand work back to an agent. The goal is an owned, low-upkeep surface outside any single chat thread or vendor. Do not start coding right away. Work through the four phases below in order.

The four phases (research footprint read-only → adaptive interview → build/verify/wire → teach it how I work) turn the essay's "agent builds the surface" thesis into a runnable artifact. The engineering defaults it bakes in are the operationalized form of the essay's architecture section: **vendor-decoupling** ("outside any single chat thread or vendor"), **idempotent/deduplicated writes**, **untrusted-content rendering hygiene** (treat stored item bodies as untrusted when agents read them back — a prompt-injection-aware default), and a **plain-file standing-feedback loop** ("next time give me this as a slide / show me this less often") that every writing agent reads, so the surface improves across agents rather than one.

## See also

- [[entities/hugo-bowne-anderson]] — author entity page (Flashboard/VIVO/UBIK practice, Maven workshop Jan 21, 2027)
- [[entities/eugene-yan]] — "cost per task is a misleading metric"
- [[concepts/anthropic-agent-team-scaling-evidence]] — the 99% / ten-workweeks numbers
- [[concepts/attention-bottleneck]] · [[concepts/malleable-software]] · [[concepts/agent-economics]]
