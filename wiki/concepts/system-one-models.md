---
title: "System One Models (Fast Structured-Decision LLMs)"
created: 2026-09-20
updated: 2026-12-08
type: concept
tags: [model, structured-outputs, inference-speed, classifiers, model-routing, token-economics, small-models, decision-centric, probabilistic, real-time, sgnt, jev, ai-industry-economics, evaluation]
sources:
  - raw/articles/2026-09-17_typesafe_introducing-system-one-models-and-jev.md
  - https://simonwillison.net/2026/Nov/11/gemini-decisions-api/
  - raw/articles/seangoedecke.com--jev-means-structured-output-is-interesting-again--e24ec7ee.md
  - raw/articles/seangoedecke.com--two-techniques-for-working-with-system-one-models--78f4cc6a.md
  - raw/newsletters/2026-09-19-ainews-here-are-6-clones-of-jev-in-2-days.md
  - raw/articles/2026-09-19_parallel-web-systems_testing-jev.md
  - raw/articles/2026-09-21_github_ekzhang-openjev-sglang.md
  - raw/articles/2026-10-06_omarsar0_jev-as-a-judge-for-agent-evaluations.md
  - raw/articles/2026-10-19_cloudflare-clairic-extraction-model.md
  - raw/articles/youtube.com--watch-2026-nov-28-ai-engineer-your-llm-judge-is-hallucinating-too--DQwcuXgA.md
  - raw/articles/youtube.com--watch-2026-nov-28-ai-engineer-autocomplete-for-actions-system-one--5hhlNHRV.md
  - raw/articles/huggingface.co--j-raghavan-s1-gemma4-26b-decision--b3f1c0a2.md
confidence: medium
---

# System One Models (Fast Structured-Decision LLMs)

**System One models** are a model class that takes unstructured state in and emits *only typed, structured decisions* — multiple-choice answers, classifications, routes, scores — instead of free text. Named after Kahneman's fast/intuitive "System 1" thinking (vs. slow/deliberate "System 2"), the class was launched by [[entities/typesafe-ai|TypeSafe AI]]'s model **Jev** on 2026-09-15. The defining property is not a new architecture but a *contract*: the output space and structure are fixed in advance, so the model never emits a type error and can answer many questions in a single forward pass.

## The core mechanism: give up strings, gain parallelism

An ordinary LLM is autoregressive — it emits one token per forward pass, so even a JSON answer costs a generation pass per token (`{`, `"`, `answer`, …). A System One model drops string generation and reads the answer off the logits for a small set of user-provided choices. Multiple questions are batched into one pass.

| Dimension | Frontier LLM | System One (Jev claim) |
|---|---|---|
| Output | Free strings (needs parse+validate) | Type-safe structured values, "never a type error" |
| Sampling | Sequential, one token at a time | Parallel, all outputs in a single query |
| End-to-end latency | 3–329 s | 70–500 ms (40×–200× faster) |
| Output pricing | ~5× input tokens | Input $0.042/MTok; output "free / too cheap to meter" |
| Confidence | Overconfident, inconsistent | Calibrated probabilities on every output |
| Optimizer | RLHF / RLVR | RLCD (Reinforcement Learning for Calibrated Decisions) |

Claimed headline numbers: **193.6× faster, 444.6× cheaper** on their workflow evals. Source: [[raw/articles/2026-09-17_typesafe_introducing-system-one-models-and-jev]].

## The skeptic's counter: this is one LLM trick, not a moat

Sean Goedecke's read is that Jev's "secret sauce" — single-token structured inference — **is already available on any LLM** and needs no new model. Prefill the response with `"choice": "` and generate a single token restricted to the provided choices; batch many such questions via ordinary inference batching. As long as you can reach the logits and prefill, any LLM becomes a general fast classifier. He "vibed up" a working version in **~150 lines of Python** (most of it error handling). His conclusion: Jev's value is mostly the inference *strategy*, not the weights — expect labs to ship official fast-decision variants once it gains traction (he names the hypothetical "GPT-5.6-Terra-System-One"). ^[raw/articles/seangoedecke.com--jev-means-structured-output-is-interesting-again--e24ec7ee.md]

