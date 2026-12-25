---
title: "Enveda PRISM ENV-096: AI-discovered liver drug enters trials"
type: concept
created: 2026-12-25
updated: 2026-12-25
confidence: medium-high
tags:
  - ai-in-science
  - drug-discovery
  - biotech
  - healthcare
  - ai-agents
  - anthropic
sources:
  - raw/articles/2026-12-24_getsuperintel_com_openai-beyond-gpt-6-3-3d-game-worlds.md
  - raw/articles/2026-10-27_anthropic-drug-development.md
related:
  - "[[concepts/anthropic-drug-development-program]]"
  - "[[entities/anthropic]]"
---

# Enveda PRISM ENV-096: AI-discovered liver drug enters trials

**Since December 1, 2026, healthy volunteers have been taking a drug that an AI discovered.** ENV-096, from **Enveda** (Boulder, Colorado), targets alcohol-related liver damage — a condition for which the US has **no approved drug**. Enveda's discovery model **PRISM** found the molecule; **Claude drafted the key FDA document** (first draft from Enveda's study reports), and the FDA cleared the trial without holding it up. Reported December 24, 2026 by Kim Isenberg in *Superintel+*.

## PRISM — the discovery model

- Trained on **more than a billion measurements** of small molecules.
- Objective: **fill in hidden parts of the data** — structurally analogous to how an LM fills in masked words.
- Enveda's framing: science has studied only a small fraction of nature's chemistry; Enveda mines plant-derived chemistry (the aspirin precedent: a drug that traces back to a plant).

## The clinical milestone

- **Dec 1, 2026:** first dosing of healthy volunteers (Phase 1 safety trial).
- Indication: alcohol-damaged liver.
- If safety tests go well, patients are next.
- Therapeutic rationale context: Enveda's materials reference **NLRP3** inflammation biology — BioAge (separate company) found people with less-active NLRP3 tend to live longer and on Tuesday [Dec 22] started a Phase 2 for its own NLRP3 pill; in 156 adults with obesity its inflammation marker fell meaningfully vs 10% on placebo in twelve weeks. ENV-096 is not that far along yet.

## Claude and the regulatory paperwork

- Enveda is one of the six partners in [[concepts/anthropic-drug-development-program]] (announced Oct 27, 2026); this is its first trial-starting result.
- **FDA summary document:** Claude wrote the first draft from study reports; experts reviewed and caught **one error (a unit conversion)**; the FDA gave the go-ahead without delaying the trial.
- **Production-record checking:** with AI + human review it took **166 minutes**; Enveda's own reviewers needed **1,553 minutes** without AI (~9.3× faster). Chart attributed to Enveda.
- Consistent with the Oct 2026 program post's Enveda numbers (11/11 issues caught + 7 missed, 89% review-time cut, regulatory first draft in 4 hours vs ~3 months) — the Dec reporting extends it from *paperwork acceleration* to *an AI-discovered molecule in human dosing with an AI-drafted filing*.

## Why it matters

End-to-end AI participation "from the first molecule to the application" now has a dated clinical artifact: discovery (PRISM) → regulatory drafting (Claude) → FDA clearance → first-in-human dosing, with expert review still in the loop (and still catching errors). This is the strongest AI-for-drug-discovery milestone in the wiki's coverage to date.

## Related

- [[concepts/anthropic-drug-development-program]] — the October program this outcome validates
- [[entities/anthropic]] — Claude's regulatory-drafting role

## Sources

- raw/articles/2026-12-24_getsuperintel_com_openai-beyond-gpt-6-3-3d-game-worlds.md (Superintel+ free preview, Dec 24 2026, section "One AI found the drug, another helped write the paperwork")
- raw/articles/2026-10-27_anthropic-drug-development.md (Anthropic life sciences program post)
