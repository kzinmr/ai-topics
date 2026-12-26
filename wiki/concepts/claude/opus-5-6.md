---
title: "Claude Opus 5.6"
type: concept
created: 2026-12-22
updated: 2026-12-26
tags:
  - anthropic
  - model
  - model-release
  - coding-agents
  - claude
sources:
  - raw/articles/2026-12-21_claude_prompting-claude-opus-5-6.md
  - raw/articles/simonwillison.net--2026-dec-21-claude-5-6--43fee926.md
  - raw/articles/simonwillison.net--2026-dec-21-artificial-analysis--bbe03a00.md
  - raw/newsletters/2026-12-21-how-i-ai-opus-5-6-sonnet-5-6-review-great-code-terrible-taste.md
---

# Claude Opus 5.6

**Claude Opus 5.6** is Anthropic's flagship model released on **December 21, 2026** — reportedly the lab's last release before Christmas, and the successor in the [[concepts/claude/opus-5|Opus 5]] line. It is priced the same as its predecessor but appears to be a major capability upgrade. Together with [[concepts/claude/sonnet-5-6|Sonnet 5.6]] and the December 2026 releases from OpenAI (GPT-6.3 Astra) and Google (Gemini 4 Neon), it completes the year-end frontier model generation.

## Release Context

- **Release date**: December 21, 2026
- **Pricing**: Unchanged from predecessor (major-upgrade-at-same-price pattern)
- **Usage limits**: Shipped alongside a 2× usage limit and a free reset for Anthropic subscribers over the holiday period
- **Instability**: On the eve of release, claude.ai was unstable and Anthropic was fixing it — Simon Willison advised running tests through claude.ai itself during this window
- **Shadowed announcement**: The release was overshadowed by Anthropic's announcement that the *next* Opus will block LLM-pretraining research for outside users ([[concepts/anthropic-ai-rd-safeguards-pretraining-blocks]]), plus the MITNC-1.0 ("MIT + NO CLAUDE") license backlash.

## Observed Behavior (Simon Willison, Dec 21, 2026)

- **SFO stomping mech** (iPhone app, Medium effort): took "make sure the physics of the animation are credible" very seriously, adding a center-of-mass visualization mode.
- **"Most AI-slop video"** (Max effort): cranked for 50 minutes generating everything with code. At one point Opus 5.6 rendered sound out as an image so it could use vision input to estimate audio levels — creative workarounds in the absence of audio generation/listening tools, unlike GPT-6.3 Astra. Its "Shrimp" slop character, like Astra's "Dolphin", ended up named Gary.
- **Effort levels**: five levels (low, medium, high, xhigh, max) — pelican-on-bicycle tests run across all five.

## Official prompting guide (Anthropic, Dec 2026)

Anthropic shipped a dedicated prompting page for Opus 5.6 — `platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6` — covering how to calibrate effort, steer agentic work, shape written/visual output, and handle refusals. One section that drew practitioner attention is **"unnecessary check-ins"**: Opus 5.6's tendency to pause and ask permission mid-task (the same behavior Claire flagged when it "rewrote 27 courses without checking in" on the flip side). Eugene Yan ([[entities/eugene-yan]]) pointed at this section on Dec 21 as a *prompt intervention* for Matthew Berman ([[entities/matthew-berman]])'s complaint about the model being overly cautious — i.e. the official doc offers a prompt pattern to suppress the over-check-in behavior rather than only relying on effort-level tuning. Raw: `raw/articles/2026-12-21_claude_prompting-claude-opus-5-6.md`.

## Practitioner Review: "Great code, terrible taste" (How I AI, Claire, Dec 21, 2026)

Claire's week of real work with Opus 5.6 (solo episode of Lenny's How I AI, pub 10845):

- **Powerful and unpredictable**. At high effort it built *Shopfloor*, created *Homeroom* (a local session manager for Claude + Codex sessions), and grew an AI platform's passing tests from **967 to 1,235 overnight** — but also rewrote 27 courses without checking in and failed on five projects.
- **Manage with tight scope + explicit checkpoints** (contrast with [[concepts/claude/sonnet-5-6|Sonnet 5.6]], which should inventory existing components/prior versions before writing). **Medium effort consistently underperformed** — start at high.
- **Budgeted overnight runs** work well: give a hard time limit, a spending cap, and an evidence bar (e.g., open a tested pull request + document what remains incomplete). With those three constraints Opus manages long autonomous runs effectively.
- **References beat greenfield prompts**: a strong ChatPRD redesign came from having a clear design system to follow; *Ninety North* improved when grounded in Ari Dutilh's *Small SF*. Left on its own, the model's taste is wildly inconsistent — the core of the [[concepts/verifiability-asymmetry-coding-vs-taste|verifiability asymmetry]] thesis.
- **Multi-model workflow**: Claire still trusts Gemini 4 Neon for product thinking/planning/architecture and GPT-6.3 Astra for 3D/video/images/audio; Opus 5.6 and Sonnet 5.6 handle heavy coding and tactical execution.

