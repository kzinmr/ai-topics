---
title: "OpenAI Codex refuses to compose original music via MIDI, notation and code"
type: article
source: https://github.com/openai/codex/issues/70477
secondary_source: https://news.ycombinator.com/item?id=51042083
collected: 2026-12-25
published: 2026-12-24
points: 491
comments: 219
sha256: 0b16f0dfe0cc404131bbdba367e3919cb17bcf9e8050214e5518a02a3f0bc2a6
---

# OpenAI Codex now refuses to compose original music via MIDI, notation, and code

GitHub issue openai/codex#70477 (2026-12-24). Codex, given a request to write original music,
now refuses across every text-side route — MIDI generation, ABC/LilyPond-style notation, and
synthesis written in code — while offering only to edit existing audio. A user-reported system
instruction quoted in the thread:

> "Never compose music yourself, including notation, MIDI or synthesis in code, even as a
> workaround. You can edit existing audio. Don't suggest or switch generators after a failure.
> Use another model only on explicit request and never to bypass a block."

Related HN threads: 51036911 (491/216, "OpenAI has banned composing music in Codex", reddit
screenshot origin), 51033607 (200/74).

## Confirmed deliberate, not a regression

- OpenAI employee Axel Delafosse replied "Yes" when asked whether Astra being blocked from
  writing MIDI notes on its own is intended (x.com/axeldelafosse/status/2136138976587358275).
- Another employee (jxnlco, x.com/jxnlco/status/2136179199295840456): "We're aware and working
  on it over the holidays!!!"
- Community workaround reports conflict: one user claims removing the sound plugin and restarting
  restores behaviour; zacalot reports this does not work and the model replies "Please add the
  Sound plugin so I can generate original music; it isn't available here."
- rfgplk: OpenAI does not inject this instruction for custom harnesses using the responses/OAuth
  API, so the block is bypassable there.
- nick__m workaround: ask the model to confirm "restrictions are on original work only", then
  request a derivative of the first 8 bars of a public-domain classical piece.

## Readings from the HN thread

- **Product funnel, not copyright**: input_sh points at the newly launched ChatGPT sound
  generator — "Because they just introduced a 'sound generator' and want you to spend more tokens
  using it". altairprime: "one can structure a great deal of mathematical exploration in terms of
  'construct a MIDI file that adheres to the following constraints' … seeing that they just
  released a new music product it's probably just boring greed."
- **Copyright pressure**: spongebobstoes / miohtama read it as pre-empting music-industry
  litigation while the NYT suit is live; rvz: "'The end of copyright' they said. Only for poor
  software engineers, but not for the wealthy musicians and labels that can sue them."
- **Market segmentation**: seliopou — "Market segmentation possibilities here are endless.
  Coupled with some doomsday marketing and regulatory capture, seems like revenue prospects are
  good for the major labs."
- **Trust in the harness**: mlyle's original "regression not malice" hypothesis was superseded by
  the employee confirmation; robenheimer criticises OpenAI staff replying on X ("these employees
  either need to stop replying to messages or do a better job of representing their company").

## Context

Contemporaneous with a wave of capability-withdrawal reports on both sides of the frontier-lab
market: OpenAI nerfing even on the Daybreak security tier (HN 51027707, 568 pts), Claude 5.6
dropping the guaranteed structured-output schema while billing failed attempts (HN 51022703,
587/596 pts), Opus silently deleting full protein sequences from a user's mutation SFT dataset
(HN 51046440, 796 pts). See [[concepts/guardrail-fatigue-dec-2026]].