Where a bespoke model still wins (both Goedecke and TypeSafe agree): being fine-tuned *only* on structured output, and Jev's claimed calibration — its confidence estimates are real, which a naïve Qwen wrapper is not. This is why Goedecke's two-techniques writeup found his Qwen-based clone degraded on high-cardinality tasks where Jev "benefits from being specifically trained to give confidence estimates."

## Two programming patterns for the class (Goedecke, 2026-09-18)

Goedecke reimplemented Jev's Doom and Wikiracing demos on Qwen3-8B and extracted the reusable tricks:

1. **Tiered goals (multi-rate loop).** One 200 ms forward pass has enough compute to *react* but not to *derive a short-term goal* — the raw model just held "shoot" and wandered. Fix: periodically (every few seconds) pick among a fixed set of goals and inject that goal into the fast loop. Stacking loops (strategic 10 s → tactical 5 s → target 1 s → input 100 ms) recovers the compute that test-time reasoning would normally supply. This is the classic game/robotics goal-decomposition pattern, now applied to LLM decision frequency.
2. **Tournament sampling.** Jev caps at **255 choices**; naïve scoring breaks past ~100 options. Instead of Jev's "score independently then choose" (which failed for Goedecke), feed ~100 candidates at a time and re-run on the survivors. The model found the ideal 3-link Wikiracing path. Reasoning: LLMs are far better at *relative* judgements than *absolute* ratings.

Source: [[raw/articles/seangoedecke.com--two-techniques-for-working-with-system-one-models--78f4cc6a.md]].

## Diffusion: 6 clones in 2 days

Within two days of the 2026-09-15 launch, **6 Jev clones** appeared (AINews, 2026-09-19). Independent builders published first-principles reproductions — Parallel Web Systems' "testing Jev," SGNT's "you could have built Jev" — and Samuel Colvin benchmarked Jev vs. Claude Sonnet via [[concepts/pydantic-ai|Pydantic AI]]. This 48-hour replication rate is the strongest evidence for Goedecke's "no substantial moat" thesis: the interface, not the architecture, is the durable artifact. ^[raw/newsletters/2026-09-19-ainews-here-are-6-clones-of-jev-in-2-days.md]

The most substantive independent test is Parallel Web Systems' eval against rerankers they run "billions of times a day": Jev hit **NDCG@10 0.7 on search reranking — comparable to one of their custom rerankers**, with competitive latency, but lost to internal models on topic classification (large label set) and query-freshness classification (out-of-distribution). Jev's per-document cost was higher, though Parallel noted it likely becomes cost-competitive for teams without their own inference infra. Verdict: a strong zero-shot starting point when you don't already have a trained classifier. See [[entities/parallel-web-systems|Parallel Web Systems]] for the full table.

## Kev: the ecosystem test (2026-09-21)

Three days after launch the clone wave turned into a **toolkit wave**: Jared Palmer published **Kev** — a tiny family of Jev-like decision models fine-tuned on top of [[entities/dqwen3-5|dQwen3.5]] (hybrid attention-diffusion) — hitting HN's front page (156 pts, [item 49783999](https://news.ycombinator.com/item?id=49783999)). Two smaller spins followed the same day: **Jev-Leftpad** (97 pts, [item 49784706](https://news.ycombinator.com/item?id=49784706)) and a Jev-as-chatbot demo that its author admits is "lousy" (150 pts, [item 49778162](https://news.ycombinator.com/item?id=49778162)) — the latter being direct empirical confirmation of the "conversing is out of scope" boundary above. CUA-S1 ([item 49767564](https://news.ycombinator.com/item?id=49767564)) extended the System One idea to computer-use action selection. The 72-hour arc — stealth launch → 6 clones → a fine-tunable open family — matches the "interface, not architecture, is the durable artifact" thesis: value is consolidating around the decision-interface convention, not any single model.

## Jev-as-a-Judge: judging agent trajectories (2026-10-06)

