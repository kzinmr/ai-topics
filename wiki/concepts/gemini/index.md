---
title: "Google Gemini"
type: concept
created: 2026-04-19
updated: 2026-11-19
tags:
  - concept
  - google
  - model
  - multimodal
  - model-card
aliases: ["gemini", "google gemini", "gemini 3", "gemini pro"]
related:
  - concepts/frontier-models-2026-04
  - concepts/local-llm/model-distillation
  - concepts/inference-speed-development
  - concepts/gemini/gemini-robotics-2
  - concepts/gemini/gemini-4-carbon
  - entities/semianalysis
sources:
  - raw/articles/2026-10-28_gemini-4-carbon.md
  - raw/articles/2026-06-10_deepmind-model-cards-page.md
  - raw/newsletters/2026-08-01-ainews-not-much-happened-today.md
  - raw/newsletters/2026-07-31-deepseek-answered-openai-s-price-cut-overnight.md
  - raw/newsletters/2026-08-02-deepseek-s-flash-sale-google-s-gemini-finds-its-feet-and-music-copyright-bites-b.md
  - raw/newsletters/2026-08-07-gemini-is-cooked-but-gcp-is-cooking.md
  - raw/articles/simonwillison.net--2026-aug-13-llm-gemini--83c78bb6.md
  - https://deepmind.google/models/model-cards/
---

# Google Gemini

**Gemini** is Google DeepMind's family of multimodal AI models, spanning text, images, video, audio, and code. Originally announced in December 2023, Gemini has evolved through multiple generations to become one of the frontier model families alongside GPT and Claude.

> *"AI has evolved from simply reading text and images to reading the room."* — **Sundar Pichai, CEO, Google & Alphabet**

## Recent Updates — Gemini Drops (July 2026)

In late July 2026, Google's **"Gemini Drops"** update (announced via @GeminiApp) added **Gemini 3.6 Flash** and **Gemini 3.5 Flash-Lite** to the family, alongside a wider Gemini Spark rollout, app integrations, voice support on macOS, and personalized image/avatar features (source: AINews 2026-08-01). Per the Artificial Analysis Intelligence Index v4.1 (Superintel+ chart, 2026-07-31), Gemini 3.6 Flash scores ~**50.1 intelligence index** at ~**$0.50 per task**. Pricing/GA details for the new models are not yet captured in the table below — this is a reference-level note pending a dedicated model page.

## Gemini 4 Carbon (October 28, 2026)

Google DeepMind released **Gemini 4 Carbon**, its strongest model, positioned on **cybersecurity defense and long-horizon agentic work**: #1 on Artificial Analysis Intelligence Index v5.0 (59), SEC-bench Pro 88.2%, ExploitGym 54.8%, CWE-bench 71.0%, WebDev Arena #4 (1768 elo). Shipped at the same introductory price as Argon ($2/$10 per 1M) and gated to vetted cyber defenders via the **Fairwind Program** while Google participates in the U.S. government's voluntary pre-release testing process. Reported alignment metrics include 0.0% Terminal-Bench 4.0 cheating success and 0.0% attack success on Gray Swan's indirect prompt-injection benchmark. See [[concepts/gemini/gemini-4-carbon]].

## Gemini 3.8 Flash & 3.8 Flash Cyber (September 1, 2026)