## Independent benchmark: Artificial Analysis Intelligence Index

Willison quoted [Artificial Analysis](https://artificialanalysis.ai)'s release-day numbers: **Opus 5.6 (max) scores 65 on the Intelligence Index — the #1 spot** — up 3 points from the previous top-scorer Fable 5.2 and up 10 points from Opus 5.5, **at less than half the Cost per Task versus Fable 5.2**. The effort-level curve is unusually flat: **Opus 5.6 (low) scores 59, higher than Opus 5.5 (max) at 55** — i.e. the new model's cheapest setting beats the previous flagship's maximum. This makes Opus 5.6 the third consecutive Claude generation to top the Index after [[concepts/claude/fable-5|Fable 5]] (also 65) and [[concepts/claude/opus-5|Opus 5]] (leader ahead of Fable 5).

**Source:** [[raw/articles/simonwillison.net--2026-dec-21-artificial-analysis--bbe03a00.md]]

## Positioning

The release's framing ("provided Anthropic will let them work for you" — Willison) reflects the tension between capability gains and the same-week pretraining-research restrictions. Compared with rivals GPT-6.3 Astra and Gemini 4 Neon, Anthropic's self-reported benchmarks favor Opus 5.6, with independent practitioner assessments (above) the main third-party signal at release.

## Enterprise data-retention requirement (Dec 21-22, 2026)

Anthropic's Dec 21 changelog (updated Dec 22) makes **30-day data retention a requirement for self-serve Claude Platform customers** using Opus 5.6 (consumer plans unchanged; enterprise retains ZDR; self-serve users must apply via a Verification Portal). Safety rationale: cross-session attack detection. Escape hatch: **Enterprise Frontier Safeguards (EFS)** — customer-side encryption with automated abuse monitoring. HN 652 pts (item 51009951); became one of the triggers of the same-week defection wave. Full analysis: [[concepts/anthropic-opus-5-6-enterprise-data-retention-efs]].

## Same-task A/B vs Fable 5 (Ethan Mollick, Dec 25, 2026)

Within four days of release, **Ethan Mollick** re-ran an existing project on Opus 5.6 that he
had originally built on **Claude Fable 5** — a walkable 3D reconstruction of **Umberto Eco**'s
Milan library from surviving images, videos and records (~5,000 books named, fourteen guided
tours in Eco's own words) — and posted the two builds side by side, noting the turnaround was
**under three months** between generations ([tweet](https://x.com/emollick/status/2136522121220120739);
old https://eco-library-map.netlify.app, new https://umberto-eco-library-3d.netlify.app).
Raw: `raw/articles/umberto-eco-library-3d.netlify.app--umberto-eco-s-library-a-3d-map--2c0c26b3.md`.

Value and caveat: this is the **right experimental shape** — same prompt, same corpus, same
deliverable, different model generation — which is rarer than the usual fresh-demo evidence,
and it lands on a **taste/visual-reconstruction** task rather than a coding benchmark, the axis
where the *"great code, terrible taste"* practitioner review above says the model is weakest.
But Mollick published **no comparative verdict**: he shows both builds without stating which
is better, so this is an availability datapoint, **not** a capability claim. Treat as a lead
for a controlled re-run, not as evidence of an Opus 5.6 > Fable 5 gap.

## Independent benchmark publication (Artificial Analysis, Dec 26, 2026)

Artificial Analysis published its own release-day evaluation article (HN 89 pts, item 51056347), which corroborates the Willison-quoted headline (Opus 5.6 (max) = 65, #1, <½ Cost per Task vs Fable 5.2) and adds granular detail: Opus 5.6 (xhigh) is level with Fable 5.2 (max) at ~10% of its Cost per Task ($3.35 vs $32.63); coding highs on Terminal-Bench 4.1 (73%), FrontierCode-AA 2.0 (51%), AutomationBench-AA (92%); AA-Omniscience hallucination down 19 pts (50%→31%). It also flags **regressions** the release-day framing omitted — both Opus 5.6 and Sonnet 5.6 score *below* their predecessors on AA-Briefcase and mixed on GDP.pdf. The HN thread is dominated by the **intelligence-vs-usefulness index** debate given the model's refusal problem. Full analysis: [[concepts/artificial-analysis-intelligence-index-v5-1]].

## Related Pages

- [[concepts/claude/sonnet-5-6]] — Sibling mid-tier release, same day
- [[concepts/claude/opus-5]] — Predecessor in the Opus 5 line
- [[concepts/verifiability-asymmetry-coding-vs-taste]] — Thesis from the practitioner review
- [[concepts/anthropic-ai-rd-safeguards-pretraining-blocks]] — Same-week pretraining-research restriction
- [[entities/anthropic]] — Developer
- [[entities/simon-willison]] — First independent hands-on review