Elvis Saravia's DAIR.AI tutorial demonstrates the first major *evaluation* application of the class: feeding Jev an agent's full trajectory (request, policy, every tool call and result, final reply) plus short typed questions, and getting a calibrated verdict on whether the agent actually did the work — catching overclaiming-style failures ("Your refund has been processed" when the refund tool timed out) that a reply-only judge would miss. Uses an accept/escalate threshold policy (80%: pass / fail / send to review). The accompanying paper *JEV-as-a-Judge: Accept When Confident, Escalate When Unsure* (Li et al., 2026) reports confident-verdict-accept + escalate-the-rest routing beating GPT-6 alone by 0.9 points on 1,610 held-out cases at 41% of the cost — with Jev best when the verdict is readable directly from evidence (within 3 points of GPT-6 at 0.36% of its cost) and weakest on math/code/logic derivation, misleading-style comparisons, and reference-free writing. Caveat the tutorial itself surfaces: Jev scored a run that skipped the required order lookup at ~86% likely correct — the judge must be validated against human labels before being trusted. Source: [[raw/articles/2026-10-06_omarsar0_jev-as-a-judge-for-agent-evaluations]].

## What it is *not*

- **Not a new scaling axis.** Losing test-time compute caps the class near non-reasoning LLM strength. Goedecke: don't treat it as a route to *smarter* models — it trades ceiling intelligence for latency/consistency.
- **"Can't hallucinate" is a semantic dodge.** It can still pick the wrong provided choice ("the sky is red"); that's a mistake, not a type error. Type-safety ≠ correctness.
- **A complement to, not replacement for, [[concepts/test-time-compute|test-time compute]].** It is the "fuzzy if-statement" layer of software — classify, route, score, extract, guardrail — where hand-written branching is too brittle and full-LLM calls are too slow/costly. See [[concepts/token-economics]], [[concepts/coding-agents/model-routing|Model Routing]].

## Cloudflare Clairic: the first System One *extraction* model (2026-10-19)

Every System One model to date (Jev, Clef, the Kev family) was a **decision model**: input state + a fixed list of candidate questions → a calibrated probability for each option. On **2026-10-19 Cloudflare announced Clairic**, hosted on Workers AI as `@cf/cloudflare/clairic` (open-weights promised "soon"), and reframed the class as **two sub-classes distinguished by what they return**:

| Sub-class | Example | Input → Output |
|-----------|---------|----------------|
| **Decide** | Jev, Clef | state + candidate options → a probability per option |
| **Extract** | Clairic | unstructured input → typed **values** (extracted / computed / forecast) |

Clairic's three output kinds: **extracted values** (text copied from input — name, order ID, description — each returned as a *span with character offsets + a confidence score*, so answers are traceable to their source), **computed values** (numbers derived from unstructured input without pre-sanitizing, with an 80% range), and **forecasted values** (future values of a series, one estimate per step-ahead, each with its own 80% interval).

Cloudflare's motivating observation is an economic one: a large share of "structured-output" traffic to frontier LLMs has the same shapes again and again — *"What's the invoice total? When was this delivered? How many days late? What will this repair cost? What will traffic look like over the next 24 hours?"* These aren't enumerable option lists (so decision models can't take them), so they fall to LLMs — expensively and unreliably (invalid JSON, misread digits, no provenance). The proposed division of labour: *"Extraction models turn raw input into typed values, decision models turn values into decisions, and LLMs turn decisions into words."* Like other System One models, Clairic processes input in a single forward pass, charges only for input tokens, and typically answers in under a second. Source: [[raw/articles/2026-10-19_cloudflare-clairic-extraction-model]].

This extends the "interface, not architecture" thesis above: Cloudflare reached the same single-pass, input-only-priced conclusion TypeSafe did, then generalized the interface from *decide-among-options* to *extract/compute/forecast-typed-values*. It also raises a new open question — whether an extraction model's span-grounded outputs can out-compete the parse/validate/retry pipelines teams build on top of general LLMs.

## Frontier-lab SKUs arrive: GPT-6 Luna, then Gemini Decision 1 (2026-11-11)

Goedecke's September prediction — that labs would ship official fast-decision variants once Jev gained traction — came true. OpenAI launched **GPT-6 Luna** first; on **2026-11-11 Google joined with Gemini Decision 1** ([[entities/gemini-decision-1]]), an API almost identical to Jev's: the same three question types (yes/no, choice, rubric-scoring), even reusing Jev's term **"Noul"** for a yes/no question. The three-vendor field as of Nov 11, 2026:

