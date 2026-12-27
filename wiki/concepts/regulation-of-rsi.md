---
title: "Regulation of Recursive Self-Improvement"
type: concept
created: 2026-12-27
updated: 2026-12-27
tags:
  - regulation
  - policy
  - recursive-self-improvement
  - agi
  - superintelligence
  - ai-governance
  - openai
  - anthropic
confidence: medium
sources:
  - raw/newsletters/2026-12-26-openai-says-it-isn-t-pursuing-full-rsi-ai-that-builds-its-successors-on-its-own-.md
---
# Regulation of Recursive Self-Improvement

How US federal and state law is beginning to draw binding lines around **recursive self-improvement (RSI)** — and why the *legal* definitions increasingly matter more than the lab-marketing ones. This page collects the statutory and regulatory instruments that mention superintelligence or condition RSI-class research on human supervision; the technical/definitional debate lives in [[concepts/recursive-self-improvement]] and [[concepts/superintelligence]].

## US Federal: S.5493 and the White House order

- **S.5493** is the US statute that supplies the current legal definition of AI as used by the executive branch. The **White House presidential order on superintelligence** (2026) defines "superintelligence" by borrowing the AI definition from US law — i.e. it *covers all AI as defined by S.5493 (pg 5)* rather than coining a capability threshold of its own. Consequence: the legal perimeter of "superintelligence" regulation is set by statutory drafting, not by any lab's internal benchmark.
- Because the order's coverage is definitional rather than capability-based, a lab's public posture on what it is *not* pursuing (e.g. OpenAI's "full RSI" denial, below) interacts directly with whether its research falls inside regulated categories.

## California: draft AB 1 and the human-supervision trigger

- **California draft AB 1** makes the RSI classification itself supervision-dependent: whether a given experiment counts as RSI turns on **whether a person actively supervises the experiment throughout**. The same technical process can therefore be RSI-regulated or not depending on the oversight regime wrapped around it.
- This inverts the usual safety framing: human oversight is not just a mitigation, it is the **legal trigger** that determines the regulatory category of the research. See [[concepts/human-oversight-of-agent-mediated-ai-research]] for the empirical oversight-ladder side of the same question.

## Marketing and disclosure: "superintelligence" in stock prospectuses

- The term *superintelligence* has migrated into **stock prospectus / investor-marketing language**, which converts a contested scientific category into a commercial claim. When a capability label appears in securities disclosures, definitional ambiguity stops being merely academic: investors and regulators anchor on different definitions of the same word.
- Related posture critique: Heidy Khlaaf (AI Now Institute) argues RSI promoters **keep the term vague on purpose** — see [[entities/jack-clark]] §RSI terminology critique. Strategic vagueness is a liability when the term carries legal or disclosure weight.

## Lab definitions vs legal definitions (the gap that matters)

| Instrument | What it keys on | Implication |
|---|---|---|
| S.5493 / White House order | US-law statutory definition of AI (all AI) | Coverage by drafting, not capability |
| CA draft AB 1 | Presence/absence of continuous human supervision | Same process, different legal category |
| DeepMind ASI bar | Beating tens of thousands of specialists on virtually all tasks | Highest scientific bar — far above legal trigger |
| OpenAI 2018 Charter | Outperforming humans at most economically valuable work | Middle bar; the one most used commercially |

The three scientific bars (see [[concepts/superintelligence]] §Definitional landscape) sit at different levels on the DeepMind ladder; none of them is what the law keys on. The operative regulatory question in 2026 is therefore not "is this superintelligence?" but "does a person supervise the loop end-to-end, and does the activity fall under the S.5493 definition?"

## Open questions

- Will S.5493-based coverage force labs to *define* RSI precisely (to know when the law bites), ending the strategic-vagueness equilibrium Khlaaf describes?
- If CA AB 1's supervision test survives committee, does "supervised RSI" become a compliance product category (oversight tooling as legal shield)?
- Do securities regulators treat "superintelligence" claims in prospectuses as material misstatements when the lab's own researchers dispute the definition?

A US bill (reported Dec 26, 2026 by Biometric Update; HN 51068225, 128 pts) would **require identity verification to download AI models above parameter-size thresholds** set by the Commerce Department (initial thresholds within one year of enactment, updated at least annually). Sponsors named in the HN thread: Rep. Josh Gottheimer (D) and Rep. John Moolenaar (R). Open-weights community reaction was near-uniformly hostile and predicted circumvention: "if this becomes law, HF will melt the week before it goes live" and distribution moves to torrents (blinded); prohibition-era analogy (Unproven4275); large-model torrents are already impractical (k0morebi: the latest Kimi pro model had ~2 seeds); attribution value questioned — hackers will not self-report which model they used (3eb7988a1663). The thread also noted the open-weights regulatory-push pattern this page tracks (corporate-interest alignment per cogman10) and the nuke-proliferation steelman (ajross).

## Related

- [[concepts/recursive-self-improvement]] — technical RSI debate, full-RSI definition, pace claims
- [[concepts/superintelligence]] — definitional landscape (S.5493 vs DeepMind vs OpenAI charter)
- [[concepts/agi-declaration-controversy-2026]] — who gets to declare the milestone
- [[concepts/human-oversight-of-agent-mediated-ai-research]] — oversight ladders (empirical side)
- [[concepts/ai-regulation-2026]] — broader 2026 regulatory landscape
- [[entities/jack-clark]] — 2027 full-RSI timeline claim; [[entities/anthropic]]

## Sources

- Isenberg, Kim. ["OpenAI says it isn't pursuing 'full RSI', AI that builds its successors on its own. How close are we?"](https://read.getsuperintel.com/p/openai-says-it-isnt-pursuing-full-rsi) Superintel, 26 Dec 2026 (Saturday DeepDive, 40 cited sources; S.5493 pg 5, CA AB 1, presidential order, prospectus usage). Raw: `raw/newsletters/2026-12-26-openai-says-it-isn-t-pursuing-full-rsi-ai-that-builds-its-successors-on-its-own-.md` (opaque beehiiv trackers; claims captured via IMAP-fetched body).
