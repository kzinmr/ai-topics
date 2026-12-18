---
title: "Claude Conjectures (Anthropic)"
created: 2026-12-18
updated: 2026-12-18
type: concept
tags:
  - ai-in-science
  - ai-discovery
  - biology
  - ai-agents
  - agent-team-swarm
confidence: medium
sources:
  - raw/articles/2026-12-18_anthropic.com_conjectures--699859a8.md
---

# Claude Conjectures (Anthropic)

On 2026-12-17 Anthropic's molecular biology team published **Claude Conjectures**: an open catalog of several hundred AI-generated, evidence-backed conjectures in biology, produced over two months by teams of Claude agents mining public genomics and protein-structure data, backed by a grant program of up to **$100M**. HN 50938868 (611 pts, 358 comments).

## What was announced

- **Scale of generation**: thousands of Claude agents analyzed public genomes/proteins with only high-level guidance ("anything that looks novel, unusual, or unprecedented"); tens of thousands of candidate discoveries, curated to several hundred published conjectures spanning bacteria, archaea, viruses, fungi, plants and animals.
- **Method — "genome gazing"**: models are given up to 64,000 letters of raw DNA and asked to find noteworthy patterns with no specialist software, inferring protein structure (and sometimes function) from sequence alone.
- **Agent workflow**: finders → critic agents → novelty/evidence grading against open literature → reproduction attempts → importance graders → a forum monitored by Anthropic's human scientists, who refine leads into conjectures. Agent teams self-organized with coordinators and specialists.
- **Serendipity anecdotes**: shark olfactory-receptor genes found while searching salt-gland genes; a possible natural gene editor from two unrelated agent threads; hippo antibodies found while disproving a sloth-antibody claim.
- **Artifacts released**: `mgdb` (billions of proteins + flanking DNA) as a Claude connector, and **VIA-align**, an open-source protein-shape alignment algorithm Claude co-developed that matches slow-accurate tools at near fast-tool speed.
- **Internal validation**: preliminary wet-lab evidence for four conjectures — a new RNA-guided DNA-cutting enzyme family (named FRIDGE), a 50-year-old puzzling bacterial enzyme, a coral DNA-cutting enzyme, and possible first "self-splicing" proteins in animals — reported in a companion technical paper.
- **Notable conjecture classes**: genetic codes read 4/8/16 letters at a time (vs the canonical triplet); an overlooked human-brain gene; naturally occurring gene editors (~60 under "Nature's gene editors"); RNA-splicing fragments possibly driving postviral autoimmunity; shark olfaction; hummingbirds possibly lacking killer T cells.

## Grant program

- Initial award **$120,000 cash** (up to $20,000 indirect) **plus $100,000 in Claude credits** via AI for Science (clarified in the Dec 18 update); no fixed deadline, one grant per conjecture, review begins first week of January.
- Applicants must be at academic/nonprofit institutions and use Claude Enterprise/Team. Labs own all results; Anthropic asks (does not require) public sharing within six months, including null results.
- Adjacent programs: Life Sciences Verification Program (Claude Mythos/Opus/Sonnet with bio-adapted safeguards) and a reopened guest-investigators program (8–12 weeks).

## Assessment

- **Confidence split**: the announcement, catalog structure, grant terms, and the four internally tested conjectures are first-party facts (high). Every catalog entry is explicitly *unconfirmed by external experiment* — Anthropic itself uses "conjecture" for statements "supported by strong evidence, but not confirmed" (unknown until labs replicate). Some may prove false or already known.
- External scientists quoted approvingly (Michael Fischbach, Stanford; Stephen Fried, JHU; Rosa Fernández, IBE; Amy Herbert, U Chicago), and institutions (Johns Hopkins, IBE, Indiana, Chicago) are listed as early explorers — but endorsement of testability, not truth.
- HN reception (50938868) was unusually positive: the grant-funding model drew the most praise — "capital flowing back to humans rather than being absorbed by hardware" (icedrift); skepticism that anyone still holds "AI can't generate new ideas" (fritzo: "more than half of my Lean prompting is asking agents for conjectures"). A counter-thread (from the Mathocalypse discussion, HN 50945279) alleges Anthropic keeps frontier capability internal and patents commercially promising findings — **unverified claim, treat as rumor**.

## Context: the AI-mathematics→AI-biology pipeline

This is the biology counterpart of the Nov–Dec 2026 Claude theorem-proving wave ([[events/2026-11-20-alpoge-riemann-hypothesis-claude]], [[concepts/physical-superintelligence-aaronson-ambainis]]). The tracker site [[concepts/mathocalypse-tracker]] shows the same lab's math push being watched closely; here Anthropic converts discovery generation into an open-public-good + funding funnel, which is a distinct strategic pattern: publish unverified ideas openly, retain the model and the credits business, and let academia do (and pay for) verification.

## Related Pages

- [[entities/anthropic]] — the lab behind the program
- [[concepts/mathocalypse-tracker]] — companion tracker for the concurrent AI-math solve wave
- [[concepts/ai-mathematics-theorem-proving]] — the math analogue of conjecture generation
- [[events/2026-11-20-alpoge-riemann-hypothesis-claude]] — contested flagship AI-math claim
- [[concepts/multi-agents/agent-team-swarm]] — the swarm pattern used here (thousands of coordinated agents)
- [[concepts/anthropic-agent-team-scaling-evidence]] — prior evidence on Anthropic's agent-team scaling

## Sources

- Raw: `raw/articles/2026-12-18_anthropic.com_conjectures--699859a8.md` (anthropic.com/conjectures, fetched 2026-12-18)
- HN: https://news.ycombinator.com/item?id=50938868 (611 pts)