| | Jev (TypeSafe) | GPT-6 Luna (OpenAI) | Gemini Decision 1 (Google) |
|---|---|---|---|
| Input $/MTok | **$0.042** | $0.10 | $0.10 |
| Output | free | free | free |
| Modalities | text + JSON | text + images | **text, images, audio, video, PDFs** |
| Yes/no outputs | 1.0 / 0.0 saturated | 1.0 / 0.0 saturated | non-saturated probabilities (e.g. 0.9234) |

Two open questions partially resolve: the class **is** now a lab SKU (two of the three major labs), and input-only/free-output pricing has become the category standard. Google's multimodal coverage (video/audio/PDF decisions) is a capability axis no launch-era System One model had; its non-saturated probabilities may also matter for confidence-banded routing ([[concepts/calibrated-escalation]]), pending independent eval. Source: https://simonwillison.net/2026/Nov/11/gemini-decisions-api/

## Production deployment: ZoomInfo Agent Teams (2026-11-28)

The first detailed *production* case study for the class — and the strongest evidence yet that the
decision model's payoff is in **agent verification**, not generation. Brian Kennedy (ZoomInfo, AI
Engineer, [video](https://www.youtube.com/watch?v=DQwcuXgAIA0)) replaced his team's LLM-as-judge step
with Jev across **ZoomInfo Agent Teams** (multi-agent orchestration in GTM Studio; specialist agents over
Salesforce/HubSpot/Slack running GTM workflows). Full analysis: [[concepts/evaluation/llm-as-judge#Judge hallucination as a named failure (AI Engineer, Nov 2026)]].

Why the decision-model interface fit: customers compose **any agent × any tool × any order**, so a
generative judge would need a bespoke rubric per workflow. Instead every step gets the *same* typed
battery — one accept/redo/stop choice plus seven receipt-answerable yes/no questions — which is exactly
the "fixed output space, all questions in one pass" contract above.

Numbers that matter for the category: the incumbent LLM judge measured **65% correct** on 500 labelled
production steps; Jev caught **74 of the 82** fabricated-success steps it passed, and in 37,000-decision
shadow mode caught **623 vs 294** of clearly-failed-tool-call steps. Confidence-band routing
(accept ≥30%, redo/stop ≤5%, escalate the middle to the LLM) means the decision model is a **filter, not
a replacement** — the same accept-when-confident / escalate-when-unsure policy as
[[concepts/calibrated-escalation]]. Cost/latency at judge scale: **~10× faster, ~40× cheaper**, with
every step blocked on its judge.

Also relevant: Scott Roberts (**Workday**, same AI Engineer talk track) uses Jev as *"autocomplete for
actions"* — see [[#Workday: Jev as autocomplete for actions (2026-11-28)]].

## Open questions

- Did the Kev/dQwen3.5 fine-tune lineage generalize System One beyond TypeSafe's training recipe (RLCD-free distillation)?
- Does RLCD calibration survive outside TypeSafe's own workflow evals (whose reference answers are the average of Astra + Fable, biasing toward OpenAI/Anthropic)?
- ~~Will "System One" become a lab SKU~~ → **Yes** (Luna Oct/Nov 2026, Gemini Decision 1 Nov 11 2026); remaining question: can Jev's $0.042 price advantage hold against $0.10 frontier-lab SKUs?
- Are Gemini Decision 1's non-saturated probabilities genuinely better-calibrated than Jev/Luna's saturated 1.0/0.0, or just softer outputs?

## Community clones: openjev-sglang (2026-09-21)

Eric Zhang ([[entities/eric-zhang|Eric Zhang]], Thinking Machines Lab) shipped **openjev-sglang** — the Jev HTTP API reimplemented on **Qwen3.6-35B-A3B + SGLang 0.5.19** (Rust frontend, radix caching, breakable prefill CUDA graphs), deployed on Modal with B200 containers. The engineering is exactly Goedecke's prescription executed at production grade: prefill-only inference, **N+1 one-token calls** for N questions (one radix-cache-warming prefix call plus concurrent per-question branches reading answer-label logprobs via `token_ids_logprob`), and single-token answer labels A–Z/AA–AZ verified against the tokenizer so 64-way classification stays an exact one-token readout. Zhang also ran a **$5 / 10-minute SFT on Tinker** to make Qwen respond better to Jev-style prompts, claiming +8% GPQA Diamond and +12% MMLU-Pro, and evaled Jared Palmer's Kev for comparison. Caveats he flags himself: radix reuse is opportunistic (hybrid Qwen's recurrent state can reduce hits) and SGLang's RadixAttention batching is assumed but unverified. This is the strongest engineering demonstration yet that the Jev contract is a *retrofit* on any open model with logits access — supporting the "interface, not architecture" thesis. Source: [[raw/articles/2026-09-21_github_ekzhang-openjev-sglang]].

## HN reception of the Gemini Decisions API launch (Nov 12, 2026)

The HN thread on Google's Decisions API announcement (453 pts / 142 c) is a useful read on how practitioners evaluate this category:

- **Multimodality is the differentiator people actually use.** "It's a bit more expensive than other Decision Models in the same lane. However, it can accept Audio and Video as input as well and for those specific cases it can be extremely useful" ([waximabbax]). [jermaustin1] describes a home-rolled Jev-equivalent file organizer built by Claude on distilled Qwen 3 VL at ~3 images/second — i.e., before frontier SKUs existed, practitioners were distilling their own.
- **Probability calibration is the real technical moat.** [eminence32] asks the key question — why not get probabilities from logprobs of yes/Yes/YES vs no/... ([NitpickLawyer] notes vLLM libraries do exactly this); [janalsncm] and [ashdksnndck] answer: zero/few-shot classification has existed since before models could complete sentences; the decision models win on tuning + data, and non-saturated probabilities are what grammar-constrained decoding cannot deliver.
- **Speed of cloning is now the market signal.** "It took OpenAI 2 weeks after Jev to release a decision endpoint, and now google does it 2 months later. Why such a difference? Bureaucracy? Quality control?" ([IncreasePosts]); [nrightnour] notes OpenAI was already building a Decisions API before Jev shipped. [JamesSwift] frames the whole category as surprising-in-retrospect the way GPT-2/3 were: "Distilling that system down even further into a decision model again does not seem like it should work. But it seems to."
- **Portfolio skepticism**: [florkbork] warns Google is simultaneously killing Jules (killedbygoogle.com) with no migration path, doubting the product's longevity; [Catloafdev] counters that a model release with benchmarks is not an app — "it won't simply be 'killed' like apps might." Benchmarks reportedly show Google's model ahead of both OpenAI's and Jev's on the same evals ([iamdelirium]).

Taken together: the category's competitive differentiation is settling on (a) modality coverage, (b) calibration quality, (c) per-unit price, in roughly that order of practitioner weight — not headline accuracy.
## Workday: Jev as autocomplete for actions (2026-11-28)

Scott Roberts (Workday, AI Engineer, [video](https://www.youtube.com/watch?v=5hhlNHRVxB4)) reports
experimenting with Jev inside HR and finance workflows at Workday's **11,000+ customer organizations**
scale, under the framing **"autocomplete for actions: System One from the UI to the DB."**

His diagnosis of the naive agentic loop (user request → decide → run tools → judge → repeat) is that
**each step is an LLM call, and that's both too much and the wrong tool**:

- **Too much intelligence.** Every hop pays for slow, deliberate, expensive System-2 thought, when most
  hops in a well-understood workflow are instantaneous recognitions — Kahneman System 1.
- **Wrong tool.** "LLMs are a hammer looking for a nail." What the loop actually needs is something
  *fast, smart, easy to use, generalized, and very cheap*.

His reduction is the same one the class is built on, stated from the product side: from a code
perspective a Jev-like model is **"really just a conditional — if this happens, this should happen"** —
and the interesting engineering question is *which* of those conditionals are worth exploring. The
Workday split he works from maps onto that: quick transactional actions (see my payslip, request a day
off) are System-One territory, while "dive into a ton of data and work out what's going on" stays
System-Two. This is a useful counterweight to the "no moat" skepticism above — for a vendor shipping
agentic workflows into 11k orgs, the binding constraint is *per-step latency and unit cost across millions
of routine actions*, where a single-pass decision model beats any prefill trick wrapped in bespoke
serving code.

## s1: an open calibrated System One on Gemma 4 (2026-12-07, community)

Philipp Schmid surfaced **s1-gemma4-26b-decision** (j-raghavan, Hugging Face) while replying to a Google
DeepMind / Gemma thread — "Seems like the community is already training some." It is the most rigorous
open reproduction so far of the Jev contract on an *open base model*: **Gemma 4 26B-A4B-it** (MoE, 26B total /
~4B active) LoRA-fine-tuned on **101,470 typed decision rows** and merged. Unlike the openjev-sglang retrofit
(which fakes decision behaviour with a prefill + logprob trick), s1 is genuinely trained for calibrated
single-pass decisions, and reports the three question types of the Jev interface — `choice`, `noul` (yes/no),
`score` — returning a probability per option in one forward pass.

Reported held-out results (JevBench 1,700-case subset, raw / dev-calibrated):

| System | JevBench | Custom structured | Prompt injections caught / false alarms |
|---|---|---|---|
| **s1** (bf16) | **0.808 / 0.817** | **0.971 / 0.981** | **45/53, 0** |
| Gemma 4 26B-A4B untuned | 0.770 / 0.799 | 0.948 / 0.960 | 35/53, 0 |
| s1, Ollama int4 (laptop) | 0.801 / 0.804 | 0.966 / 0.981 | 46/53, 0 |
| Jev 1.13 (closed) | 0.835 / 0.856 | — | — |

Methodological details worth noting: McNemar p = 0.0005 against the untuned base; calibrators fitted on dev
splits only; raw ECE 0.083 vs Jev's 0.081; FP8-through-vLLM and int4-through-Ollama are both evaled against
bf16 with paired tests (differences "under about ±1.5 points are within noise"). Per-decision latency: median
27 ms (FP8) / 39 ms (bf16) on one RTX PRO 6000. The card also documents two easy footguns: the prompt **must
start with `<bos>`** (−3 pts otherwise) and must be loaded with `Gemma4ForConditionalGeneration`, not a plain
causal-LM class.

Positioning: s1 closes the calibration gap that Goedecke identified as the one place a bespoke model beats a
wrapper (his Qwen clone degraded on high-cardinality tasks where Jev "benefits from being specifically trained
to give confidence estimates"), yet still trails closed Jev by ~3 pts on JevBench. Code, training data and
leaderboard are all Apache-2.0/open ([repo](https://github.com/j-raghavan/s1-decision-model)), making it the
strongest available starting point for teams that want a self-hosted decision model instead of a hosted API.
Source: [[raw/articles/huggingface.co--j-raghavan-s1-gemma4-26b-decision--b3f1c0a2]].

## Related
- [[entities/typesafe-ai|TypeSafe AI]] — the lab behind Jev
- [[concepts/evaluation/llm-as-judge|LLM-as-Judge]] — the agent-verification use case ZoomInfo shipped in production
- [[entities/workday]] / ZoomInfo — the two Nov 2026 AI Engineer production deployments above
- [[entities/sgnt-jev-article|SGNT — You Could Have Built Jev]] — first-principles reproduction
- [[entities/parallel-web-systems|Parallel Web Systems]] — independent eval against production fine-tuned rerankers/classifiers (NDCG@10 0.7 on search reranking; large-label-set and OOD tasks favored internal models; cost-per-document materially higher but likely competitive for teams without own inference infra)
- [[concepts/structured-outputs|Structured Outputs]] — the schema-validation substrate this class hardens
- [[concepts/token-economics|Token Economics]] — why free parallel output rewrites the cost curve
- [[concepts/coding-agents/model-routing|Model Routing]] — the routing/guardrail use case System One serves natively
- [[concepts/calibrated-escalation|Calibrated Escalation]] — Hightouch's Jev+Opus hybrid judge (Nov 2026, HN 488p): Jev's confidence calibration (mistakes near 50%) beats Luna's (overconfident 90–100%) and is what makes confidence-band escalation to a frontier model work — 98.8% @ >4x lower cost
