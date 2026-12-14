---
title: "Decagon"
type: entity
created: 2026-05-08
updated: 2026-12-04
tags:
  - company
  - ai-agents
  - speech
  - inference
aliases: ["Decagon AI"]
sources:
  - https://decagon.ai/
  - https://decagon.ai/about
  - raw/articles/2026-08-13_decagon_browser-actions.md
  - raw/articles/2026-08-19_decagon_teaching-flow-matching-tts-with-rl.md
  - raw/articles/2026-08-21_decagon_scaling-real-time-tts-inference.md
  - raw/articles/2026-08-20_decagon_decagon-assist.md
  - raw/articles/2026-11-11_decagon_how-we-taught-our-agents-to-recognize-other-agents.md
  - raw/articles/2026-11-12_decagon_introducing-alto.md
  - raw/articles/2026-12-04_decagon_arcus-and-adherence-bench.md
  - raw/articles/2026-12-04_decagon_how-we-built-arcus.md
---

# Decagon

Decagon is an AI-powered customer support platform that builds, optimizes, and scales AI agents for enterprises. Its generative AI agents handle complex inquiries end-to-end — answering questions, processing refunds, canceling subscriptions, and more — across chat, email, and voice channels.

| | |
|---|---|
| **Type** | AI Platform / Enterprise SaaS |
| **Founded** | 2023 (San Francisco, CA) |
| **Leadership** | [[entities/jesse-zhang]] (Co-founder & CEO), Ashwin Sreenivas (Co-founder & President) |
| **Key Products** | Decagon AI Agents (voice, chat, email), Decagon Duet, Agent Workbench, Watchtower (QA), Proactive Agents |
| **Website** | [decagon.ai](https://decagon.ai) |
| **Tech Blog** | [decagon.ai/blog](https://decagon.ai/blog) |

## Key Facts

- Founded in August 2023 by Jesse Zhang (ex-Google, Citadel, Harvard CS) and Ashwin Sreenivas (ex-Palantir, Stanford)
- Valued at $4.5 billion as of 2026; raised $481M+ total including $250M commitment
- Serves over 10 million customers with 80% deflection rate and 93% quality score
- Named a leader in conversational AI support across retail, travel, fintech, health, and telecom

## Products & Technology

Decagon's platform includes AI agents defined in natural language via Agent Operating Procedures (AOPs), Agent Workbench for debugging, Watchtower for QA monitoring, Proactive Agents for outbound engagement, and Duet for assisted agent building. Supports voice 2.0 with real-time streaming, simulations for testing, and full auditability.



### Agent Engineering at Decagon

Decagon employs Applied Software Engineers (ASWEs) focused on agent engineering — building at the frontier of AI agent capabilities:

- **Technical scope**: Prompt-to-agents wiring, knowledge bases, tools, multi-channel communication, latency optimization (time-to-first-token benchmarking), reliability infrastructure (retries, failover, monitoring)
- **Product impact**: Treats customer bespoke requirements as platform improvements (e.g., Block/Square/Cash App voice interaction improvements shipped as product features for all customers)
- **Customer outcomes**: ASWEs directly influence deals, revenue, and product direction
- **Cross-functional**: Works with orchestration, research, infrastructure, product, and APM teams

Authored by Kathryn Zhou (May 11, 2026).


## Duet Autopilot — Redefining Forward Deployment (June 2026)

Decagon launched **Duet Autopilot**, a paradigm shift in how AI customer support agents are deployed and improved. Rather than the traditional "forward deployment" model (consultants on-site configuring agents), Duet Autopilot automates the full deployment lifecycle.

**Key components:**
- **A/B Testing**: Automated experimentation — run multiple agent configurations simultaneously, measure performance, and auto-select winners
- **Simulation**: Test agents against synthetic customer scenarios before going live, reducing deployment risk
- **Watchtower QA**: Continuous quality monitoring post-deployment, with automatic detection of regression and drift
- **Agent Development Kit**: Tools for engineering teams to build, test, and iterate on agent behavior programmatically

**Significance**: Decagon's approach challenges the consulting-heavy enterprise AI deployment model. By automating deployment and improvement, they aim to make AI customer support self-service rather than professional-services-dependent.

Source: [How Decagon is redefining forward deployment — Decagon Blog](https://decagon.ai/blog/how-decagon-is-redefining-forward-deployment)

## Anti-FDE Philosophy: Product-Driven Deployment (Aug 2026)

Jesse Zhang's "To FDE, or not to FDE?" (2026-08-11, 1104 bookmarks) articulates Decagon's explicit rejection of the FDE-heavy model that Palantir pioneered and Anthropic/OpenAI are now adopting:

- **Two-thirds of deployment work now autonomous through Duet** — configuration, iteration, and tuning that used to require a human in the loop
- **Days to launch first AOP** — even for big banks, airlines, telcos
- **Product-driven bet**: Customer service is high-volume, repeatable, decomposable — the FDE model's bespoke approach is structurally mismatched
- **Key tradeoff**: Refused to hack solutions in the field when faster; turned escalations into requirements instead of patches
- **Core insight**: FDEs should be a discovery tool that feeds product, not a permanent business model. "FDEs eat pain and excrete product. If yours are eating pain and excreting more pain, you don't have an FDE team. You have a services business."

Source: [To FDE, or not to FDE? — @thejessezhang](https://x.com/thejessezhang/status/2087198484093149421)

## Browser Actions — Computer Use for CX Agents (August 2026)

Decagon launched **Browser Actions**, a computer-use capability that lets AI agents log into, navigate, and complete tasks inside web-based systems that lack traditional API integrations — internal claims systems, partner portals, vendor dashboards, and legacy on-prem tools.

**Key capabilities:**
- **Direct page interaction**: Reads on-screen content, clicks elements, fills fields, waits for page loads — operates the same UI a human would use
- **No integration build required**: Uses the existing website/application login, not a backend API connection
- **Security**: Runs inside SOC-2/GDPR/HIPAA/CCPA-compliant sandboxed containers with full audit logging of every click, field entry, and page transition
- **Failure handling**: If an expected field is missing or a screen fails to load, the agent stops and escalates at the exact failure step

**Use case example**: A banking customer reporting a lost/stolen account — the agent navigates the multi-step help center flow (routing depends on customer answers), fills forms, submits the report end-to-end without the customer leaving the chat.

**Significance**: Browser Actions extends Decagon's agent capabilities beyond API-connected systems into the long tail of enterprise software that only exposes a web UI — addressing the "last mile" of enterprise automation where legacy systems have no API.

Source: [Introducing Browser Actions — Decagon Blog](https://decagon.ai/blog/browser-actions) (Bihan Jiang, Director of Product, Aug 5, 2026)

## Flow-DPO / Flow-GRPO — Post-Training Flow-Matching TTS with RL (Aug 2026)

Decagon published the internals of its work on **post-training modern flow-matching text-to-speech (TTS) models with preference- and group-based reinforcement learning**, introducing two methods it calls **Flow-DPO** and **Flow-GRPO**. The motivating problem: modern TTS sounds natural on average, but "average quality hides the failures that matter most" — a rushed sentence, misplaced pause, or flattened intonation dominates the impression of an otherwise convincing interaction. The post-training goal is not a better mean sample but a **tighter distribution**: fewer tail failures, no leakage onto ordinary prompts, and no loss of intelligibility, speaker identity, or naturalness.

**The core mismatch:** [[entities/vibevoice|flow-matching]] models generate speech by learning how to continuously transform noise into audio — after the initial noise is chosen, generation follows a *deterministic* trajectory (a learned velocity field), not a sequence of distribution-sampled actions with explicit log-probabilities. An autoregressive backbone conditions a flow head that emits the next latent audio patch as a deterministic update. That breaks the machinery standard preference/RL methods assume:
- **DPO** needs a policy-vs-reference log-probability gain — a flow model exposes no exact waveform likelihood.
- **GRPO** needs old and current action log-probabilities — a deterministic trajectory provides none.

**Flow-DPO (preference learning without exact likelihoods):** a flow model can't produce exact waveform likelihoods, but it *can* measure how well its velocity field fits a supplied audio trajectory. Decagon replaces the unavailable policy-vs-reference log-probability gain with a **negative relative flow loss** (built from the standard flow-matching loss, sampled flow times, and a strength coefficient), reusing the same flow times and noise for policy and reference to reduce variance. Winner-side flow and stop-head anchors preserve reconstruction and termination. The flow loss is *not* an exact likelihood — it only provides the relative signal DPO needs to separate preferred from rejected trajectories. Dataset quality is decisive: an early Flow-DPO run for a `[cough]` control tag failed because many "rejected" samples still contained real coughs, so the preference signal came from voice/intelligibility rather than the event; rebuilding around **same-prompt contrasts that isolate the target event** and filtering preferred samples for intelligibility/speaker consistency/artifacts fixed it.

**Flow-GRPO:** applies group-relative policy optimization to the flow model by substituting the missing action log-probabilities with the flow-fit / relative-loss surrogate, keeping the group structure for variance reduction.

**Significance:** This is one of the first concrete recipes for bringing DPO/GRPO-style preference and group RL to *flow*-based (diffusion-like) generative models where the likelihood is not directly available — a relevant technique for any voice/[[entities/vibevoice|TTS]] stack built on flow matching rather than autoregressive token sampling. It also echoes Decagon's broader post-training focus on cutting tail failures in production voice rather than chasing average-case quality.

Source: [Teaching flow-matching text-to-speech models with RL — Decagon Blog](https://decagon.ai/blog/teaching-flow-matching-tts-with-rl) (Aug 2026)

## Scaling Real-Time TTS Inference — M* Streaming Architecture (Aug 2026)

Decagon published "Scaling real-time text-to-speech inference," detailing its **streaming TTS serving architecture built on the M* inference framework** (modular scheduling, batching, caching, and streaming primitives). The headline result: first audio in **under 30 ms — ~3× faster than the earlier interleaved baseline (~95 ms)** — at **~10× the audio throughput** of the interleaved approach.

**The problem**: streaming TTS isn't a single transformer forward pass. Each request processes variable-length text + reference audio, generates latent audio patches through **autoregressive + flow-matching** stages (diffusion-autoregressive architecture), and decodes them into waveform chunks. The naive implementation is one sequential Python loop (prompt → latent patch → decode → stream → repeat), which leaves parallelism on the table.

**Stage decomposition**: split the loop into three independently-scheduled stages (AR generation, flow-matching fill, causal waveform decoding) so the scheduler can overlap requests at different generation positions — one request on its 4th patch while another is on its 1st. A single GPU batch then contains whichever requests are ready for each stage (e.g. at concurrency 8, the AR step averaged 3.81 requests/batch vs 7.39 for decoding).

**Key techniques**:
- **Packed prefill** — concatenate only useful positions across requests (sequence metadata + endpoint tracking keeps them separate) so the GPU sees one batch without padded positions.
- **Paged KV caching** — replace fixed batch-one buffers with M*'s reusable GPU cache pages, adapting the model's attention path and cache layout per request lifecycle.
- **Batched decoding with per-request history** — decode ready latents together without mixing context across requests.
- **CUDA Graphs** — capture common generation/decode/prefill shapes for replay; prefill graphing drove the biggest TTFA gain since every request passes through it first. Unmatched shapes fall back to the eager packed path.

**Findings**: interleaving improves *fairness*, not capacity (throughput stays flat as concurrency rises). The native M* implementation outperforms vLLM-Omni on request/audio throughput scaling and TTFA. Full-path batching reaches ~10× the interleaved baseline at 8 concurrent requests. Production tradeoffs remain: graph-shape warmup vs hot performance, and memory vs padding.

[[concepts/inference]] | [[entities/vibevoice]] | [[concepts/ai-agents]]

Source: [Scaling real-time text-to-speech inference — Decagon Blog](https://decagon.ai/blog/scaling-real-time-tts-inference) (Aug 2026)

## Decagon Assist — AI Copilot for Human Representatives (Aug 2026)

Decagon launched **Decagon Assist**, a human-facing AI copilot for the customer support reps who handle escalated cases that the automated agents could not resolve end-to-end. The product targets the exact gap in the "human-in-the-loop" support model: when a case is escalated, the representative is left piecing together context from transcripts, juggling a CRM + knowledge base + 2-3 internal tools, then drafting the reply from scratch.

**Core capabilities:**
- **Summary**: injects context from the preceding Decagon-agent conversation into the rep's view, so they start caught up rather than re-deriving state mid-call.
- **Next-step actions**: consolidates the steps scattered across CRM/knowledge-base/internal systems into a single console; recognizes known workflow matches and reduces the next step to a single click; drafts a reply grounded in the org's brand guidelines.
- **Ask AI**: free-form query interface over the org's knowledge base for edge-case questions that fall outside any defined workflow — backed by enterprise security policies including zero data retention.
- **Cross-channel + cross-CRM**: activates inside Salesforce, Zendesk, and Front; adds live transcription + next-step guidance on voice, real-time translation on chat.
- **Shared knowledge base**: one knowledge base powers both the Decagon agent and the human-assist layer, plus taps into the internal-only knowledge bases reps already rely on — no duplicate content to keep in sync.
- **Analytics hub**: adoption + outcome visibility by team / rep / workflow (CSAT, latency, which next-step actions fire, where adoption stalls), aligned with the platform's automated-side analytics so CX leaders see the full end-to-end picture.

**Significance**: Decagon Assist extends Decagon's "concierge experience" standard from the AI-agent side of a support conversation to the human side — the company's explicit argument is that the quality bar shouldn't drop the moment a case escalates to a human. It also positions Decagon against the "AI replaces the rep" framing: the human rep becomes an extension of the same AI layer that resolves the automated cases, with a shared knowledge base and shared analytics rather than a parallel tool stack.

Source: [Introducing Decagon Assist — Decagon Blog](https://decagon.ai/blog/decagon-assist) (Sambhav Jain, PM, Aug 19, 2026)

## Personal Agent Gateway — detecting agents on the other end of the line (November 2026)

Decagon published (Thomas Moreno, Senior Agent Product Manager, 2026-11-10) how it detects *inbound* AI agents — the personal agents now calling and messaging support teams to book, cancel, price-match and negotiate on a customer's behalf. The premise inverts the usual security posture: existing tooling "treats every automated caller as a threat, overlooking agents that are often acting for real customers who need service."

**Voice: why off-the-shelf deepfake detectors failed.** Tested commercial detectors performed "little better than chance" on phone-quality audio, and some flagged most *real* callers as fakes. Decagon trained its own model on phone audio, using two independent checks: synthetic-voice detection across conversational signals (rather than a single moment, to limit false positives) and trusted-agent recognition against a curated, continuously reviewed library of known personal agents.

| Metric | Decagon voice detector | General-purpose multimodal LLM |
|---|---|---|
| AI voices caught (held-out phone audio) | **95%** | 73% |
| Verdict latency | ~30x faster | baseline |
| Precision | >99% | — |

Sensitivity is tunable from flagging 1-in-100 real callers to 1-in-2,500, letting each business price its own false-positive tolerance.

**Chat: behavior betrays agents, text does not.** Agents write naturally enough that text alone is a poor signal; *how they use the chat box* is the tell — text appearing without keystrokes, perfectly regular reply delays, inhuman typing speeds, pointer movements no human hand produces. Combined with a few language cues into a single probability score: **99% precision, 85% recall**. Crossing a threshold triggers a business-chosen response — record, end the chat, or simply ask "Are you an AI assistant acting on someone's behalf?", which "legitimate agents generally answer honestly."

**Detection is an arms race, already observed.** Within weeks of launch Decagon watched one agent change how it typed, degrading a signal its detector relied on. Hence continued retraining on new production signals, and a strategic hedge: partnerships with personal-agent providers, so that "a well-intentioned agent that identifies itself through the personal agent channel never needs to be caught."

**From recognition to service.** The Personal Agent Gateway pairs detection with a dedicated channel where businesses define which workflows agents may use, when to escalate to a human, and how to verify what the customer actually authorized. Decagon's forward claim: "before long, a meaningful share of support conversations will have AI on both sides."

**Analytical note**: this is the mirror image of Decagon's own outbound-agent identity problem, and the clearest vendor articulation so far of agent-to-agent traffic as a first-class CX surface rather than an abuse category. The self-identification channel is the load-bearing piece — its reliability depends on provider cooperation, which no cryptographic guarantee underwrites. See [[concepts/agent-identity-and-reputation]].

**Source:** [[raw/articles/2026-11-11_decagon_how-we-taught-our-agents-to-recognize-other-agents]]

## Alto — the conversational half of the duplex voice agent (November 2026)

Decagon Labs released **Alto** (Quique Lores, PM; Dante Everart, Speech AI Researcher; Nov 11, 2026), the fast model that powers the *conversational layer* of the Voice 3 duplex architecture announced at Decagon Dialogues. Chord (see above) shapes how agents **sound**; Alto decides **when to speak and what to say** — answer immediately, wait for confirmation, or keep the conversation moving while the reasoning model works.

**The duplex tradeoff made concrete.** A cascade pipeline does transcribe → reason → speak per turn; a duplex agent runs two models in parallel — a small fast conversational model and a larger reasoning model. Duplex makes calls feel human, but creates a decision every turn: answer now (fast, but small models err — e.g. telling a caller a reservation was changed before it was) or defer (safe, but breaks flow). Alto's core skill is *judgment*: it tracks what the caller said and what the rest of the agent is doing, keeps the conversation alive during a lookup (asking for the next needed field rather than saying "Got it, one moment"), and grounds every response in a **shared record of the call**, waiting for confirmation before claiming an action completed.

**Results**: ~**700 ms** average response time with no generic filler; **+5+ percentage points resolution** on live customer calls with no other agent-logic changes — on top of Chord's independent up-to-7-point lift.

**Training recipe** (same pattern as Chord: one job, one model):
- Start from a **small open-weight base** to preserve latency.
- **Fine-tune on simulated calls** informed by production traffic.
- **RL**: at each conversational point the model generates several candidate responses; each is scored first on the **answer-vs-wait decision**, then on whether the wording follows business policy and reflects only confirmed information.
- **Hard-example mining**: because the model already handled most situations, training data focused on cases where the correct decision was ambiguous, varying policies and tools across *simulated businesses* so it learns transferable judgment rather than one company's script.
- **Gating**: tested across **90M+ simulated calls**, then ran in **shadow mode** against live production traffic before speaking to any caller.

**Why it matters**: the answer/wait decision is the reliability-critical primitive for agentic voice — an LLM that asserts unconfirmed state is a trust failure, not a latency issue. Alto is the clearest vendor articulation of that decision as a separately trained, RL-scored policy rather than a prompt. Deutsche Telekom's Niedworok provides the customer framing: callers trained to speak in fragments at IVRs start talking naturally because "the voice sounds like it's actually listening." Related: [[entities/elevenlabs]] (speech-layer competitor), [[concepts/speech-audio-asr-tts-voice]], [[concepts/reward-hacking-research-agents]].

**Source:** [[raw/articles/2026-11-12_decagon_introducing-alto]]

## Arcus: in-house 500B+ RL post-trained orchestration model + adherence-bench (Dec 3, 2026)

Decagon Labs released **Arcus**, an in-house post-trained orchestration model that executes business procedures (Agent Operating Procedures / AOPs) as reliably as GPT-6.2 Sol and Claude Opus 5.5 at high effort while responding 2-3x faster. Arcus interprets AOPs, selects tools, and determines the agent's next action or reply across chat, email, and voice — and in-house models now carry the majority of Decagon agents' model traffic.

**adherence-bench** — a public benchmark released alongside the model (adherencebench.com): 100 tasks across five synthetic companies absent from the training environments, graded step-by-step against task-specific rubrics. In a shared minimal harness Arcus passes **75.6%** of tasks (product post: 76%) vs **GPT-6.2 Sol 74%** and **Claude Opus 5.5 69%**, median response time **1.5 s** (~half Sol's estimated latency, one-third Opus's) before in-house harness/inference optimizations.

**Training recipe** (the methodological payload):
- Base: a pretrained language model of **>500B parameters**, all weights updated.
- **Multi-turn RL in simulated customer environments** with rewards for **policy adherence, groundedness, and reasoning efficiency**, followed by **on-policy self-distillation (OPSD)** for targeted behavioral corrections.
- **Group-based RL** with 8 rollouts/group; follows **Dr.GRPO** (center rewards within group, no division by group std-dev — std normalization amplifies judge-noise differences on near-never/near-always-solved tasks) and **DAPO** (no per-rollout length normalization, since episode lengths vary widely).
- **Reward = deterministic execution-evidence checks + LLM-evaluated rubric assertions** (groundedness/meaning); reasoning efficiency optimized alongside adherence.
- **Credit assignment**: episode-level advantage + turn-level adjustments for local failures (rubric grades whole conversation but many failures are local).
- **Environments**: synthetic companies with coherent AOPs/tools/knowledge/business rules + **stateful tool worlds** (actions mutate state observed by later calls) + **user-simulation personas** (separate LM plays a non-cooperative, gradually-disclosing customer); training scenarios derived from clustered observed production failure modes (e.g. acting on stale info after a correction, retrying without confirming success).

**Why it matters**: the clearest vendor case that a domain-specialized in-house RL post-train can beat frontier models on a *held-out, step-graded reliability* benchmark while halving latency — Decagon controls which behaviors are reinforced, building targeted environments for newly-discovered production failures instead of prompt-level workarounds. Compliance-critical: skipping one AOP step is a violation; a few seconds of silence is a hang-up. Customer framing: Emily Russell (Director of Support, Tremendous) on AOPs enforcing recipient-support rules exactly across channels.

Related: [[entities/openai]] (GPT-6.2 Sol baseline), [[concepts/reward-hacking-research-agents]] (LLM-judge/rubric reward noise), [[concepts/evaluation/agent-evaluation-methodology]].

**Sources:** [[raw/articles/2026-12-04_decagon_arcus-and-adherence-bench]], [[raw/articles/2026-12-04_decagon_how-we-built-arcus]]

## How adherence-bench was built (Dec 11, 2026)

The methodology post behind [[entities/decagon]]'s benchmark (tasks, harness and grading code **open source**) makes the case that outcome scoring is insufficient for customer-facing agents: "A refund can be for the right amount and still be wrong if the agent issued it before getting consent." adherence-bench grades **the decisions that got the agent there**, balancing platform rules, company policies and the customer's request.

**Environment**: 100 tasks across five synthetic companies with rules split between policies and tools acting on a **persistent world state**. Each rollout starts from a fresh in-memory copy of the company, isolated from other rollouts, with changes persisting across the conversation — so a lookup after a cancellation shows the order cancelled and a misdirected refund stays issued. Tools can enforce multi-step procedures themselves (a change may require a preview before commit). Every task in a company shares the same world; the task sets only the customer identity and the current date, keeping time-based rules deterministic.

**Failure-mining loop** (how the hard 100 were found): candidate failure modes came from Decagon's production traces and from open-ended exploration by a swarm of agents. A variant was kept only if the scenario was realistic, the task solvable (replaying correct tool calls and replies passed the rubric), *and* a frontier model failed repeatedly **for the intended reason** with every needed fact in a tool result and every rule in an openable policy. ~**1 in 18 variants survived**. Starting from 255 candidates (200 synthetic + 55 mined), human + agentic review narrowed to ~120 and then to the final 100, with Decagon AI tutors (who review real support conversations for adherence) comparing passing and failing runs side by side, flagging contrived scenarios and splitting bundled criteria. Review tooling was purpose-built: one web app per review round showing conversations, tool calls, policies and rubric side by side; a nightly automation sampled tasks, compared conversations against their grades and opened fixes with reruns, each reviewed before merge — most common fix: adding a policy requirement the rubric had missed.

**User simulator** (the fidelity/realism trade-off, made explicit): citing research that replaced simulated users with humans on τ-bench and found simulated users "excessively cooperative, stylistically uniform, and lack realistic frustration or ambiguity", Decagon prioritized **fidelity over realism** because the benchmark grades procedure adherence. Five multi-turn simulator designs across five models (**3,978 episodes**) plus a single-turn control: τ-Knowledge-style **conditional prompts** led on full-episode adherence (**71%**) and correct enactment of triggered behaviors (**89%**), with GPT-6.1 Sol and GLM-5.3 at ~75% average user adherence. Follow-up on 20 harder tasks chose **GPT-6.1 Sol at low effort** with τ-Knowledge conditional prompting; a 180-trajectory ablation removed the customer's tools with no change in adherence, so the simplest no-customer-tools setup shipped. The customer runs **outside** the container (no access to the brief or the company environment) and has no tools.

**Grading**: human-verified **task-specific rubrics** (JSON: each criterion = a condition that says when it applies + a requirement) over the full trajectory, chosen over deterministic verification (branching conversations with a simulated user) and over a single dataset-level rubric (too much annotator variance, unstable repeated judgments). A trial passes when **no criterion fails**; a criterion whose triggering situation never arose is not graded — which is what keeps scoring fair when the simulated customer goes off-brief. Judge self-agreement: regrading the same conversations five times, a single grade matched the majority verdict **97%** of the time — one reason every score is reported over five trials per task.

**Results framing**: 17 models on the default harness across reasoning-effort settings (**65 runs**, each 100 tasks x 5 = 500 trials), mean pass rate over scored trials per Artificial Analysis's τ³-Banking convention. Cost per task spans **$0.002-$1.26**. Effort scaling differs sharply by model: Gemini 4 Hydrogen **43.6% low → 89.6% xhigh**, while GPT-6.2 Sol moves 64.2% → 75.6% across its full range; the last step is usually the priciest (Claude Fable 5.2 +4.2 pts xhigh→max for ~3x cost; Gemini 4 Carbon 86.8% at medium vs 86.4% at high — effort already saturated). Median response times 1.3-22.7 s, and **every run above 80% has a median ≥4.6 s** — a published speed/quality frontier on this task family. Arcus: 75.6% at ~$0.0107/task, 2.0 pts over GPT-6.2 Sol and 6.8 over Claude Opus 5.5 (both high effort) at ~a quarter of Sol's estimated cost, median 1.55 s (~45% below Sol, ~65% below Opus).

**Why it matters**: the reusable pieces are vendor-neutral — failure-mining with the 1-in-18 acceptance rate, fidelity-over-realism simulator selection with measured adherence, condition-scoped rubric criteria, and the 97% judge self-agreement check. Together they answer the standard objection to LLM-judged trajectory benchmarks ("is the judge stable, and is the simulated customer honest about its own failures?"). Related: [[concepts/evaluation/agent-evaluation-methodology]], [[concepts/reward-hacking-research-agents]], [[concepts/voice-agent-evaluation]], [[concepts/ai-benchmarks/tau-bench]].

**Source:** [[raw/articles/2026-12-12_decagon_how-we-built-adherence-bench]]

## Related

- [[entities/jesse-zhang]] — Co-founder & CEO
- [[entities/palantir]] — Origin of the FDE model; co-founder Ashwin Sreenivas is ex-Palantir
- [[concepts/forward-deployed-engineering]] — The FDE paradigm Decagon explicitly challenges
- [[entities/modal-labs]] — infrastructure partner for real-time voice AI deployment
- [[entities/openai]] — uses GPT-family models alongside proprietary fine-tuned models
- [[entities/glean]] — fellow enterprise AI platform, focused on search vs. customer support
