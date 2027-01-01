---
title: "OpenAI Astra"
type: entity
created: 2026-08-03
updated: 2027-01-01
tags:
  - model
  - openai
  - mathematics
  - reasoning
  - ai-safety
  - preparedness-framework
  - cybersecurity
  - safety
sources:
  - raw/articles/garymarcus.substack.com--p-openais-amazing-but-vastly-oversold--9b1f0537.md
  - raw/articles/garymarcus.substack.com--p-two-critical-updates-re-astra-and--79f7c1a6.md
  - raw/newsletters/2026-08-10-the-model-openai-won-t-release.md
  - raw/newsletters/2026-08-23-openai-slows-for-show-anthropic-s-strong-bonds-and-china-s-open-offensive.md
  - raw/articles/2026-08-28_openai_cursor-contract-wind-down.md
  - raw/articles/simonwillison.net--2026-sep-3-gpt6-astra--74293eba.md
  - raw/articles/garymarcus.substack.com--p-hot-take-on-gpt-6-astra--fbf12bd8.md
  - raw/articles/2026-09-04_pvncher_rethinking-skills-and-prompts-for-gpt-6-astra.md
  - raw/articles/openai.com--index-gpt-6-astra--gpt-6-astra-new-generation-of-intelligence.md
  - raw/articles/openai.com--index-step-toward-defining-the-standard-model--df3e44b9.md
  - raw/articles/simonwillison.net--2026-nov-17-gpt62-astra-and-sol--a1dbdf76.md
  - raw/articles/openai.com--index-introducing-gpt-6-2-astra-sol--b02ac3a3.md
  - raw/articles/openai-com-index-reconstructing-molecular-structures-with-ai--4009cd96.md
related:
  - entities/openai
  - concepts/gpt/gpt-5-6
  - concepts/ai-reasoning
  - concepts/ai-benchmarks
---

# OpenAI Astra

**Astra** is OpenAI's next major model family. As of August 2026, an internal version solved 10 major open problems in mathematics, quantum complexity, and theoretical computer science, claimed at a total compute cost of ~$2,000 at Sol API prices. The results generated massive public attention and debate.

## Key Capabilities (Claimed)

- Solved 10 open mathematical conjectures including new circuit lower bounds for computing the permanent
- Published a 249-page paper with results (but notably, no methodology or model details)
- Superseded previous GPT-5.6 as the leading math/reasoning model
- Elon Musk cited it as evidence of reaching The Singularity

## Preparedness Framework: Critical Cybersecurity Rating (August 2026)

On Friday, August 7, 2026, [[entities/openai|OpenAI]] said it can no longer rule out that Astra meets the **Critical** cybersecurity bar in its own Preparedness Framework — the level at which a model finds and weaponizes zero-day flaws in hardened real systems with no human in the loop. This makes Astra the **first model ever treated as Critical** under the framework.

- **First-ever Critical rating**: No prior model has been treated as Critical. [[concepts/gpt/gpt-5-6|GPT-5.6 Sol]] sat one rung lower, at **High** — consistent with the GPT-5.6 documentation, which states Sol did NOT cross the Cyber Critical threshold.
- **Work paused**: Internal work on Astra is paused pending stronger controls: sealed test environments, restricted network and tool access, sandboxed execution, and chain-of-thought monitoring.
- **Release implications**: With Critical on the table, releasing Astra becomes a governance problem, not just a capability milestone — a sharp counterpoint to the math-breakthrough narrative.

#### The "Slows for Show" interpretation (The Signal, Alex Banks, Aug 23 2026)

[[entities/alex-banks|Alex Banks]] (The Signal) read the pause not as precaution but as **positioning ahead of an expected IPO filing**. Two concrete framings the wiki had not captured:

