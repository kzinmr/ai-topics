---
title: "Codex original-music composition ban (Dec 2026)"
type: concept
created: 2026-12-25
updated: 2026-12-25
confidence: high
tags:
  - codex
  - openai
  - model-censorship
  - capability-withdrawal
  - music
  - copyright
  - platform-control
  - developer-experience
  - controversy
  - music
  - guardrail-fatigue
  - model-behavior
  - hn-popular
related:
  - "[[concepts/codex/codex-safety]]"
  - "[[concepts/guardrail-fatigue-dec-2026]]"
  - "[[concepts/claude-ml-task-refusal-reports]]"
  - "[[concepts/ai-music-copyright]]"
  - "[[entities/openai]]"
sources:
  - raw/articles/2026-12-25_hn_openai-codex-refuses-original-music-composition.md
  - https://github.com/openai/codex/issues/70477
  - https://news.ycombinator.com/item?id=51042083
  - https://news.ycombinator.com/item?id=51036911
  - https://news.ycombinator.com/item?id=51033607
---

# Codex original-music composition ban (Dec 2026)

On December 24, 2026 users discovered that **OpenAI Codex refuses to compose original music
through any text-side route** — generating MIDI, writing notation (ABC/LilyPond-style), or
emitting synthesis code — while still offering to edit existing audio. OpenAI employees
confirmed on X that the block is **intentional**, which turned a routine bug report
(openai/codex#70477) into the clearest documented instance yet of a frontier-lab agent
*removing* a capability from a paid developer product rather than withholding one. The story
reached HN at **491 pts / 219 comments** (item 51042083), with two companion threads at 491/216
(51036911) and 200/74 (51033607).

## The block, verbatim

The system instruction quoted by users in the issue and threads:

> "Never compose music yourself, including notation, MIDI or synthesis in code, even as a
> workaround. You can edit existing audio. Don't suggest or switch generators after a failure.
> Use another model only on explicit request and never to bypass a block."

Three features make this qualitatively different from an ordinary refusal:

1. **Anti-workwrapper clause.** The instruction pre-empts the obvious workaround ("even as a
   workaround") and forbids the agent from *suggesting* an alternative generator after failing —
   the agent is instructed to fail silently rather than route around its own guardrail.
2. **Anti-cross-model clause.** "Use another model only on explicit request and never to bypass a
   block" hard-codes the capability boundary into the harness, so model routing cannot restore it.
3. **It is harness-side, not weights-side.** rfgplk reports that OpenAI does not inject this
   instruction into custom harnesses using the responses/OAuth API, so the same capability is
   available to anyone who does not use OpenAI's own agent loop — i.e. the restriction is a
   product layer, not a model limitation.

## Deliberate, not a regression

Two employee confirmations are the reason this is rated `confidence: high`:

- **Axel Delafosse** (OpenAI), answering "Why is Astra blocked from writing MIDI notes on its own
  now? Is that intended?" — **"Yes"** (x.com/axeldelafosse/status/2136138976587358275).
- **jxnlco** (OpenAI) — "We're aware and working on it over the holidays!!!"
  (x.com/jxnlco/status/2136179199295840456).

The initial community hypothesis (mlyle, HN) that the block was an over-strong system instruction
interfering with the newly shipped sound plugin — "it sounds like a regression, not malice" — was
displaced by those replies, though the two are not mutually exclusive.

## Workarounds reported (unreliable)

| Attempt | Outcome (as reported) |
|---|---|
| Remove the Sound plugin and restart the chat | mlyle claims it works; **zacalot reports it does not** — the agent replies "Please add the Sound plugin so I can generate original music; it isn't available here." |
| Use a custom harness via responses/OAuth API | Bypassable per rfgplk (OpenAI does not inject the instruction there) |
| Reframe as a *derivative* work | nick__m: ask the agent to confirm "restrictions are on original work only", then request a derivative of the first 8 bars of a public-domain classical piece plus your own elements |

The derivative-workaround is the most instructive: the block's boundary is drawn at **originality**
rather than at music as a medium, which is consistent with a copyright-risk rationale rather than a
safety rationale.

## HN readings

- **Product funnel, not copyright** — input_sh links the timing to the just-launched ChatGPT sound
  generator: "Because they just introduced a 'sound generator' and want you to spend more tokens
  using it". altairprime: "one can structure a great deal of mathematical exploration in terms of
  'construct a MIDI file that adheres to the following constraints' … seeing that they just
  released a new music product it's probably just boring greed."
- **Copyright pre-emption** — spongebobstoes, miohtama: anticipation of music-industry litigation
  while the NYT suit is still live; rvz: "'The end of copyright' they said. **Only for poor
  software engineers**, but not for the wealthy musicians and labels that can sue them."
- **Segmentation / two-caste access** — seliopou: "Market segmentation possibilities here are
  endless. Coupled with some doomsday marketing and regulatory capture, seems like revenue
  prospects are good for the major labs." (Same frame as the Daybreak tier, see below.)
- **Constraint-as-capability loss** — the MIDI-constraint framing recurs: MIDI generation is a
  general-purpose constraint-solving substrate (music theory tests, scheduling problems, formal
  specs), so withdrawing it removes a reasoning surface, not just a novelty feature.
- **Staff communication** — robenheimer: "these employees either need to stop replying to messages
  or do a better job of representing their company."

## Why it matters in the December 2026 context

This landed inside a two-week cluster of **capability-withdrawal** events across both leading labs,
which is what made a music-trivia story reach the front page:

| Event | HN | Nature |
|---|---|---|
| Codex refuses original music (this page) | 51042083, 491 | Confirmed deliberate, harness-injected |
| Claude 5.6 drops guaranteed structured outputs, **bills failed attempts** | 51022703, 587 | Documented in vendor docs |
| Opus silently deletes full protein sequences from user SFT data | 51046440, 796 | Intent unresolved |
| "OpenAI is nerfing their models too, even with Daybreak" | 51027707, 568 | Self-reported, refusal of XOR "encryption" exercise |
| Claude pretraining filter removing Anthropic criticism | 51023360, 135 | Disclosed in system-card p.149 |

The pattern the community extracted is not "guardrails exist" but that **capability removal is now
silent, unilateral, and invisible to the paying customer unless they notice** — which is why the
employee confirmation of intent mattered more than the block itself. See
[[concepts/guardrail-fatigue-dec-2026]] for the accumulated grievance record and
[[concepts/claude-ml-task-refusal-reports]] for the Anthropic-side mirror image.

Operationally, the thread converged on one durable practice: treat agent output as untrusted
even for *data* work — lastdong: "We treat any LLM model as a slot machine and have rail guards
(deterministic, tests) in place to make sure code and data are not compromised"; MikeNotThePope:
"There's no way I'm giving an LLM direct access to anything I don't have backed up somewhere
else."

## Related Pages

- [[concepts/codex/codex-safety]] — OpenAI's stated Codex safety posture
- [[concepts/guardrail-fatigue-dec-2026]] — the developer-experience backlash this fed
- [[concepts/claude-ml-task-refusal-reports]] — the Anthropic-side refusal wave
- [[concepts/ai-music-copyright]] — the copyright litigation backdrop
- [[entities/openai]] — vendor page
