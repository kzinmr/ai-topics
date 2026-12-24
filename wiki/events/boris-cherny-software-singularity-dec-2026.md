---
title: "Boris Cherny, 'We are entering the software singularity' (Dec 21, 2026)"
type: event
created: 2026-12-24
updated: 2026-12-24
tags: [event, ai-generated-code, coding-agents, software-quality, boris-cherny, anthropic, controversy, software-singularity, verification]
confidence: medium
related:
  - "[[entities/boris-cherny]]"
  - "[[concepts/technological-singularity]]"
  - "[[concepts/agent-model-drift]]"
  - "[[concepts/verifiability-asymmetry-coding-vs-taste]]"
sources:
  - raw/articles/2026-12-24_boris-cherny_software-singularity-hn.md
  - https://news.ycombinator.com/item?id=50999769
  - https://borischerny.com/ai/2026-12-21/software-singularity.html
---

# Boris Cherny, "We are entering the software singularity" (Dec 21, 2026)

Boris Cherny — Anthropic engineer, creator of Claude Code, author of O'Reilly's *Programming TypeScript* — published **"We are entering the software singularity"** on December 21, 2026. It reached the HN front page at **754 points / 1082 comments** (item 50999769) and stayed there into December 24, making it the highest-traction first-party statement of the December AI-skepticism cycle and the most direct provocation to the same week's defection wave ([[concepts/anthropic-consumer-defection-wave-dec-2026]]).

**Source availability caveat**: the article URL returns HTTP 404 as of December 24, 2026 12:05 UTC (the site index at `borischerny.com` still links the path). The record here is the HN discussion tree, which quotes and paraphrases the thesis; treat the article's exact wording as unverified.

## The thesis, as reconstructed from the thread

Software is being generated into "every possible crevice of modern existence" faster than humans can review, inspect, or maintain it — with the Claude Code cohort as the proof case. Cherny cites Claude Code at an estimated **16M+ monthly active users** in thread replies, and the piece is written as an acceptance rather than a proposal.

## The four objection classes

**1. Software-in-every-crevice as a harm, not a win.** `forgetfreeman` (top comment): in "exactly zero (0%) of cases" does this produce a solution; instead a mundane task is made more complex by "bad UI, product/problem mismatch, and the avalanche of dumb software shit around security and upgrades" — before any enshittification is considered. `taylodl` extends it: industrial-design skill has atrophied "due to everyone thinking all we have to do is slap a GUI on it". `lubujackson` supplies the structural version: "Software is created to solve a problem, then it is used… If it can't be reliable, it isn't valuable. This is exactly where Opus 5.6 lives today. There has been no effort by any AI company to capture how software works. Coding? Sure. Feature development? Looks great. Self-contained CRUD apps or 3D demos? Amazing. **This is where software begins, not where it lives.**"

**2. The Claude Code quality gap.** `glimshe` (heavy AI user, ex-Claude-Code): "a buggy mess. A terrible example for showing the greatness of 100% AI development. Some bugs would have been caught by very basic human QA." `slopinthebag` blames the harness, not the model ("I vibed my own harness and it's much better… according to X I'm going to be left behind"). Rebuttals: `mavelikara` cites the 16M+ MAU figure; `80fj0348i` notes weekly releases; `justinram11` locates the buggy period around 4.6/4.8 and reports it "rock solid" at 8 hours/day; `jhallenworld` lists an unusually complete CRUD-with-OAuth-and-mobile-emulator run.

**3. The verification relocation.** `ttul` states the professional rebuttal most carefully: "If your agent is writing bug-riddled software, you aren't guiding it correctly. **Your new job as the engineer is to design a process that ensures the output will be correct.** … Verification never ends. Until models are so intelligent that they can guess what we want more accurately than we can express it, we will have a role to play in guiding things." This is the same verifiability asymmetry the December reviews reached from the other direction ([[concepts/verifiability-asymmetry-coding-vs-taste]]).

**4. Broken-windows aesthetic and the QA question.** `matt3210`: "I see broken windows everywhere now especially internal tools. It's obvious when no human is looking at the result. For things where humans are the audience, a human should QA like GUI/UI/UX." `aphroz`/`emrekayalar` provide the techno-optimist deflection — "so far I only see the same stuff we used to do but faster" / "most waves look like 'the same stuff, faster' at first — the genuinely new patterns usually only become visible a few years down the line" — which is precisely the claim the skeptics reject.

## Why this is an event rather than a blog post

- **Authorship is the argument.** The thread repeatedly reads the piece as a position statement from inside the tool's own vendor ("Anthropic's creator of Claude Code"), which is what gives the 1082-comment volume its adversarial charge and what makes the "Anthropic doesn't understand the software development process" claim (`CoolestBeans`, `lubujackson`) land harder than it would from an outsider.
- **It landed in the worst possible week.** Published Dec 21 alongside the Opus/Sonnet 5.6 release and the same-day 30-day-retention changelog, then argued for a software singularity, while five 300+ point threads documented practitioners leaving the vendor's flagship agent.
- **The article is now 404.** A thesis about software being generated faster than humans can maintain it, whose own source URL went dead within three days, became an unsought rhetorical gift to the skeptics in the thread and is the reason this page records the discussion tree as the primary artifact.
- **Author's other December output.** Simon Willison quoted Cherny separately on Dec 23 (`simonwillison.net/2026/Dec/23/boris-cherny/`), so the singularity piece is one of two Cherny statements circulating in the same window.

## Assessment

- **Existence, authorship, date, HN reception**: high confidence (front-page listing, Algolia item record, author bio from the site index).
- **Article's exact claims**: medium — reconstructed from comments; the primary text is unreachable. Do not quote exact sentences.
- **The 16M MAU figure**: `mavelikara`'s thread claim, not a vendor-published statistic. Attribute accordingly.

## Related Pages

- [[entities/boris-cherny]] — author
- [[concepts/technological-singularity]] — the concept being appropriated
- [[concepts/anthropic-consumer-defection-wave-dec-2026]] — the reaction it met
- [[concepts/verifiability-asymmetry-coding-vs-taste]] — the verification argument, practitioner version
- [[concepts/agent-model-drift]] — harness churn as the reliability variable
