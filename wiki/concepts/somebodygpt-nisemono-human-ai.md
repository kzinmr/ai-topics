---
title: "SomebodyGPT — nisemono (counterfeit) human AI"
created: 2026-12-29
updated: 2026-12-29
type: concept
confidence: low
tags: [human-in-the-loop, ai-slop, ai-backlash, hn-popular, human-ai-interaction, consumer-ai, ai-commentary]
sources:
  - raw/articles/2026-12-28_somebodygpt_nisemono-ai.md
  - https://somebodygpt.com/
  - https://news.ycombinator.com/item?id=51086663
---

# SomebodyGPT — nisemono (counterfeit) human AI

**somebodygpt.com** ("Somebody – Let a stranger be your AI") is a deliberately counterfeit chatbot: the
answer to your question is a human stranger on shift with 60 seconds, in a ChatGPT-shaped interface. Its
own copy calls the result "our most human AI yet: slower, moodier and wrong more often", and labels it "a
fake AI, or a **nisemono AI** as it would be called in Japanese" (`nisemono` = counterfeit goods). It
reached **392 points / 177 comments** on HN on 28 December 2026
([item 51086663](https://news.ycombinator.com/item?id=51086663)).

Mechanics (from the server-rendered copy): asking costs credits, answering earns them, everyone starts
with 25. No sign-up, no email, a random name and a device-migration code. Answers may be text or a
drawing. A `+30 sec` escape hatch exists for answering, per the author in the thread.

## Why it is worth recording

It inverts the standard human-in-the-loop arrangement. Instead of a model drafting and a human approving
([[concepts/human-in-the-loop]], [[concepts/human-sandwich]]), a stranger *is* the model and the "upgrade"
is contributed by rotating shifts. The satire is precise on two axes:

- **Latency and accuracy are not the properties users actually verify.** A 60-second stranger answer is
  interface-indistinguishable from a confident hallucination, which is the claim the project is testing.
- **The "AI voice" is doing more work than the AI.** It belongs to the same late-2026 current as
  [[concepts/ai-slop]] critiques: if the felt difference between a model answer and a plausible stranger
  answer is stylistic, then style has become the trust proxy.

## Thread reactions

The thread split along the predictable fault line — is this a critique of AI or a rejection of tooling:

- [mrmarket] "a vibecoded app about centering human fallibility and authenticity. will the irony never
  cease"
- [scrollaway] "'People aren't allowed to make statements via code unless they write the code themselves'
  is what this attitude sums up to. Think about that."
- [JohnLocke4] pushes back on that: code is speech, "the medium for you generating it isn't the crux. The
  idea in your mind is"
- [weinzierl] supplies prior art: **GPTDash – Reverse-Turing-Test** at 39C3 (Chaos Communication Congress)
- [pesterazor] asks for expertise-based question routing; [djbonka] (author) will build it "when there's
  enough volume"
- [go_elmo] defends non-optimization as the point: "I might think I'm best at CS but end up answering
  someone's answer about soy fermentation instead... Friction & Acceptance is central to communication"
- [camoby] supplies the economic lineage: "Look up 'Amazon Mechanical Turk'. People could make money doing
  tasks for people, but it closed down earlier this year."

## Assessment

`confidence: low` — a single-source novelty project with no published traffic, accuracy, or participation
data, and an answer surface that is client-side only. Its durable value is as an artifact of December 2026
anti-AI-slop sentiment and as the first widely-upvoted use of the *nisemono AI* framing; the two useful
lineage links are the 39C3 GPTDash reverse-Turing test and the Mechanical Turk comparison (whose closure,
noted in-thread, removes the paid precedent for this kind of human-answer marketplace).

## Related

- [[concepts/ai-slop]] — the homogenization critique this parodies
- [[concepts/human-in-the-loop]] — the arrangement it inverts
- [[concepts/declaude-community-tracker]] — same-week anti-lab backlash artifacts
- [[concepts/guardrail-fatigue-dec-2026]] — the broader December 2026 backlash cluster

## Sources

- Raw: [[raw/articles/2026-12-28_somebodygpt_nisemono-ai]]
- [somebodygpt.com](https://somebodygpt.com/)
- [HN 51086663](https://news.ycombinator.com/item?id=51086663) — 392 pts / 177 comments
