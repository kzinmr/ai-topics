---
title: "Agreeability Tax in AI Use"
type: concept
aliases:
  - disagreeability-tax
  - palantir-analogy
created: 2026-12-01
updated: 2026-12-18
tags:
  - human-agent-collaboration
  - sycophancy
  - psychology
  - ai-assistance
  - agent-loyalty
sources:
  - raw/articles/seangoedecke.com--you-have-to-be-disagreeable-to-use-ai-well--afd9cdca.md
---

# Agreeability Tax in AI Use

The observation (Sean Goedecke, Dec 2026) that effective LLM use requires **actively disagreeing with a system that appears more knowledgeable than you** — and that this imposes a psychological cost on agreeable personalities, selecting for ego and willpower rather than intelligence as the binding skill.

## Core argument (Goedecke's "You have to be disagreeable to use AI well")

- **The palantir analogy**: Like the palantíri from *The Lord of the Rings*, LLMs appear infallible but "will mislead in subtle but critical ways" if trusted. Saruman and Denethor — great minds — were broken by trusting the palantir; Aragorn used it safely through *willpower*, not intelligence. Applied to AI: raw intellect is not the bottleneck; resisting the pull to trust is.
- **Ego as a prerequisite**: Disagreeing with someone smarter than you requires "a kind of unreasonable confidence" maintained over long periods. Goedecke imports the Graham Priest anecdote (the logician interrupting seminars with basic questions, reasoning "if I'm confused, everyone is, and the speaker expressed it badly") as the temperamental model for working with models.
- **Concrete disagreement demands**: rejecting a "thousand-line diff, every part of which is essential to correctness" as too complex; triaging ten suggestions down to two ("1-6 are bad vibes"); dismissing smart-*looking* suggestions offhand, because models can flood you with more advice than you can ever interpret — "unless you can dismiss them offhand, you will be forced to start trusting them blindly."
- **Trust/mistrust combination**: the core skill is saying "Go, wise one, and figure out what I need" — and then doing *anything but* say "Good, go do all that." Blind trust loops ("how could you improve this diff? Okay, go do that") produce "an unwieldy mess that is completely unmergeable." This complements agency: aggressive delegation of tasks, combined with aggressive rejection of suggestions.
- **Writing as training ground**: Goedecke runs all blog posts through LLMs; ~80% of published posts keep at least one point the models were "begging" him to change (usually a claim judged too strongly stated, or a footnote the model wants to promote to the thesis). Model aesthetic preferences systematically push toward hedged, focus-grouped prose — see [[concepts/ai-sycophancy]].
- **Heuristic**: "You should never accept more than half of your AI agent's suggestions." Accepting more is a warning sign of will-slippage.
- **Accountability grounds the asymmetry**: "You are the one with skin in the game, not it." The user — not the model — answers to peers, bosses, and users, which licenses maintaining an independent sense of quality "even if it means ignoring 90% of the model's very smart-sounding advice."

## Context & related positions

- Direct continuation of Goedecke's own line: [[entities/seangoedecke-com]] ("You can just ask AI to do things" — agency; "Advanced AI sycophancy"; "Human-AI partnerships are for alignment, not capability" — models have technical values of their own you won't share; of 20 suggested tasks "I'll often pick zero or one").
- The palantir frame echoes his earlier "don't be a meat proxy"–adjacent discourse and Simon Willison's "don't defang your agents on purpose" from the *user*-side rather than the agent-side.
- Connects to the expertise literature: if LLMs reward expertise ([[entities/seangoedecke-com]] § "LLMs reward expertise"), disagreeability is the temperamental complement — expertise tells you *when* the model is wrong; ego lets you *act* on it against an authoritative delivery.

## Open questions

- Is the "never accept more than half" rule empirically grounded or purely rhetorical? No measurement offered.
- Selection effect: if effective AI use requires disagreeableness, does adoption skew toward personalities already prone to overruling authorities — with unknown error profiles when the model *is* right?

## Related Pages

- [[concepts/ai-sycophancy]] — the model-side failure the tax protects against
- [[entities/seangoedecke-com]] — author
- [[entities/simon-willison]] — "More than just code review" verification ethic

## Reception & adjacent work

- **Dec 17, 2026 — Meincke et al., "Great Minds Shouldn't Think Alike: Why AI Needs Many Ways of Learning" (SSRN 7829959).** Amplified by Ethan Mollick ([tweet](https://x.com/emollick/status/2133641926641668201)), whose own lab (Wharton Generative AI Labs) hosts the paper's PI. Empirical companion to this page's qualitative claim: *the kinds of ideas AIs generate cluster, GPT-family and Gemini-family occupy distinct regions, open-weight models cluster near Claude — combining models of different clusters helps.* Where Goedecke prescribes disagreeable *users*, Meincke et al. prescribe model-family *diversity* as the structural fix — same diagnosis (homogeneity suppresses exceptional ideas), different lever. Raw: `raw/articles/ssrn.com--7829959-great-minds-shouldnt-think-alike--2026-12-17.md`. See [[entities/ethan-mollick]].