The September 2026 "Gemini Drops" release added **Gemini 3.8 Flash** (global in the Gemini app + `gemini-flash-latest` preview endpoint; positioned as best-in-class for coding/agentic tasks, 2x faster time-to-first-intelligent-token than Claude Opus 4.7 on LMArena Search), **Gemini 3.8 Flash Cyber** (defensive security variant for vulnerability finding/patching, gated behind Google's Trusted Access Program), and an on-device **Gemini Nano** refresh (~5x faster on Android/Chrome). See the dedicated page: [[concepts/gemini/gemini-3-8-flash|Gemini 3.8 Flash & Flash Cyber]].

## Gemini 3.7 Flash (August 13, 2026)

On August 13, 2026, Google released **Gemini 3.7 Flash**, confirmed via Simon Willison's `llm-gemini` 0.33 plugin release notes (the release notes are the current best public source of model availability). The plugin added support for **gemini-3.7-flash**, **gemini-3.6-flash**, **gemini-3.5-flash-lite**, and two embedding models — **gemini-embedding-2** and **gemini-embedding-001**.

**Model deltas:**
- **`minimal` thinking-effort option removed**: Gemini 3.6 Flash offered a `minimal` thinking effort; 3.7 Flash drops it, leaving high/medium/low (per Willison's pelican SVG test at all three levels).
- **Server-side tools**: `llm -m gemini-3.7-flash -T CodeExecution` enables server-side CodeExecution via LLM 0.32's `-T` interface — the plugin is upgraded for LLM 0.32 compatibility, exposing reasoning traces to stderr.

Positioning: 3.7 Flash lands as a fast-track successor to the July 2026 Gemini 3.6 Flash ([[concepts/gemini/index#Gemini Drops (July 2026)]]), extending the Flash-tier lineup alongside 3.5 Flash-Lite. Pricing/GA details and benchmark scores not yet public as of 2026-08-14 — reference-level note pending a dedicated [[concepts/gemini/gemini-3-7-flash]] page.

## Gemini Robotics 2 (August 2026)

In August 2026, Google DeepMind released **Gemini Robotics 2**, a family of three models (Gemini Robotics 2 / Gemini Robotics ER 2 / on-device variant) for **whole-body robot control** — including full humanoid control demonstrated on Apptronik Apollo 2. Multi-finger task success ranges 32–92%, new-robot adaptation needs fewer than 200 examples, and the ER 2 variant plans tasks requiring hundreds of decisions over minutes. See the dedicated page: [[concepts/gemini/gemini-robotics-2|Gemini Robotics 2]].

## Frontier Models (June 2026)

| Model | In $/1M | Out $/1M | Cache Read | Ctx | GA Date | Source |
|-------|---------|----------|------------|-----|---------|--------|
| **Gemini 3.5 Flash** | $1.50 | $9.00 | $0.15 | 1M | May 2026 | [[concepts/gemini/gemini-3-5-flash]] |
| **Gemini 3.1 Pro** | $2.50 | $10.00 | $0.25 | 1M | Apr 2026 | |
| **Gemini 3.1 Flash** | ~$0.30 | ~$2.50 | ~$0.03 | 1M | Apr 2026 | |
| **Gemini 3.1 Flash-Lite** | ~$0.10 | ~$0.40 | ~$0.01 | 1M | May 2026 | [[concepts/gemini/gemini-3-1-flash-lite]] |

> Cache: 90% discount on reads via Context Caching API. No cache write premium.

### Legacy Models

| Model | In $/1M | Out $/1M | Cache Read | Ctx | Notes |
|-------|---------|----------|------------|-----|-------|
| Gemini 2.5 Pro | $1.25 | $10.00 | $0.125 | 1M+ | $2.50 >200K |
| Gemini 2.5 Flash | $0.30 | $2.50 | $0.03 | 1M | |
| Gemini 2.5 Flash Lite | $0.10 | $0.40 | $0.01 | 1M | |
| Gemini 2.0 Pro | $0.10 | $0.40 | $0.025 | 2M | |
| Gemini 1.5 Pro | $1.25 | $5.00 | $0.3125 | 2M | |
| Gemini 1.5 Flash | $0.075 | $0.30 | $0.01875 | 128K | |

## Gemini 3 (November 2025)

Announced by Sundar Pichai, Demis Hassabis, and Koray Kavukcuoglu, Gemini 3 represents the most significant iteration to date.

### Benchmark Performance

| Category | Metric | Score |
|----------|--------|-------|
| **Overall Reasoning** | LMArena Leaderboard | **1501 Elo** (tops leaderboard) |
| **Scientific/Math** | Humanity's Last Exam (HLE) | 37.5% (no tools) |
| | GPQA Diamond | 91.9% |
| | MathArena Apex | **23.4%** (new SOTA) |
| **Multimodal** | MMMU-Pro | 81% |
| | Video-MMMU | 87.6% |
| | SimpleQA Verified | 72.1% |
| **Coding/Agentic** | WebDev Arena | 1487 Elo |
| | Terminal-Bench 2.0 | 54.2% |
| | SWE-bench Verified | 76.2% |
| **Long-Horizon Planning** | Vending-Bench 2 | **Tops leaderboard** (1-year simulated operation) |

### Core Capabilities

1. **1M-token context window** with native multimodal processing (text, images, video, audio, code)
2. **Reduced prompting needed** — improved context and intent understanding
3. **Concise, direct responses** — "telling you what you need to hear, not just what you want to hear"
4. **Zero-shot code generation** — rich, interactive web UIs from complex prompts

### Gemini 3 Deep Think

Enhanced reasoning mode for highly complex, novel challenges:

| Metric | Standard Gemini 3 | Deep Think |
|--------|-------------------|------------|
| HLE (no tools) | 37.5% | **41.0%** |
| GPQA Diamond | 91.9% | **93.8%** |
| ARC-AGI-2 | — | **45.1%** (with code execution) |

Availability: Rolling out to Google AI Ultra subscribers after extended safety evaluations.

### Safety Improvements

- Most secure Gemini model to date
- Reduced sycophancy
- Increased prompt injection resistance
- Enhanced protection against cyberattack misuse
- Evaluated via Google's Frontier Safety Framework + independent assessments (UK AISI, Apollo, Vaultis, Dreadnode)

## Gemini 3.1 Flash TTS (Apr 2026)

Google's latest text-to-speech model, delivering improved controllability, expressivity, and quality for AI-speech applications.

### Features

- **Improved controllability**: More granular control over speech generation parameters
- **Enhanced expressivity**: Better emotional range and natural prosody
- **Higher quality**: Improved audio fidelity over previous TTS models
- **Developer-friendly**: Designed for integration into next-generation AI speech applications

### Availability

Starting April 2026, 3.1 Flash TTS is available for developers, enterprises, and everyday users to build AI-speech applications. Part of Google's broader Gemini 3.1 family release.

#
### Gemini App — macOS (May 2026)

Google expanded the Gemini App beyond mobile to **native macOS** (macOS 15+), available at gemini.google/mac. Key features:
- **Option + Space shortcut**: Access Gemini without switching windows
- **Screen sharing**: Share anything on screen with Gemini for context-specific help
- **Local file access**: Gemini can analyze local files directly
- **Image and video generation**: Generate visuals without losing workflow focus
- **Free for macOS 15+ users**

This positions Gemini as a desktop AI assistant, competing with Claude's desktop presence and ChatGPT's macOS app.

### Gemini 3.1 Flash TTS

Google released a new text-to-speech model as part of the Gemini ecosystem. The TTS model adds voice capabilities to Gemini-powered applications, enabling natural-sounding speech synthesis for content creation, accessibility, and conversational AI interfaces.

### Google AI Plans with Cloud Storage

Google introduced tiered AI plans with cloud storage integration, allowing users to store and access their AI-generated content across Google's infrastructure. This creates a more cohesive ecosystem where AI outputs are directly linked to persistent storage.

### TPU Infrastructure

- **TPU 8t and TPU 8i**: New TPU generations supporting Gemini model training and inference
- Technical deep dive on TPU architecture improvements for multimodal workloads

## Model Cards (Google DeepMind)

Google DeepMind publishes structured model cards for all Gemini models at [deepmind.google/models/model-cards](https://deepmind.google/models/model-cards/).

### Gemini 2.x Model Cards

| Model | Updated | Model Card |
|-------|---------|------------|
| Gemini 2.5 Pro | 2025-05-14 | [PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini_2_5_Pro_Model_Card.pdf) |
| Gemini 2.5 Flash | 2025-06-20 | [PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2.5-Flash-Model-Card.pdf) |
| Gemini 2.5 Flash Lite | 2025-06-27 | [PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2.5-Flash-Lite-Model-Card.pdf) |
| Gemini 2.0 Flash | 2025-02-05 | [PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2.0-Flash-Model-Card.pdf) |
| Gemini 2.0 Flash-Lite | 2025-02-05 | [PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2.0-Flash-Lite-Model-Card.pdf) |
| Gemini 2.0 Pro | 2025-03-28 | [PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2.0-Pro-Model-Card.pdf) (experimental only) |
| Gemini 1.5 Pro | 2025-05-14 | [PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini_1_5_Pro_Model_Card.pdf) |
| Gemini 1.5 Flash | 2025-05-14 | [PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini_1_5_Flash_Model_Card.pdf) |
| Gemini Robotics On-Device | 2025-07-01 | [PDF](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-On-Device-Model-Card.pdf) |

> **Note**: As of 2026-06-10, most Gemini 2.x model card PDFs return NoSuchKey from the GCS bucket. Only the Gemini Robotics On-Device card (412KB) is confirmed accessible. Model cards were previously hosted on modelcards.withgoogle.com.

See also: [[concepts/security-and-governance/model-cards-system-cards]] for analysis framework on reading model cards.

## Image Generation

Google's Gemini models power image generation through multiple channels:

- **Nano Banana 2 (NB2)** via Google AI Studio — The primary image generation product
  - Resolution: 512px through 4K
  - Aspect ratios: 1:1, 16:9, 9:16, 3:4, 4:5, 4:1, etc.
  - Speed: 20–25 seconds per generation
  - Weaker iteration control (natural language only)
  - Higher hallucination rate in complex layouts

- **Gemini App** — Mobile image generation path
  - Loses aspect-ratio control compared to AI Studio
  - Adds watermark in bottom-right corner

## Gemini Omni (World Model)

Released at Google I/O 2026. A natively multimodal generative model that combines Gemini's reasoning with creative video generation.

**Key capabilities:**
- **Multi-turn video editing** via natural language conversation
- **Physics-grounded generation**: improved intuitive physics (gravity, fluid dynamics, kinetic energy)
- **Reference-based creation**: synchronize text, image, video, and audio inputs into cohesive clips
- **Digital Avatars**: create videos with your own voice and face
- **SynthID watermark**: imperceptible digital watermark on all generated videos

**Availability:**
- **Gemini Omni Flash** — Rolling out to Google AI Plus/Pro/Ultra subscribers globally (Gemini app, Google Flow)
- YouTube Shorts & YouTube Create App — No cost
- Developer & enterprise APIs — Coming weeks

See also: [[entities/nvidia-sana-wm]] (competing open-source world model)

## Daily Brief

Personalized morning digest agent. Opt-in. Works across connected apps (Gmail, Calendar) in background. Gathers urgent emails, upcoming events, follow-ups into skimmable briefing. Prioritizes based on user goals. Learnable via thumbs up/down.

## Martin Alderson's Critique: What's Going On With Gemini? (May 2026)

In "What's going on with Gemini?" (May 30, 2026), developer and analyst **[[entities/martin-alderson|Martin Alderson]]** provides a sharp assessment of Google's AI strategy:

### The TPU Advantage

The most significant development is that Gemini 3.5 Flash appears to **run on a single TPU 8i card** (Google's latest custom inference hardware). This is Google's **structural moat**: it's the only frontier lab that designs its own AI silicon.

> "While other labs certainly optimize their models to the hardware, and also no doubt have a lot of say in driving the Nvidia/AMD roadmaps to their specifications, the model teams and hardware teams in Google almost certainly collaborate to a far greater level than the other labs."

This deep integration matters for **inference efficiency** — the key driver of actual unit economics in AI. Google DeepMind research can flow directly into the hardware roadmap without external negotiations, giving Google an outsized advantage in cost-per-inference.

### The Pricing Problem

Gemini 3.5 Flash at **$9/MTok output** is confusing from a market perspective:
- **3× more expensive** than previous Flash releases
- Vastly more expensive than best-in-class Chinese models (GLM 5.1, Qwen 3.7)
- If you want best-in-class intelligence, you pay extra for Opus/GPT-5.5
- If you want cheap but capable, Chinese models fit the bill (self-hostable via OpenRouter)

**Alderson's hypothesis**: The model isn't designed for external use in the same way OpenAI/Anthropic models are. It's **priced and tuned for Google's own gigantic internal token consumption** (AI Mode, Gmail, etc.). The actual serving cost Google pays is "almost certainly a fraction of the external facing price."

### The Coding Agent Confusion

Google's biggest weakness: **a smorgasbord of competing coding tools**:
- Antigravity
- Jules
- Gemini Code Assist
- Gemini CLI (being discontinued, folded into Antigravity)
- AI Studio
- Android Studio agentic tools

Meanwhile, Anthropic has **Claude Code** and OpenAI has **Codex** — clean, focused products. Alderson "very rarely comes across any developer using Google-based SWE tooling." This creates a **data flywheel disadvantage**: Claude Code and Codex generate detailed telemetry and training data to improve models. Without a coherent agent strategy, Google misses this feedback loop.

> "Because Google has such bespoke internal software development workflows, their isolation from what 'the rest of the industry' does in software is so large it's perhaps hard for them to really reason about agentic tooling for the rest of the industry."

### Alderson's Verdict

Google is playing a **genuinely different game** to OpenAI and Anthropic. Gemini 3.5 Flash only looks strange if you assume it's competing in the same race. With TPU advantage, research depth, and internal scale, Google could be "very hard to beat" — **if** it sorts out the agent-facing surface.

## Benchmaxxing & Instruction-Following Criticism (2026)

Gemini models have faced persistent community criticism for **high benchmark scores coupled with poor real-world instruction following** — a pattern the community calls [[concepts/ai-benchmarks/benchmaxxing|benchmaxxing]].

**Florian Brand (@xeophon)** (June 8, 2026):
> "Gemini is an amazing model, the benchmarks don't lie. It's super smart. But it is very stubborn; it isn't good at instruction following and does things its way. That's why people say it's benchmaxxed."

The core tension: Gemini scores well on standardized [[concepts/ai-benchmarks/ifeval|IFEval]] and other benchmarks, but in practice users report that it frequently:
- Ignores format or structure requests
- Adds unsolicited content or takes its own approach
- Struggles with multi-step agentic tasks requiring precise instruction compliance
- Underperforms on tool use compared to benchmark expectations

## SemiAnalysis Institutional Bear Thesis (August 2026)

In "Gemini is Cooked but GCP is Cooking" (August 6-7, 2026), [[entities/semianalysis|SemiAnalysis]] published an institutional investor bear thesis on Gemini, arguing **DeepMind is "no longer a frontier lab"** while Google Cloud thrives. Key claims:

- **Gemini 3.5 Pro silently canceled**: Google "silently canceled Gemini 3.5 Pro" and is "coping by hyping up Gemini 4 instead," releasing **Gemini 3.6 Flash** as a bridge model
- **Model ranking**: Gemini "is currently in 8th or 9th place" in frontier model rankings
- **API token growth deceleration**: Gemini first-party API token growth slowed from **60% (1Q26) to 38% (2Q26)**
- **Gemini ARR**: ~**$12B** in 2Q26
- **GCP growth**: **82%** year-over-year, the bright spot of the thesis
- **TPU economics**: ~**$35B revenue per gigawatt** of TPU capacity
- **Anthropic direct TPU purchases**: **more than 20% of total TPU shipments from 3Q26 to 4Q27 are being sold directly to Anthropic** — externalizing Google's hardware moat
- **Internal politics**: **Thomas Kurian** (Google Cloud CEO) has "won" the internal political battle, prioritizing GCP monetization over frontier model supremacy

The thesis distinguishes the *model business* (bearish: canceled 3.5 Pro, slowing token growth, mid-pack rankings) from the *infrastructure business* (bullish: 82% GCP growth, TPU monetization via Anthropic). This contrasts sharply with [[entities/martin-alderson|Martin Alderson]]'s May 2026 "TPU Advantage" thesis above — where Gemini's model-specific silicon was seen as a structural moat, SemiAnalysis frames TPU sales to Anthropic as *cannibalizing* that moat while boosting GCP revenue. SemiAnalysis's analysis draws on its proprietary Tokenomics Model. (Source: SemiAnalysis newsletter, 2026-08-07)

## Competition with OpenAI

Gemini-powered image generation (NB2) competes directly with OpenAI's GPT Image 2 (ChatGPT Images 2.0):

| Dimension | Gemini/NB2 (Google) | GPT Image 2 (OpenAI) |
|-----------|--------------------|---------------------|
| Speed | 20–25s (faster) | 40–60s (slower) |
| Resolution | 512px–4K (flexible) | Not documented |
| Aesthetic | "Cartoonist" default | Professional, clean |
| Iteration | Natural language only | Select lasso + aspect ratio |
| Hallucinations | Higher | Significantly lower |


## Gemini 4 Neon (November 18, 2026)

Google DeepMind released **Gemini 4 Neon**, the fast price-efficient Gemini 4 tier: #3 on the Artificial Analysis Intelligence Index (61), #2 on Vals (70.9%), #1 on Legal Research Bench / Tax Agent Bench / AutomationBench / Vending-Bench 2, #2 on Arena Agent Arena (1336). Priced $3/$15 per 1M (cached input $0.15, 95% off) with a 1M-token context. Third-party leaderboard modeling (micjm) projects Elo ~1,066 vs Opus 5.5's 1,078, driven by 127 tok/s on OpenRouter (vs Carbon's 46). HN reception flagged naming confusion and Antigravity entitlement friction. See [[concepts/gemini/gemini-4-neon]].

## Gemini 4 Live / Gemini 4 Live Translate (December 2, 2026)

Real-time audio generation: 0.39 s time-to-first-audio (>3x faster than Gemini 3.8 Live), Tau Voice v2 79.6% (from 65.1%), adjustable thinking levels, 2,000+ preset voices, custom voice replication (Tier 3, consent-verified), proactive video (speaks up on scene changes; OmniInteract/ProactiveVideoQA leads claimed), and <2 s live-translation start across 70+ languages. Rolling out in Gemini app, Search Live, Translate, Meet, Antigravity voice mode, AI Studio/Live API, and Dec-10 intelligent eyewear. See [[concepts/gemini/gemini-4-live]].

## Gemini Titanium (December 16, 2026)

Google's **frontier cybersecurity model** for cyber defense, gated behind the new **Fairwind Beacon** tier (vetted critical-infrastructure operators, allied governments, authorized red-team/security researchers). Seven foundational capabilities: vulnerability discovery (SEC-bench Pro 92.2% pass@1), exploitation (ExploitBench PLUS 63.5% Chrome ACEs / 100% V8), pentesting (+14.6pp over Neon), patching (CWE-Bench v2 SOTA), reverse engineering (SRE-Bench 99.2%), enterprise SecOps (PostExploitBench leader, 40% fewer tool calls than Neon), and AI red teaming (65.3% prompt-injection ASR / 58.4% cyber jailbreak ASR). Prompt-injection resistance: 0.0% ASR on Gray Swan v1.0, 0.3% ASR@15 on v2.0 (7x better than Neon). Partner evals (Chrome/CodeMender, Wiz Red Agent, Mandiant, Google SecOps) + a 48h researcher program yielding >100 zero-days — all lab/partner-reported (medium confidence). See [[concepts/gemini/gemini-titanium]].

## Related

- [[concepts/gemini/gemini-titanium]] — frontier cyber-defense model (Fairwind Beacon tier)
- [[concepts/gemini/gemini-3-5-flash]] — Gemini 3.5 Flash detailed model page
- [[concepts/gemini/gemini-spark]] — Gemini Spark (24/7 AI agent)
- [[concepts/gemini/gemini-enterprise-agent-platform]] — Gemini Enterprise Agent Platform
- [[concepts/gemini/gemini-cli]] — Gemini CLI (deprecated)
- [[concepts/gemini/gemini-managed-agents]] — Gemini Managed Agents API
- [[concepts/gemini/gemini-3-1-flash-lite]] — Gemini 3.1 Flash-Lite
- [[concepts/gemini/gemini-3-2-flash]] — Gemini 3.2 Flash (leaked)
- [[concepts/gemma-family]] — Gemma open model family (derived from Gemini)
- [[entities/deepmind]] — Developer organization
- [[entities/google-antigravity]] — Agent-first development platform
- [[concepts/security-and-governance/model-cards-system-cards]] — Model card analysis framework

## See Also

- [[entities/_index]]
