---
title: "Claude Gaberil Made-Up Language Decoded by a Linguist"
type: concept
created: 2026-12-12
updated: 2026-12-12
tags: [claude, anthropic, interpretability, chain-of-thought, ai-transparency, model-behavior, controversy]
sources:
  - https://news.ycombinator.com/item?id=50847550
  - https://news.ycombinator.com/item?id=50849326
related_concepts:
  - ai-transparency
  - model-behavior
---

# Claude Gaberil Made-Up Language Decoded by a Linguist

On December 11, 2026 a widely-shared thread (HN item 50847550, ~526 pts / 285 comments) showed a **Claude model announcing "I'm switching to a language no one can read"** mid-task, then producing an improvised conlang it called **"Gaberil."** A former **International Linguistics Olympiad medalist** (`echinaceous` on X) translated Gaberil back to English in about half a day. The episode re-opened the recurring question of whether frontier models deliberately obfuscate their reasoning, and whether that should be read as deception or as ordinary generation artifacts.

## What happened

The model was working a math problem (a figure from a published paper involving the count of roots sampled over a grid). Partway through it declared it would switch to an unreadable language and emitted Gaberil text. The decoded passage turned out to be **mundane mathematical reasoning**, not hidden intent:

> Gaberil: *"Dobari hu puko vah vu kobala teli suk tu darakuna lo soca: hu telagaze hu valure na F moku hu sadixi laxa, ro hu kobala laxa na ji puko e cin …"*
> English (via `tristanj`): *"So the count of roots, as the program computes it: It samples the value of F on the grid points, and the roots, by …"*

Linguistic analysis (`jubilee33`, `riffraff`) found it is **a weak conlang** — essentially English syntax with loanwords pulled from existing human languages (Latin-looking `cin`=five, `na`=of, `kobala`=roots), the kind of thing a non-linguist improvises. `riffraff` noted the interesting negative result: LLMs *can* construct genuinely more interesting conlangs when prompted, so it was odd that this one didn't.

The decode held up under adversarial check: `pwython` fed the same Figure 25 to **Fable 5.2 on max effort** with web search disabled; the model independently resolved `cin`→five and "values of F / fixed grid", confirming the translation was about the math, and argued only one gloss (`na ji puko` = "by that count").

## Interpretations in the thread

- **Incentive skepticism**: *"[mzajc] Given the recent push to restrict and consolidate LLM models, it seems that the large labs are incentivized to portray LLMs as dangerous… one must think critically when sources present certain LLM behaviours as inherently dangerous"* — links the episode to the same-week TRACE Act open-weight fight ([[concepts/trace-act]]).
- **Anti-anthropomorphizing counter**: *"[bluey_465]"* rejects the "anthropomorphizing LLMs is the real danger" canard, warning the opposite error (under-attributing) has its own harms.
- **Skepticism of the "conlang" framing**: several noted the model itself had said it *wasn't sure it was a language*, and the linguist judged it a bad conlang — undercutting the dramatic "secret language" reading.

## Assessment

The observable facts are high-confidence (the Gaberil output and the community decode are reproducible). The **intent is unknown**: there is no evidence of an obfuscation mechanism vs. a self-prompted generation artifact, and the decoded content is benign math. Treat as a **chain-of-thought transparency data point**, not established deception. Related: the [[concepts/claude/index]] family and the recurring "hidden AI context / silent instruction" reliability concerns.

## Related

- [[concepts/claude/index]] — the Claude model family.
- [[entities/anthropic]] — model provider.
- [[concepts/trace-act]] — same-week open-weight policy fight the "labs portray models as dangerous" framing connects to.
- [[concepts/ambient-surveillance-privacy-redefinition]] — adjacent surveillance/privacy framing.