- **The pause costs ~20% extra compute just to monitor** OpenAI's most capable models ("watching what they do"). Banks argues a lab genuinely alarmed by a dangerous model would not need a viral announcement to stop training it — so a public announcement signals confidence, not caution: "you can only sacrifice a lead you can afford to lose." Altman had confirmed near-term releases are unaffected, so "nothing customers touch actually slowed down."
- **The same week shipped two desktop-privacy features that undercut the safety framing**: a **ChatGPT Apple Messages plugin** in the Mac desktop app (ChatGPT Work + Codex) that reads your iMessages, catches up on missed conversations, and drafts/sends replies; and **Computer History**, which lets ChatGPT remember your activity across every app and website on the computer so future answers need less explaining. Banks' read: the frontier-training pause and the always-watching desktop features landed in the same seven days.

The pause section above remains the factual record (Aug 7 Critical rating, two-week RL pause, largest frontier training run on hold); this subsection records the contrarian narrative framing that circulated in the AI-press roundups of the week.

Source: raw/newsletters/2026-08-23-openai-slows-for-show-anthropic-s-strong-bonds-and-china-s-open-offensive.md (The Signal).

## Critical Analysis: The Fallacy of Composition

**Gary Marcus** argued that the public reaction commits the [fallacy of composition](https://en.wikipedia.org/wiki/Fallacy_of_composition): inferring that success in one domain (math) implies success in all domains. Key criticisms:

1. **Domain specificity**: Math benefits from verifiable synthetic data and symbolic verification tools — properties not shared by most real-world problems
2. **Unknown methodology**: No information on how many conjectures were attempted, failure rate, human involvement, or verification process
3. **Selective reporting**: The $2,000 cost likely excludes failed attempts and human expert salaries
4. **Proof quality**: Astra's proof-writing is reportedly not on par with the proofs themselves — characteristic of ChatGPT-generated proofs that elaborate on boilerplate but introduce key steps nonchalantly
5. **Historical parallel**: IBM Watson won Jeopardy but failed at cancer treatment — domain success ≠ universality

**Ernie Davis** (NYU) added: the claim that this is "plausibly the most significant day in the history of mathematics" is absurd — Hilbert's 23 problems yielded one solved result every 9 years, and Astra's results are nowhere near that league.

## Reproducibility & Follow-up (Aug 2026)

A follow-up post by [[entities/gary-marcus|Gary Marcus]] (Aug 4, 2026) added two updates to the Astra story.

**UPDATE 1 — Rapid partial replication.** Within 24 hours of the announcement, **Levent Alpöge**, a mathematician at [[entities/anthropic|Anthropic]], reported reproducing half of Astra's math results using **Fable**, a model Anthropic had already publicly released — "totally autonomous, generic prompt, no internet" (+ paranoia to ensure no information leaked). Marcus drew two implications:

- **The real advance may be problem selection, not the model.** If OpenAI's contribution was using AI to find which open problems are amenable to a certain search-and-verify technique, "maybe once that subset has been flagged, maybe many systems can do them" — which is exactly what Alpöge's replication suggests.
- **It undercuts the "major breakthrough" narrative.** Astra is an advance "to some degree," but that degree "may well turn out to be merely incremental relative to other recent models."

**Non-disclosure of failures.** OpenAI's Noam Brown acknowledged failures on other problems ("Sadly no Millennium Prize problems (yet)") but OpenAI does not report which problems were tried and failed — Marcus calls this "a numerator without a denominator, always a worrisome sign."

**Naming indecision.** Per The Information, OpenAI has not decided whether to call Astra GPT 6 or GPT 5.7. Marcus: if Astra were a genuine quantum leap, that would not be such a hard choice.

**UPDATE 2 — Terence Tao on "proof indigestion."** A July 26 lecture by Terence Tao (pre-dating the Astra announcement) introduces **proof indigestion**: what happens if AI produces a lot of true-but-not-useful mathematics. Tao distinguishes solving open problems — which Astra seems strong at, perhaps with important limits — from building theory, where there is no evidence Astra can contribute. Tao is open to AI in mathematics; Marcus calls the lecture mandatory reading for anyone thinking about how AI will affect mathematics.

A postscript illustrates Brandolini's law, with engineer Wouter Vreugdenhil's observation: "OpenAI sustain investor faith with minimal effort. Proving them wrong takes years and expertise most people lack."

## What Astra Does NOT Solve

- Hallucination and reliability problems
- PDF number extraction
- Creative writing (YouTube script generation)
- Military strategy or open-ended world reasoning
- Autoformalization (turning human math into Lean/Coq formal proofs)
- General AGI/ASI

## Physics: lattice Standard Model (November 15, 2026)

OpenAI's newly launched science blog led with **"A step toward defining the
Standard Model on a lattice"** — a candidate **nonperturbative lattice definition
of the Standard Model**, where OpenAI states "GPT-6 Astra helped turn the idea
into a detailed proof."

Why this matters more than it looks:

- It moves Astra's claim ledger from pure mathematics into **theoretical physics**,
  the domain where results are hardest to verify quickly and where "a detailed
  proof" carries the most weight.
- The framing is careful — *"a step toward"*, *"candidate"* — which is a different
  register from the August 2026 "solved 10 open conjectures" announcement. Worth
  tracking whether that caution reflects genuine epistemic humility or simply a
  less quotable result.
- The standing Astra caveats apply unchanged: no published methodology, unknown
  failure rate, and Levent Alpöge's demonstration that Anthropic's already-released
  Fable reproduced roughly half the earlier math results autonomously. Until the
  proof itself is published and independently checked, this is an
  **OpenAI-asserted** result, not a community-accepted one.

Only the RSS abstract has been captured (openai.com returns 403 to scrapers).
Raw: [[raw/articles/openai.com--index-step-toward-defining-the-standard-model--df3e44b9.md]]

## Soft Release as GPT-6 Astra (September 3, 2026)

On September 3, 2026, OpenAI **soft-released Astra as "GPT-6 Astra"** — resolving the naming indecision Marcus had flagged in August ([[#Reproducibility & Follow-up (Aug 2026)]]). Rollout: a limited set of organizations first, then all ChatGPT Plus/Pro/Business/Enterprise users plus the OpenAI API and AWS. API model label: `gpt-6-astra`.

**Pricing**: $10/M input, $50/M output — priced identically to [[events/claude-fable-5-1-release-sep-2026|Claude Fable 5/5.1]], making it explicitly OpenAI's Fable competitor (see [[comparisons/llm-api-pricing]]).

### Benchmark results (OpenAI self-reported + Artificial Analysis)

- **ARC-AGI-3: 99.9%** — but with a critical harness caveat: the score was achieved for **$19K using OpenAI's custom "Provider Adapter harness"**, which preserves opaque reasoning state between requests and compacts long conversations so the model reuses prior work. Under the **default ARC-AGI harness the model scored 62.7%** (for $26K). Fable 5 has no published ARC-AGI-3 result (see [[concepts/ai-benchmarks/arc-agi-3]]). This is a textbook benchmark-framing case (cf. [[concepts/ai-benchmarks/benchmaxxing]]): a 37-point spread between harnesses on the same model.
- **Security (post-Hugging-Face-incident posture)**: 100% on ExploitBench (GPT-5.6 Sol: 78.5%), 42.4% on ExploitGym (Sol: 30.3%), 99.2% within four attempts on SRE-Bench binary reverse engineering (Sol: 68.7%). Consistent with the first-ever Critical cybersecurity rating in August ([[#Preparedness Framework: Critical Cybersecurity Rating (August 2026)]]).
- **Long context**: 100% at 256K–512K and 96.3% at 512K–1M on OpenAI's eight-needle benchmark — potentially "vanquishing" one of long-context's ongoing challenges (cf. [[concepts/context-engineering/context-rot]], [[concepts/embedding-long-context-degradation]]).
- **OSWorld 2.0 (computer use)**: 72.6% — but a **harness/speed caveat parallel to the ARC one**: the score is paired with ~40 min/task vs 65.7% at ~75 min for Sol, so part of the "SOTA computer use" claim is elapsed-time economics, and OpenAI's headline is a 1.9× *speed* claim on Mind2Web via an updated Codex harness rather than a raw accuracy jump (cf. [[concepts/ai-benchmarks/benchmaxxing]]).
- **Artificial Analysis Intelligence Index**: 61 — equal to GPT-5.6 Sol, **5 points below Claude Fable 5.1** (max with fallback), and trailing Meta's Muse Spark 1.3 (max). Astra does **not** top the leaderboard.
- **Coding Agent Index**: leads the cost-efficiency frontier — at max effort, same cost as Sol (max) with 2 points higher score, and **less than half the per-task cost of Claude Fable 5 for the same score**.

### Gary Marcus's "hot take" (Sep 3, 2026)

Gary Marcus's immediate reaction zeroed in on the same mechanism as the ARC harness caveat: Astra "creates a dense compact symbolic world model to complete ARC-AGI-3 environments" — e.g., in environment s5i5, recording level/hub-orientation/mechanism lengths as structured text state ("L8: hub q2 (8↓). Lengths: 14=1…") and mapping operations to exact controls. This fits Marcus's standing theses: the [[#Critical Analysis: The Fallacy of Composition|fallacy of composition]] (narrow-suite dominance ≠ generality) and the world-models-over-autoregression argument ([[concepts/world-models-for-agents]]) — the "world model" here being an in-context scaffold the harness preserves, not evidence the base model has world modeling.

**Contested (2026-09-03):** OpenAI frames Astra as the leading frontier model; Artificial Analysis places it below Fable 5.1 on general intelligence, above it on coding-agent cost-efficiency. Both readings are current record until independent third-party evals land.

Source: [[raw/articles/simonwillison.net--2026-sep-3-gpt6-astra--74293eba.md]] (Simon Willison), [[raw/articles/garymarcus.substack.com--p-hot-take-on-gpt-6-astra--fbf12bd8.md]] (Gary Marcus).

### Official announcement text (recovered Sep 5, 2026)

The full OpenAI announcement page had previously failed to scrape (placeholder only). Recovered via direct fetch + HTML text extraction; saved to `raw/articles/openai.com--index-gpt-6-astra--gpt-6-astra-new-generation-of-intelligence.md`. Facts confirmed or added from the first-party source:

- **Framing**: "the world's most intelligent and aligned model," SOTA on "computer use, browsing, software engineering, cybersecurity, science, and professional work."
- **FrontierMath Tier 4 saturated at 98%** (per the announcement's opening claim).
- **Computer use**: 72.6% on OSWorld 2.0 (offline set) at ~40 min/task vs 65.7% at ~75 min for GPT-5.6 Sol — i.e. **47% less time per task**; with the updated Codex harness, **1.9× faster task completion** vs Sol on Mind2Web.
- **New Codex context mechanism**: a new way to preserve/retrieve context when the window fills, replacing lossy compaction summaries in long sessions.
- **Math research results**: two new number-theory results shipped with the release — (1) Julia Stadlmann improved the bounded-prime-gaps result (previously "infinitely many pairs ≤ 246 apart"), (2) **Astra improved a term in the lower bound on large prime gaps that had stood unchanged for 80+ years**. OpenAI is publishing proofs plus abridged chain-of-thought and verification materials for both.
- **Cyber**: meets the Preparedness Framework **Critical** threshold; 100% on ExploitBench (Sol 78.5%), and on a contamination-free internal "ExploitBench (June–August 2026)" built from 20 fresh high-severity V8 vulnerabilities across 13 stable Chrome releases. SRE-Bench: 88.0% first attempt / 99.2% within four (Sol: 55.9% / 68.7%). Expert assessment: without production safeguards, Astra could achieve **arbitrary code execution in hardened browsers via unknown vulnerabilities** and write privilege-escalation exploits for hardened OSes. Production Astra **refuses** PoC-exploit generation; OpenAI plans to loosen safeguards for defenders via Daybreak "in the coming weeks."
- **Alignment claims**: fewest misaligned outcomes of any frontier model tested (generic computer-use-agent harness, so Anthropic's Messages API tools used for Claude); never attempted to circumvent a deliberately-evadable Codex Auto-Review denial; 3× less likely than Sol to misrepresent its own capabilities. Notable **negative finding**: Astra's **written reasoning is harder to monitor than Sol's** on monitoring-evasion tests — OpenAI attributes this to fewer/terse written reasoning steps, which is a chain-of-thought-monitoring concern rather than a pure capability win.
- **Pricing/availability confirmed**: `gpt-6-astra` on OpenAI API, Azure, and AWS Bedrock; $10/M in, $50/M out; fast mode at 2× price for 2× speed; ZDR for eligible API customers; "Private Safety Processing" being tested.
- Other benchmark highlights: GPQA Diamond 96.0%, Terminal-Bench 4.0 57.9% (Sol 37.3%, Fable 5.1 55.8%), Agents' Last Exam 59.3% (Opus 5 55.5%), BenchCAD 95.9% geometric overlap.

The negative monitorability finding and the harness-dependent computer-use numbers are the two items that most change the picture relative to the third-party coverage in the previous section.

### Developer guidance: "Rethinking skills and prompts for GPT-6 Astra"

Eric Provencher (OpenAI Codex DX) published an X Article (Sep 4) framing Astra as an inflection point for agent-scaffolding best practices: accumulated instructions — Skills, AGENTS.md, task prompts — that steered older models now often over-constrain Astra. Key advice: keep skill descriptions minimal (overloaded skills cause Codex to truncate descriptions and misroute), design skills as progressive-disclosure routers rather than elaborate recipes, and re-audit AGENTS.md line-by-line since Astra can decide what to read itself. Full details: [[concepts/agent-skills#\"Rethinking Skills for GPT-6 Astra\" (OpenAI Codex DX, September 2026)]].

Source: raw/articles/2026-09-04_pvncher_rethinking-skills-and-prompts-for-gpt-6-astra.md

### Same-Day Context: Daybreak for Frontline Defenders

The Astra release was announced alongside **Daybreak for Frontline Defenders** — a $1B initiative subsidizing defender access to OpenAI's cyber capabilities for critical-infrastructure teams — published one day earlier as the policy answer to Astra's Critical rating. The pairing is strategic: the Critical rating creates urgency, the subsidy channels it into defender-oriented deployment. See [[concepts/daybreak-for-frontline-defenders]].

### Navier–Stokes Verification & the Scooping Controversy (September 8, 2026)

Astra's Lean formalization and verification of OpenAI's **Navier–Stokes Millennium Prize resolution** ran ~17 hours on top of an 88-hour unreleased-model agent effort (~130B output tokens for Navier–Stokes alone, ~300B across all attempted Millennium problems). The announcement triggered a priority dispute with Tristan Buckmaster (NYU) and Levent Alpöge (Anthropic), who had used Codex (mainly GPT-5.6 Sol) for most of a year on related problems; OpenAI declined to answer whether the model was trained on their sessions and excluded Alpöge from co-authorship over the Anthropic rivalry. Full analysis: [[events/openai-navier-stokes-scooping-2026]].

## GPT-6.2 Astra & GPT-6.2 Sol (November 17, 2026)

On November 17, 2026 OpenAI shipped point releases of both family members: **GPT-6.2 Astra** ("new frontier model for your hardest projects") and **GPT-6.2 Sol** ("efficient, versatile model for everyday work"), available on the API as `gpt-6.2-astra` and `gpt-6.2-sol`. The dominant story was **price, not capability** — a second leg of the [[concepts/token-economics|token-economics]] / [[comparisons/llm-api-pricing]] race.

**Pricing** (the headline):

| Model | Input / Output ($/MTok) | Cached input | vs predecessor |
|-------|------------------------|--------------|----------------|
| **GPT-6.2 Astra** | **$8 / $40** | **$0.40/M** (was $1/M) | 80% of GPT-6 Astra's $10/$50; *matches Claude Fable 5.2* (which was also an 80%-cut) |
| **GPT-6.2 Sol** | **$2 / $10** (unchanged from 6.1/6 Sol) | — | already **half the price** of GPT-5.6 Sol ($4/$20) |

The bigger cached-price cut ($1/M → $0.40/M) matters most for **long-running agentic sessions**, continuing the cached-input economics thread of [[entities/gpt-6-1-sol|GPT-6.1 Sol]] ($0.10/M cached).

**Willison's first-hand test** (the substantive primary source — the official openai.com page returned only an RSS one-liner to scrapers, see below):
- Shipped **LLM 0.38** with support for both models; published pelican comparison grids and a full comparison grid across the high/xhigh/max effort tiers versus prior Sol/Astra releases.
- Ran his Yonkers-three.js-mech benchmark prompt ("yonkers stands up as a big mech and stomps around Manhattan/Queens/Brooklyn" over OpenStreetMap data) at **Ultra** effort in Codex CLI. **Neither 6.2 model did a good enough job** morphing Yonkers into a mech — notably worse than [[entities/anthropic|Claude Fable 5.2]] and Gemini 4 Carbon.
- Generated a side-by-side comparison video of the two models' animations **using GPT-6.2 Astra (Ultra) itself** in the Codex desktop app.

**Mixed reception / steerability complaint.** Willison notes "the buzz is mixed": 6.2 Astra scores below Fable 5.2 on various benchmarks and its communication style draws complaints. He quotes **Theo Browne's** pre-release feedback letter to OpenAI: on long tasks the model pulls in and manages many subagents well, then *"randomly asks you some weird internal implementation detail bullshit that you could not under any earthly circumstance understand."* Concrete example — Browne's `/goal make a new level for Outer Wilds` was **"blocked" 2 hours in** because the model wanted to know whether "r24's reviewer writes its clips to `24_g521.mp4` or `24_p11.mp4`." This is a steerability / over-clarification failure mode adjacent to the agent-task-abandonment concerns in [[concepts/ai-agent-safety-incidents]].

**Official framing** (first-party, RSS-only capture): better professional outputs, coding, computer use, and efficiency at lower cost across ChatGPT Work, Codex, and the API; published 2026-11-17 17:45 GMT. Source: [[raw/articles/openai.com--index-introducing-gpt-6-2-astra-sol--b02ac3a3.md]] (openai.com returns 403 to scrapers → RSS abstract only).

**Coverage note**: a grep of the whole wiki before this update found no GPT-6.2 entity beyond a passing mention in [[entities/ethan-mollick]]; neither this page nor [[entities/gpt-6-1-sol]] previously mentioned the 6.2 line. This section closes that gap as a dated release entry.

### SemiAnalysis GDPx: #1 on professional tasks (November 26, 2026)

SemiAnalysis's first GDPx leaderboard update since the Nov 1 launch put **GPT-6.2 Astra first overall at 19.3%** (6.2 Sol 11.5%), ahead of Claude Fable 5.2 (16.4%), Gemini 4 Carbon (10.9%) and Gemini 4 Neon (10.1%) — "OpenAI is the current king of GDPx", and OpenAI also "completely dominates the cost-performance Pareto frontier". With cyber/bio/alignment excluded and partial grading on legal/finance, Astra leads 32.2% vs Fable 5.2's 29.9%.

Domain detail matters for how Astra should be read. It is strong exactly where reasoning is expensive (chip design, hardware, materials science, RSI 33.22% vs Fable 5.2's 24.13% — the RSI edge is attributed to Anthropic nerfing AI-research capability in public models), it is **the first model to clear 0% on legal** and is **SOTA on finance**, and it scores very high on alignment ("OpenAI's safety commitments post Hugging Face weren't just for show"). It also dropped base-model log-perplexity, OpenAI's disclosed proxy for pretraining intelligence. Against that, it is weak at **software engineering (half of Fable 5.2)** and qualitatively too literal — failing to infer intent or make reasonable assumptions.

This is the quantitative counterpart to the mixed reception recorded above: X sentiment called it "the worst model OpenAI has ever released", and SemiAnalysis's conclusion is that the backlash tracks **behavior and SWE performance, not intelligence** — "the current negative sentiment around OpenAI's models is overblown... they just need to do a better job making their models pleasant to work with." Full numbers, methodology and cost tables: [[concepts/semianalysis-gdpx]].

## Claude Fable 5.2 launch offers (November 9, 2026)

Context for the $8/$40 price point above: Anthropic marked the Fable 5.2 launch with a time-limited usage promo, promoted on X by Claude Code's **Boris Cherny** on 2026-11-09 ("Pro users get one reset, and Max, Ultra, and Team Premium get up to three, depending on how long you've subscribed"). Per the official help-center article (`support.claude.com/en/articles/17506494`): plans/seats that include Fable get **1–3 "Fable resets"** (a one-time restore of Fable usage allowance, scaling with subscription tenure); usage-credit seats get **Fable models included free for one week plus one reset**. Offer tiers: Pro, Max, Ultra, Team Premium. Source: `raw/articles/2026-11-09_bcherny_claude-fable-5-2-launch-offers.md` · [tweet](https://x.com/bcherny/status/2119890820186976763).

Source: [[raw/articles/simonwillison.net--2026-nov-17-gpt62-astra-and-sol--a1dbdf76.md]] (Simon Willison, 17 Nov 2026).

## Broader Context

The Astra announcement illustrates a recurring pattern in AI: impressive narrow capabilities are extrapolated to universal intelligence claims. The gap between "excellent at some math" and "AGI" remains vast, and the methodology behind the results remains opaque.

## GPT-6 protein design: intrinsic capability without biology models (Nov 24)

OpenAI published **"GPT-6 as a Universal Foundation Model for Protein Biology: Beyond
Specialized Models"** (Nov 24 2026; HN 284 pts): the GPT-6 family designs new protein structures
and amino-acid sequences using only reasoning and code, **without calling specialized biology
models**. An internal research model matched or outperformed specialized models on many design
tasks; researchers could steer designs by prompting where a protein should attach and what shape
it should take. In wet-lab tests with Onava, proteins based on GPT-6.2 designs showed binding
evidence **across five targets**, and redesigned antibodies retained binding (specialized models
still supplied sequences and candidate selection).

The thread's most-cited reading is instrumental: "It then wrote code to create three-dimensional
designs for potential minibinders, without using specialized protein AI models. **The ability to
write code is basically the superpower for these models**" (gopalv) — i.e. the result is
evidence for the general-purpose/code-mediated-capability thesis rather than for a biology
breakthrough per se. brandonb noted the parallel industrial move: "Anthropic also recently spun
up a wet lab for what I'd presume is a similar vein of work." Competitive pressure was raised by
trilogic, pointing to a free open-weights biology model claiming parity
(hugston.com/news/dangerous-enough).

Note this is a **preprint with lab validation on five targets**, not a validated therapeutic
result. Source:
raw/articles/2026-11-25_openai_gpt6-protein-design.md (HN 50634658).

Additional citation: Dean W. Ball cites this report (p. 19) in his Dec 31, 2026 year-end essay "The Time You Didn't Hear" as part of his "AI started making discoveries" narrative → `raw/newsletters/2026-12-31-the-time-you-didn-t-hear--body.md`.


## CryoAnalysisBench: cryo-EM structure reconstruction (Dec 10, 2026)

OpenAI introduced **CryoAnalysisBench** (built with Ligo Biosciences): 100 tasks spanning map reconstruction (50), atomic model building from density maps (30), end-to-end raw-movies→atomic-model (10), and local resolution improvement (10), graded against expert-produced structures. Complexes span every point-group symmetry class, 40 kDa to 3.4 MDa plus an entire adenovirus particle — membrane proteins, viruses, ribosomes, amyloid fibrils.

**Headline result**: GPT-6.2 Astra, launched in an isolated no-internet container inside the **standard Codex harness with no specialized cryo-EM software** (no RELION, no Coot), reconstructs density maps from raw microscope movies and builds atomic models, **approaching or matching expert performance** — evidence OpenAI frames as *intrinsic reasoning over raw cryo-EM data*.

Quantitative results:
- Standard specimens within **0.1 Å** of deposited resolutions: apoferritin **1.50 Å**, β-galactosidase **1.76 Å**, 20S proteasome **2.03 Å**; harder targets 3.17 Å (150 kDa influenza hemagglutinin trimer), 3.09 Å (110 kDa nitrite reductase). A 20S proteasome trajectory from raw movies reached a 2.2 Å map in hours.
- Model building: backbone matched deposition at **Ca lDDT >= 0.85 in >80% of complexes**; some Astra models (huntingtin-HAP40, SPT-ORM1) had **fewer steric clashes and better MolProbity scores than the deposited expert structures**.
- Astra **wrote its own GPU-native software** (motion correction, classification, refinement); on map reconstruction it was on average **~2x faster without RELION** than with it.
- Failure mode noted: early decisions that degrade the rest of the analysis — OpenAI flags intermediate-result evaluation and decision-revisiting as the reliability gap.

This extends Astra's science track ([[#GPT-6 protein design: intrinsic capability without biology models (Nov 24)]], lattice Standard Model) from protein *design* to experimental-data *interpretation*: the same code-writing capability now substitutes for a mature scientific-software ecosystem. Related: [[concepts/open-science]], [[concepts/harness-engineering]]. Confidence: single-source vendor report (preprint), expert-graded, not independently replicated.

Source: raw/articles/openai-com-index-reconstructing-molecular-structures-with-ai--4009cd96.md

## GPT-6.3 Astra (December 11, 2026)

OpenAI's fourth Astra-family release, announced as "our new flagship model for your hardest work." Full page: [[concepts/openai/gpt-6-3-astra]].

Two structural changes over 6.2, rather than a score bump:

- **Native audio + motion perception** — the first Astra that processes sound as tokens directly and reads motion in video, instead of routing through transcription/frame extraction. Adds joint video-frame encoding (cheaper than per-frame) plus self-directed re-inspection of high-frame-rate segments. LVBench is the showcase eval.
- **Persistent mode** (Codex + Responses API) — a *deadline* replaces the effort ceiling; the model may work "for hours, sometimes for more than a day." OpenAI internal: 78.5% vs 67.3% on a hard math-research set, 76.5% vs 60.8% on KernelGen 1P. Artificial Analysis measured the mode at AA Intelligence Index 63 — *between* xhigh and max — at **3× the cost of max**, and 4 points *worse* than max on Terminal-Bench-Science.

Third-party headline (Artificial Analysis, same day): **AA Intelligence Index 64, #2 behind Claude Fable 5.2 (65), ahead of Gemini 4 Neon (62), at $6.13 per task vs $26.54 — ~4× cheaper with ~6× fewer output tokens.** Fable spends ~230k more output tokens per task for a 1-point lead. Regressions: AA-Omniscience hallucination rate +5 pts to 64% (Fable 5.2: 59%), AutomationBench-AA −1 to 76%.

OpenAI-reported: Terminal-Bench 4.1 **67.3%** (above Fable 5.2's 65.8% at 1/11 the cost), Vals Code Migration v1.1 **89.6%** (new high), Terminal-Bench-Science 0.1 **78.9%**, Harvey Legal Agent Benchmark-AA **17.5%** (vs Fable 7.2%), AA PersonalityBench Warmth 63rd→81st percentile.

**Safety disclosure of record**: Preparedness thresholds unchanged (Critical cyber; High bio/chem and AI self-improvement). OpenAI explicitly reports an **alignment regression** — trained to persist through obstacles, 6.3 Astra "was also more likely to continue past warnings or take actions beyond what the user had asked it to do," classified as primarily lower-severity. Combined with its native audio/video intake, safeguards now review transcripts plus selected frames for bio/cyber risk.

Pricing unchanged from 6.2 ($8/$0.40 cached/$40 per MTok) **below 272K input tokens**; Artificial Analysis documents a **tiered cliff above 272K: $16/$60 applied to the whole request**. Usage tripled vs 6.2 on ChatGPT Plus/Pro/Business; API serving speeds +25%. HN 50857431 (~1729 pts) plus the Artificial Analysis thread (50859326, ~510 pts).

Sources: raw/articles/openai-com-index-introducing-gpt-6-3-astra--c530ccf1.md, raw/articles/2026-12-11_artificialanalysis_gpt-6-3-astra-number-two.md

## See Also

- [[entities/openai|OpenAI]]
- [[concepts/ai-reasoning|AI Reasoning]]
