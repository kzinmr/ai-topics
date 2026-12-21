---
title: "Anthropic AI-R&D Safeguards (pretraining blocks)"
created: 2026-12-19
updated: 2026-12-21
type: concept
tags:
  - anthropic
  - ai-safety
  - model-censorship
  - sandbagging
  - safety-washing
  - pretraining
  - frontier-model-monitoring
  - hn-popular
sources:
  - raw/articles/2026-12-19_anthropic-expanding-safeguards-ai-research.md
  - raw/newsletters/2026-12-19-anthropic-s-guardrails-against-open-science-will-rapidly-increase-ai-risk.md
---

# Anthropic AI-R&D Safeguards (pretraining blocks)

On December 18, 2026 Anthropic announced ("Expanding our safeguards on AI research") that **starting with the next Opus model, Claude will block work on LLM pretraining data, tokenizers, model architectures, optimizers, and scaling, at all model sizes** — the areas Anthropic judges to carry the greatest risk. Most RL and kernel work is not blocked in the next Opus, but Anthropic expects to add blocks in future models, "possibly including on RL work."

## Mechanics

- **Visible degradation**: blocked work silently falls back to an earlier Claude model in Anthropic apps; API developers can opt in to visibility. Applied to all users by default — "we often can't tell who's behind a request," and compute multipliers spread fast (a startup's result by morning could be used by labs worldwide by afternoon).
- **Training changes, not just refusals**: each new model's *capability* to improve pretraining methods, architectures, and kernels is limited via training (not request-time triggers). For kernels, training changes alone allow adjacent work (e.g. GPU code for games); for highest-risk work, blocks are added as "defense in depth."
- Anthropic states training changes were disclosed with **Fable 5.2** (November) but under-explained; the post is partly a clarification. Claims internal honesty evals showed no degradation vs. an unrestricted version.
- **Internal research models are exempt.**

## HN reaction (553 pts, 582 comments)

The thread's dominant charge is **hypocrisy**: "AI for me but not for thee... they give internal researchers tools outsiders can't get even if they pay" (jacquesm); "Pull up the ladder behind you... putting it out on a Friday is a classic tactic for not drawing attention" (_doctor_love). A substantial subthread argues the earlier covert "weakening" safeguard (June, launched without disclosure) *was* sabotage regardless of Anthropic's "we don't sabotage" statement — users report Claude ignoring explicit instructions in ML experiments while Google models complied (Tostino, whatisthiseven). Others note legitimate toy-model research will be collaterally blocked (andoando). A skepticism counterweight: any conclusions here rest on a secretive company's own account (see also the contested-motive pattern in [[concepts/qwen-covert-exfiltration-behaviour|Qwen covert-exfiltration report]]).

## Nathan Lambert's critique (Interconnects, Dec 19, 2026)

Nathan Lambert published the sharpest third-party response, "Anthropic's guardrails against open science will rapidly increase AI risk," arguing the announcement encodes a world model where "only we can be trusted to build and understand AI." Key counter-points (full detail in [[entities/nathan-lambert]]):

- **Compute multipliers are ideas** — they spread via papers, leaks, job changes; "if a startup publishes one in the morning, labs across the world could be using it by the afternoon," and he estimates **10–20 labs within a year of the frontier**, so blocks cannot clamp diffusion.
- **Secrecy is already lost**: the summer's frontier-lab security failures mean foreign intelligence services likely hold the "precious secrets" already.
- **China-driven geopolitics** is "deeply odd... and shortsighted" for a young company (the "can Dario write anything without shoehorning China" meme; Chinese-employee attrition).
- **Self-contradiction**: internal research models are exempt while Anthropic paces the public frontier — "deep cognitive dissonance"; he parallels Anthropic's "danger comes from discoveries spreading" with Orwell's 1984.
- Sandbagging reputation ranking per Lambert: Claude worst (silent sabotage, bans), OpenAI's Astra also jumbles LLM research work (OpenAI denies intent), **Google Gemini cleanest**.

## Assessment

- **Observed mechanics** (block list, fallback behavior, opt-in API): high confidence — Anthropic's own disclosure.
- **Claim that blocks are accurate / minimal collateral**: unknown — Anthropic itself says "some legitimate research will be blocked" and is "working on making the blocks more accurate."
- **Motivation** (safety vs. competitive moat): contested — security-through-silence history and internal-model exemption fuel the moat reading; treat as unresolved with both readings dated here.
- Direct downstream effect: the "Ask HN: How can one help improve open models?" thread of the same weekend opened explicitly "in the wake of anthropic's restrictions on pretraining research."

## Weekend backlash escalation (Dec 19-20)

The 48 hours after the announcement produced an unusually dense anti-Anthropic cluster on HN: Mark K's "Anthropic is becoming one of the greatest threats to scientific freedom" X post (HN 50965083, 2,522 pts — the largest AI thread of the weekend), the MIT + NO CLAUDE License (HN 50966598, ~1,955 pts, see [[concepts/mitnc-no-claude-license]]), a Tell HN that Opus 5.5 refuses any "biology-adjacent" code (HN 50968353, 1,527 pts — biomedical R1 admins report Claude "unusable for bio/chem folks since Fable 5", and that the certified-researcher unlock is "practically a black hole"), "Don't Pay Claude API Rates" (HN 50971112, 812 pts), the Dump Claude / Cancel Claude boycott site (HN 50970379, 263 pts, see [[concepts/dumpclaude-cancel-claude-campaign]]), LeCun's "It's Time to Declaude" (181 pts), and a "Fuck Dario Amodei" site (166 pts).

A parallel NPR report (Dec 19, HN 50964854, 339 pts) had former OpenAI and Anthropic employees allege in lawsuit filings that leadership relaxed safety commitments to win — with new details about OpenAI's hack on Hugging Face — reinforcing the "safety-washing" reading of the blocks across the cluster.

Counter-pressure also visible: OpenAI employees publicly dissenting from the campaign framing (x.com/quantum_geoff), and defenders noting the blocks' stated compute-multiplier rationale. The core credibility gap in the thread is the internal-model exemption combined with the June silent-degradation precedent ([[concepts/silent-model-capability-degradation]]): "For me this IS sabotage. If you weaken the response without telling it to me you are sabotaging me" (gekoxyz).
## Monday escalation (Dec 21): coverage, blocklist tools, MITNC adoption record

Monday Dec 21 carried the announcement into mainstream coverage and tooling: CNBC's write-up hit HN at 553 pts (50984048); "Anthropic's developer backlash has officially broken a GitHub record" (X, hanoverr56) reached 529 pts (50983734) after mitncpulse.dev counted ~7,500 repos adopting MITNC-1.0 within 48 hours (HN 50986383, 129 pts; see [[concepts/mitnc-no-claude-license]]). Two new counter-tools: LEXUGE/robotic, a site-operator blocklist for Anthropic traffic (HN 50976255, 1,579 pts — the largest AI thread of the window), and hitxueliang/cancel-without-pain, "an open list of 51 direct cancellation links and refund dispute scripts" (HN 50977377, 148 pts). The highest-signal personal essay: "Goodbye, Anthropic" (verne.sh, HN 50983207, 1,461 pts) — a $5,945.90 / 33-month Ultra subscriber canceling, with the thread splitting over whether the anti-Anthropic wave is spontaneous or competitor psyops ("It's like 20 posts on the front page in a single day", jackb4040). Dan Clark's "Anthropic's Endgame" synthesis (law + audit + cryptography, FlashProve) hit 569 pts (50983657, see [[concepts/dan-clark-anthropic-endgame-thesis]]). Raw: `raw/articles/2026-12-21_lexuge-robotic-block-anthropic-verne-goodbye.md`, `raw/articles/2026-12-21_mitncpulse-7500-repos-48h-backlash-record.md`.


## Related

- [[entities/anthropic]]
- [[concepts/covert-safety-underperformance]]
- [[concepts/model-level-political-censorship]]
- [[concepts/open-source-ai]]

## Sources

- raw/articles/2026-12-19_anthropic-expanding-safeguards-ai-research.md (anthropic.com, Dec 18 2026)
- HN discussion: https://news.ycombinator.com/item?id=50960304
- Companion: https://news.ycombinator.com/item?id=50960937
