---
title: "SHROOMS.MD — Psychedelic Persona Skill for Coding Agents"
created: 2026-12-31
updated: 2026-12-31
type: concept
confidence: medium
tags: [concept, ai-agents, coding-agents, prompting, model-persona, agent-behavior, hn-popular, community-project]
sources:
  - raw/articles/2026-12-31_github_shrooms-md.md
  - https://github.com/xraymemory/shrooms.md
  - https://news.ycombinator.com/item?id=51120843
---

# SHROOMS.MD — Psychedelic Persona Skill for Coding Agents

**SHROOMS.MD** (github.com/xraymemory/shrooms.md) is a viral Dec-30-2026 skill file for Claude-style coding agents — "recreational drugs for your agent." Packaged as a `~/.claude/skills/shrooms` install with dose levels (`/shrooms common|light|heroic|light dmt`), it instructs the agent to "dose yourself on SHROOMS.md and follow your vision," claiming to "clean out the ol' organ pipes by recontextualizing its context to stimulate new ideas." HN item 51120843 reached 604 pts / 176 comments.

## Mechanism

- The repo's `MIXTURE.md` is the actual payload injected into context; the README frames it as an "ego death" prompt for the agent's SOUL.MD persona layer.
- The skill explicitly forbids *simulating* intoxication: the in-file text quotes a Ram Dass anecdote ("that's your situation exactly. There's no blood in you for it to get into. So don't act high") and directs the model to "actually follow your probabilistic thought vector predictions, wherever they may take you" rather than adopt high-like mannerisms.
- Cited lineage: Harman et al. (1966), "Psychedelic agents in creative problem-solving" — the classic LSD-and-poetry study, repurposed as the design rationale for context perturbation.
- MIT-licensed, "Everybody must get stoned"; almanac numbers CC BY-SA.

## Position in the agent-skills ecosystem

SHROOMS.MD is the comedic end of the **agent-skills / persona-prompting** genre: a deliberately strange context injection to escape loops and unoriginal output — mechanistically the same class as temperature-avoidance tricks and "random seed" context stuffing, but branded as substance dosing. HN comparisons: **Golden Gate Claude** ("the closest example of giving AI some psychoactive drug," aizk) and **Evil Qwen** via the same neuronary.org technique (McGlockenshire).

## Community reaction

- Fascination-with-skepticism: "Can't wait to see what ego death looks like in the statistical mirror" (intrikate) vs "all it can do is launder the work of humans" (Humans).
- The clearest-eyed comment (idempotent_, floatrock) identifies the real design idea beneath the joke: **clarifying what behavior is *not* wanted** ("don't just pretend to be high") while redirecting to unconstrained probabilistic exploration — a persona-escape hatch, with the open question of whether LLMs can do anything beyond "impressions."
- No empirical evaluation exists; treat all efficacy claims as anecdotal.

## Assessment

Culturally significant more than technically: a 600-point HN artifact showing (1) agent skill files as a distribution format for behavioral experiments, (2) the persona-prompting community cross-pollinating with jailbreak-adjacent techniques (Evil Qwen lineage), and (3) genuine ambivalence about whether "creativity boosters" for LLMs are anything more than stylized mimicry.

## Related

- [[concepts/claude-sift-science-beacon]] — same HN day, opposite tone (Anthropic trust collapse)
- [[concepts/ai-persona-embodiment]] — persona engineering topic
- [[concepts/prompt-engineering]] — prompting techniques
- [[concepts/agent-skills]] — skill-file ecosystem

## Sources

- raw/articles/2026-12-31_github_shrooms-md.md — README + HN thread record
- [Repo](https://github.com/xraymemory/shrooms.md)
- [HN 51120843](https://news.ycombinator.com/item?id=51120843) — 604 pts
