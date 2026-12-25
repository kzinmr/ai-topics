---
title: "ElevenLabs"
type: entity
created: 2026-05-08
updated: 2026-12-15
tags:
  - company
  - voice-ai
  - ai-agents
aliases: ["11labs", "Eleven Labs"]
sources:
  - https://elevenlabs.io
  - raw/articles/2026-08-18_elevenlabs_elevenlabs-mcp-in-claude.md
  - raw/articles/2026-11-11_elevenlabs_scribe-v3.md
  - raw/articles/2026-08-11_elevenlabs_webinar-recap-how-admiral-handles-insurance-calls-with-ai-agents.md
  - raw/articles/2026-08-11_elevenlabs_deutsche-telekom.md
  - raw/articles/2026-08-11_elevenlabs_finch.md
  - raw/articles/2026-05-19_elevenlabs_building-elevenagents-with-claude-code.md
  - raw/articles/2026-05-22_elevenlabs_elevenreader-launches-premium-audiobooks.md
  - raw/articles/2026-05-23_elevenlabs_22-million-earned-by-voice-creators-on-elevenlabs.md
  - raw/articles/2026-06-02_elevenlabs_webinar-recap-deploying-agents-across-every-channel.md
  - raw/articles/2026-06-05_elevenlabs_introducing-flows-agent.md
  - raw/articles/2026-06-17_elevenlabs_processing-images-and-documents-in-elevenagents.md
  - raw/articles/2026-06-20_elevenlabs_voice-agent-evaluation-framework-6-pillars-explained.md
  - raw/articles/2026-07-01_elevenlabs_procedures.md
  - raw/articles/2026-07-09_elevenlabs_fyxer.md
  - raw/articles/2026-07-17_elevenlabs_interaction-models.md
  - raw/articles/2026-08-01_elevenlabs_what-is-multilingual-transcription.md
  - raw/articles/2026-07-30_elevenlabs_ai-virtual-receptionist.md
  - raw/articles/2026-07-30_elevenlabs_valiant-finance.md
  - raw/articles/2026-08-08_elevenlabs_how-elevenreader-used-elevenagents.md
  - raw/articles/2026-08-25_elevenlabs_elevenlabs-cli-v1.md
  - raw/articles/2026-06-26_elevenlabs_real-time-speech-to-text-under-200ms.md
  - raw/articles/2026-10-30_elevenlabs_internal-ops-agents.md
  - raw/articles/2026-10-30_elevenlabs_what-is-turn-taking.md
  - raw/articles/2026-11-10_elevenlabs_elevenagents-campaign-manager.md
  - raw/articles/2026-11-17_elevenlabs_kotoba.md
  - raw/articles/2026-11-17_elevenlabs_postnord.md
  - raw/articles/2026-11-17_elevenlabs_autotorino-agents.md
  - raw/articles/2026-11-26_elevenlabs_fixing-front-door-government.md
  - raw/articles/2026-11-28_elevenlabs_what-is-agent-to-agent-communication.md
  - raw/articles/2026-12-07_elevenlabs_introducing-audio-effects.md
  - raw/articles/2026-12-15_elevenlabs_eleven-dubbing-v2-5.md
  - raw/articles/2026-12-15_elevenlabs_new-in-elevenagents-architect.md
  - raw/articles/2026-12-15_elevenlabs_qida.md
  - raw/articles/2026-12-15_elevenlabs_elevenlabs-bengaluru-office-karnataka-mou.md
---

# ElevenLabs

Leading AI voice and speech synthesis company developing natural-sounding text-to-speech, voice cloning, and conversational AI agents. Powers voice experiences for enterprises, creators, and government services worldwide.

| | |
|---|---|
| **Type** | Private (VC-backed) |
| **Founded** | 2022 |
| **Leadership** | Mati Staniszewski (Co-Founder & CEO), Piotr Dąbkowski (Co-Founder & CTO) |
| **Key Products** | ElevenAgents, ElevenCreative, ElevenAPI, Eleven v3 (TTS), Eleven Music, Scribe v2 Realtime, ElevenReader |
| **Website** | [elevenlabs.io](https://elevenlabs.io) |
| **Tech Blog** | [elevenlabs.io/blog](https://elevenlabs.io/blog) |

## Key Facts

### ElevenReader Premium Audiobooks (May 2026)

ElevenLabs launched **200,000 premium audiobooks** in ElevenReader, expanding the AI narration platform from user-generated to professionally produced content. This marks a shift in AI voice's role from tool to content distribution platform.

- Founded in 2022 by Polish childhood friends Mati Staniszewski (ex-Palantir) and Piotr Dąbkowski (ex-Google ML)
- Raised $500M Series D at $11B valuation (Feb 2026); $500M+ ARR
- 400+ employees; investors include BlackRock, NVIDIA, Andreessen Horowitz, and celebrity investors
- 1M+ users within 5 months of beta launch; headquartered in London
- Partners include Deutsche Telekom, Klarna, Revolut, Cisco, Harvey, and the Ukrainian government

### Voice Marketplace Economics (May 2026)

ElevenLabs' **Voice Marketplace** enables voice creators to upload Professional Voice Clones, set licensing terms (use cases, price tiers, notice periods up to 2 years), and earn ongoing royalties from every generation. As of May 2026:

- **$22M total paid to creators** — doubling from $11M in November 2025 (6 months)
- **10,400+ creators** earning on the platform across **32 languages**
- **Creator stories**:
  - **Brad Barlow** — Radio host with 20 voices live on marketplace; uses ElevenLabs for nearly all station audio production
  - **Jessica Anne Bogart** — Professional voice actor who earned more from the Voice Marketplace in her tenure than from the previous 5 years of her acting career combined
  - **Simon Patrick** — User #202 on ElevenLabs Discord; his voice "Christopher" earns a full-time living; his daughter Abby's voice "Amelia" allowed her to quit her day job and write full-time (7th published book)
- **Music Marketplace expansion**: Same architecture launched March 2026, exploring expansion across ElevenCreative
- **Consent & control**: Creators retain full control — can update terms, restrict use cases, or remove voice from marketplace (with notice period buffer)

This model creates a **new economic paradigm for voice IP**: replacing one-time licensing fees with ongoing usage-based royalties. The marketplace serves radio, audiobooks, game development, e-learning, marketing, and podcast production.

## Products & Technology
- **ElevenAgents**: Conversational AI agents with voice; deployed by Klarna, Revolut, Deutsche Telekom
- **ElevenCreative**: Voice cloning, dubbing, and audiobook creation
- **ElevenAPI**: Developer APIs for TTS, voice design, and speech-to-text
- **Eleven v3**: Latest TTS model; on-premise and on-device deployment available

## Claude Code Integration (May 2026)
ElevenLabs published a comprehensive tutorial (May 2026) for building production-ready voice agents using Claude Code via the ElevenLabs Skill. The tutorial demonstrates an end-to-end pipeline: setup → agent creation → knowledge base → workflow → tools → guardrails → testing → telephony deployment.

**Key integration features:**
- **Skill-based setup**: Fetch via `npx skills add elevenlabs/skills`, configure API key scoped to `agents-write` with daily spend cap
- **Knowledge base RAG**: Auto-indexed documents and URLs with auto-reindex on change; retrieval pipeline runs on ElevenLabs platform
- **Workflow routing**: Multi-intent conversation trees with LLM-based conditional routing between scoped nodes
- **Tool categories**: Client tools (UI actions), Webhook tools (server API calls), Built-in tools (end_call, language_detection)
- **Guardrails**: Independent of LLM — response validators catch edge cases missed by system prompts; supports focus mode, prompt injection protection, and custom rules (e.g., block pricing claims, billing write access)
- **Testing**: Response tests (tone/quality), Tool call tests (correct tool + parameters), Simulation tests (multi-turn flows)
- **Telephony**: Native integrations with Twilio, SIP trunk, Vonage, Telnyx, Plivo, Genesys — no third-party media server or manual TwiML routing
- **Performance**: Fastest model ~75ms latency with real-time turn-taking (pauses, interruptions)

This integration positions ElevenLabs as a platform that competes with Twilio for voice agent infrastructure (native integrations with Twilio, SIP trunk, Vonage, Telnyx, Plivo, Genesys), while leveraging [[entities/anthropic]]'s Claude Code as the primary development interface.


### Music v2 (May 2026)

ElevenLabs released **Music v2**, a significant upgrade to its music generation model with:
- **Better vocals, instrumentation, and arrangement** across all genres
- **Improved multilingual support** — lyrics, vocals, and arrangements more reliable in target languages
- **Song-length composition**: Build full songs section-by-section (intro, verse, chorus) with structural continuity
- **Improved inpainting**: Select any section of a track and regenerate just that part
- **Cross-genre coherence**: Single song can move from opera to heavy metal and back
- **Non-musical sound effects**: Embed SFX directly within the track

Music v2 powers three platforms:
- **ElevenMusic** — listen, remix, and create tracks
- **ElevenAPI** — embed music generation in products
- **ElevenCreative** — downloadable music for ads, branded content, and video

**Pricing**: Music v1 and v2 prices cut by up to 50% for ElevenAPI and up to 40% for ElevenCreative.

Source: raw/articles/2026-05-27_elevenlabs_introducing-music-v2.md

## Hosted MCP in Claude (Aug 2026)

ElevenLabs announced (Aug 17, 2026, by Boris Starkov and Eli Goodman) that its **hosted MCP is available in Claude** via the Claude connectors directory. Users sign in once with OAuth, then configure, monitor, and improve their voice and chat agents from Claude in natural language — turning Claude into a management console for ElevenLabs agents rather than just a coding or chat surface.

Key points:
- **Single-sign-on OAuth** — sign in once, stay in control across agent configurations
- **Natural-language agent management** — configure, monitor, and improve voice/chat agents from within Claude
- **Distribution milestone**: first major agent-platform integration of the ElevenLabs MCP, extending the May 2026 Claude Code skill integration from "build agents with Claude Code" to "manage running agents from Claude"

Source: raw/articles/2026-08-18_elevenlabs_elevenlabs-mcp-in-claude.md

## AI Customer Service Agents (June 2026)

ElevenLabs published a comprehensive guide to building AI customer service agents with ElevenAgents, covering the full voice pipeline and deployment best practices.

### Architecture Pipeline

ElevenAgents processes voice and text through a **real-time pipeline**:

1. **Input** — Voice via ElevenLabs' **Scribe** (Speech-to-Text model), transcribing in real-time before the customer finishes speaking. Text inputs go directly to the pipeline.
2. **Context assembly** — The LLM assembles full conversation context: prior messages, knowledge base retrieval, live data from connected tools, and the system prompt.
3. **Response delivery** — Text responses go directly; voice responses are converted back via ElevenLabs' Text-to-Speech system.

### Supporting Technologies

- **Turn-taking model**: Detects when a user has finished speaking for natural back-and-forth conversation
- **VAD (Voice Activity Detection)**: Separates primary speaker audio from background noise
- **Voicemail detection**: Identifies when calls reach voicemail rather than a live person
- **Guardrails**: Response validators, focus mode, prompt injection protection, custom rules

### Best Practices

**Knowledge base grounding**: Compile SOPs, FAQs, product documentation, and policy documents. Use consistent terminology and keep content up to date. ElevenAgents supports RAG for larger knowledge bases, pulling only relevant content to prevent context overflow.

**System prompt structure**: Well-structured prompts include four sections — Personality, Goal (ordered steps), Tools (when and how to use them), and Guardrails (what never to do). For enterprise deployments, keep each agent specialized rather than multi-purpose.

**Case study — mdhub**: Behavioral health platform deployed ElevenAgents across clinic admissions and patient support. AI agents now handle **90% of inbound calls end-to-end** (capturing demographics, verifying insurance, booking appointments). Time from first inquiry to appointment dropped from **weeks to days**, and bookings increased **30%**.

**Omnichannel routing pattern** (June 2026): ElevenLabs demonstrated a three-tier omnichannel architecture. A single **greeting/FAQ router** handles initial customer contact across SMS, voice, and in-app channels, then routes to specialized sub-agents — **Transaction Agent** (payment/commerce), **Rebooking Agent** (schedule changes), and **Baggage Claim Agent** (issue resolution) — via LLM-based intent classification. The architecture keeps knowledge base and policies centralized at the logic layer while deploying channel-specific front-ends, eliminating per-channel rebuild costs.

Source: raw/articles/2026-06-02_elevenlabs_webinar-recap-deploying-agents-across-every-channel.md

Source: raw/articles/2026-06-03_elevenlabs_ai-customer-service-agents.md

### PhysicsWallah Education Case Study (June 2026)

ElevenLabs partnered with **PhysicsWallah** (Indian edtech platform) to deploy voice AI across four use cases:

- **AI Doubt Solver** — students ask questions verbally, get instant voice responses in their language
- **Student Calling** — voice generation for counseling two-way conversations, automating outreach that previously required human counselors
- **AI Mentor** — voice bot for emotional well-being, providing human-like supportive interaction
- **Ask AI** — evolved from text-based to conversational voice tutoring

PhysicsWallah reports **90%+ of student doubts already resolved by AI**. The broader thesis: recorded learning is giving way to conversational AI as the primary mode of instruction, with voice as a critical layer making AI interactions feel like natural conversations with human teachers.

> "With ElevenLabs, we've been able to transform Ask AI from a text-based tool into a more human, conversational learning experience. The quality and realism of the voice output has significantly improved how students engage with AI-driven explanations."
> — Sandeep Varma, Head of Data Science & Engineering, PhysicsWallah

Source: raw/articles/2026-06-03_elevenlabs_physicswallah.md

### ElevenCreative Flows Agent (June 2026)

Flows Agent is a conversational AI assistant within ElevenLabs' creative canvas, ElevenCreative Flows — a node-based workspace connecting 50+ image and video models alongside all ElevenLabs audio models into a single visual pipeline.

**How it works**: Describe the desired output in natural language (e.g., "Build me a podcast intro with custom music and voiceover") and the agent selects appropriate models, creates and connects nodes, and executes the full generation pipeline. The agent asks clarifying questions before committing to expensive operations.

**Key features:**
- **Conversational iteration**: Modify outputs through natural language — "Try a warmer voice," "Swap the background to an office," "Make a version in Spanish" — the agent modifies the existing pipeline and re-runs without rebuilding from scratch.
- **Assist mode**: Approval control over costly operations; agent pauses before expensive runs requiring confirmation.
- **Background execution**: Start a complex workflow, close the tab, and return to a completed flow.
- **Multiplayer**: Collaborators in the same workspace can see the agent building nodes and executing generations in real time.

**Significance**: Flows Agent marks ElevenLabs' transition from a voice-synthesis platform to a multi-modal creative agent orchestrator, competing with Runway's Gen-3, Pika, and Adobe Firefly in the AI creative workflow space while leveraging ElevenLabs' audio-native advantages.

Source: raw/articles/2026-06-05_elevenlabs_introducing-flows-agent.md

### Procedures in ElevenAgents (June 2026)

ElevenLabs introduced **Procedures**, a feature for defining structured agent behavior in ElevenAgents. Similar to standard operating procedures (SOPs), Procedures let teams provide agents with task-specific instructions for common scenarios — accessible to both technical and non-technical team members.

**Two types:**
1. **Structured Procedures** — Fixed sequence of steps executed identically every time. Built with natural language, tool calls, and instruction chips. Best for claims intake, identity verification, payment collection.
2. **Free-form Procedures** — Less prescriptive; the agent interprets instructions, calls tools, and adapts. Best for technical troubleshooting and billing questions.

**Key features:**
- Can import existing SOPs as PDFs, docs, or txt files — ElevenAgents drafts a Procedure for review
- Loads only when triggered, keeping system prompts lean and agents faster
- Complements system prompts, workflows, and guardrails
- Currently in Alpha

Source: raw/articles/2026-07-01_elevenlabs_procedures.md

### Multimodal Input Processing (June 2026)

ElevenLabs introduced **multimodal input processing** for ElevenAgents, enabling agents to process images and PDFs as first-class inputs alongside voice and text. Files reach the underlying model as native messages — preserving spatial relationships, visual layout, and document formatting — rather than being reduced to text summaries.

**Channel support**: File inputs (images and PDFs) supported on web, mobile, and WhatsApp. A single agent can be deployed across all channels simultaneously.

**Two internal input paths**:
1. **File-backed inputs** — Images and PDFs passed as native file references. The platform stores the file, assigns a `file_id`, and the vision-capable model receives the raw file in context. Integration: capture `file_id` from the upload endpoint, include in message payload. Storage is scoped to the conversation.
2. **Inline (everything else)** — Voice transcribed to text, WhatsApp location pins become coordinates+address, contacts become name+phone. No file storage needed.

**SDK/WebSocket flow**: File must be uploaded before the message is sent. Upload returns a `file_id`, then a `multimodal_message` with the `file_id` is sent over WebSocket.

**WhatsApp flow**: Differs from web/mobile. Meta receives the file; ElevenLabs retrieves it server-to-server via the WhatsApp Business API webhook. No client-side upload step — ElevenLabs handles delivery, storage, and agent turn.

**Context across sessions**: Each conversation is processed independently. Post-call webhook delivers transcript, analysis, and file URLs. Dynamic variables inject stored context at session start for return customers. Webhook file URLs are valid for 15 minutes — download immediately.

**Case study — Rohlik**: The European online grocery platform runs agents across phone, web, app, and WhatsApp in six languages, resolving **90% of customer inquiries** automatically using multimodal capabilities.

Source: raw/articles/2026-06-17_elevenlabs_processing-images-and-documents-in-elevenagents.md

### Voice Agent Evaluation Framework (6 Pillars)

ElevenLabs published a comprehensive voice agent evaluation framework (June 2026) defining six pillars for measuring voice agent performance:

| Pillar | Description | Key Metrics |
|--------|-------------|-------------|
| **TTS Voice Quality** | Naturalness, clarity, emotional expressiveness of synthesized speech | MOS ≥4.3, jitter <30ms |
| **Conversation Quality** | Speech recognition accuracy, contextual understanding across turns | STT WER, time-to-first-audio <500ms |
| **Tool Usage & Task Completion** | Autonomous task completion using available resources | TSR >85% |
| **Intelligence** | Reasoning, handling novel inputs, avoiding hallucination | FCR, CSAT |
| **Compliance & Safety** | Regulatory adherence, guardrails | Compliance audit results |
| **Reliability** | Uptime, consistent performance under load | P99 latency, uptime % |

**Production targets**: MOS 4.3–4.5, TSR >85%, time-to-first-audio <500ms. ElevenLabs' Scribe v2 achieves the lowest WER at 2.2% (Artificial Analysis, June 2026), Flash v2.5 and Turbo v2.5 lead in speed, and ElevenAgents deliver ~75ms model inference latency.

**Industry-specific weighting**: Different industries weigh pillars differently — healthcare prioritizes compliance and safety, customer service prioritizes conversation quality and tool usage.

**Common testing mistakes**: Only evaluating clean audio (ignoring noise/accents/edge cases), ignoring P99 latency spikes, testing without realistic multi-turn conversation flows.

See [[concepts/voice-agent-evaluation]] for related concept coverage.

Source: raw/articles/2026-06-20_elevenlabs_voice-agent-evaluation-framework-6-pillars-explained.md

## Ads Engine — ElevenCreative (June 2026)

ElevenLabs launched **Ads Engine** within ElevenCreative, automating ad localization across 50+ languages with direct publishing to Google, Meta, and LinkedIn ad platforms.

**Key capabilities:**
- **50+ language localization**: Automated translation and voice synthesis for global ad campaigns
- **Direct platform push**: Publish localized ads directly to Google Ads, Meta Ads, and LinkedIn Campaign Manager
- **Creative adaptation**: Not just translation — adapts visual and audio elements for cultural relevance
- **Scale**: Enables a single creative asset to be deployed as 50+ localized variants without manual production

Source: [Introducing Ads Engine in ElevenCreative — ElevenLabs Blog](https://elevenlabs.io/blog/introducing-ads-engine-in-elevencreative)

## Anarock Case Study — Voice AI for Real Estate (June 2026)

**Anarock**, India's largest real estate services firm, deployed ElevenLabs voice AI agents to transform their sales operations:

- **5x sales capacity**: AI voice agents handle initial customer outreach and qualification at scale
- **2x booking growth**: Automated follow-ups and multi-language engagement increased appointment bookings
- **Regional language customization**: Voice personas customized for India's diverse linguistic landscape (Hindi, Tamil, Telugu, Marathi, etc.) — critical for reaching non-English-speaking property buyers
- **Human escalation**: Complex negotiations and high-value leads routed to human agents

This case study demonstrates voice AI's killer application in emerging markets where multilingual coverage directly translates to market reach.

Source: [Anarock Case Study — ElevenLabs Blog](https://elevenlabs.io/blog/anarock)

## Impact Program — Projekt Kalwaria (July 2026)

ElevenLabs' **Impact Program** supports cultural heritage preservation projects. **Projekt Kalwaria**, a Polish nonprofit, uses ElevenLabs tools to digitally recreate the Ujście Calvary — a hillside complex of stations (built 1893–1908) destroyed during WWII. The team digitized ~300 archival documents (1893–1935), rebuilt the hill in 3D, and modeled the first three stations.

**How ElevenLabs is used:**
- **TTS narration**: ElevenLabs Text to Speech generates narrated video reconstructions of virtual walks through the reconstructed site
- **Multilingual from one script**: Each walk published in Polish, English, and German without booking voice actors per language
- **Eleven Music**: Scores the opening sequences of each video
- **AI video**: Animates century-old photographs the films are built from

**Planned expansions:**
- **Mobile app** with location-triggered narration along the historical paths of Ujście
- **VR walks** with spatial audio for immersive remote experiences

Source: raw/articles/2026-07-11_elevenlabs_how-projekt-kalwaria-uses-elevenlabs-to-preserve-history.md

### Fyxer Case Study — Scribe v2 STT for Meeting Notetaking (July 2026)

**Fyxer**, an AI email assistant platform, integrated ElevenLabs **Scribe v2** for live meeting transcription to improve the precision, speed, and structure of its meeting notetaker. Fyxer's notetaker extracts action items and summaries with speaker-attributed transcription.

**Benchmark results**:
- Fyxer built a custom benchmark dataset from its own meeting audio and tested ten transcription providers
- ElevenLabs ranked highest with a **20% reduction in speaker-attributed word error rate (WER)** vs the control provider
- Fyxer validated in production with an **A/B test across 6,000+ organizations**
- Organizations using ElevenLabs converted from trial to paid at **20.3% vs 17.6%** — a **15% relative lift** in conversion
- Fyxer subsequently rolled out ElevenLabs as its **exclusive transcription provider**

Source: raw/articles/2026-07-09_elevenlabs_fyxer.md

## Interaction Models — Natural Human-AI Dialogue (July 2026)

ElevenLabs introduced **interaction models** — AI systems designed to communicate across audio and text in real time, perceiving not just *what* is said but *when* it is said and the emotional response needed for the moment (Jack Limebear, Jul 16, 2026).

### Three Failure Modes of Turn-Based Voice AI

Traditional turn-based voice AI produces three specific conversational failures:

1. **Interruption — system can't distinguish pause from finished turn**: The system cannot tell a pause for thought from a finished turn, so it either jumps in while the user is still speaking or sits in dead silence after they have finished.
2. **No mid-response listening — can't process input while speaking**: The moment the system begins responding, it stops listening. If the user interrupts to redirect, it keeps delivering the answer to a question they have moved on from.
3. **Cross-turn amnesia — context lost between turns**: Each turn is processed in isolation; context from five exchanges ago does not carry forward, forcing the user to repeat themselves.

### Cascaded Architecture

ElevenLabs uses an **advanced cascaded architecture** rather than a fused speech-to-speech model, with each stage as a specialized component co-optimized to pass rich context:

- **Scribe v2 Realtime** (in-house STT) — transcribes speech in ~150ms across 90+ languages, handling noise, accents, interruptions, and non-verbal events
- **Speculative turn-taking** — reads conversational flow instead of relying on hard silence thresholds
- **Eleven v3 Conversational** (expressive TTS) — carries emotional temperature across turns
- **Expressive Mode** — controls agent delivery in the moment (de-escalation, reassurance, directness)
- **Flash v2.5** (low-latency TTS) — generates speech in under 75ms

The pipeline achieves a **sub-second end-to-end cycle** with emotional perception, real-time interruption handling, and cross-turn context persistence.

This paradigm shift mirrors the pattern seen in [[entities/warp-terminal]]'s approach to developer-human conversation design, where natural conversational flow replaces rigid turn-based interaction. See also [[concepts/voice-agent-evaluation]] for related evaluation methodology.

Source: raw/articles/2026-07-17_elevenlabs_interaction-models.md

### Multilingual Transcription Explainer (August 2026)

ElevenLabs published an educational guide on multilingual transcription (speech-to-text across more than one language), positioning Scribe v2 as the underlying model. Key technical details: **automatic language detection** (a single audio file can contain multiple languages; the ElevenAPI `language_code` parameter defaults to automatic prediction, and supplying known languages upfront improves performance); **speaker diarization** (assigning transcribed text to the correct speaker); **keyterm prompting** (Scribe v2 supports user-supplied vocabulary like product names/proper nouns in batch systems); and **entity detection** (identifying specific words in transcripts for compliance/security). Accuracy is measured by Word Error Rate (WER), which varies by language. Enterprise drivers: captions/subtitles pipelines, searchable support-call archives, and regulated-industry record-keeping (e.g., financial institutions required to keep call recordings and transcripts). See [[concepts/voice-agent-evaluation]] for related STT metrics.

Source: raw/articles/2026-08-01_elevenlabs_what-is-multilingual-transcription.md

## Voice Agent Latency Optimization (June 2026)

ElevenLabs published a technical deep-dive on voice agent latency optimization, covering the end-to-end pipeline from speech recognition to response delivery.

Source: [Voice Agent Latency Optimization — ElevenLabs Blog](https://elevenlabs.io/blog/voice-agent-latency-optimization)

## Real-Time Speech-to-Text Architecture Guide (June 2026)

ElevenLabs published an architecture guide (Jun 25, 2026) for building real-time STT pipelines under a 200ms budget, anchored on **Scribe v2 Realtime** (~150ms model latency for partials, 90+ languages, PCM 8kHz-48kHz and mu-law input, VAD + manual commit control). Central thesis: low-latency STT is "as much an architectural problem as a model one" — transport, chunking, end-pointing, and capture path each add latency.

### WebSocket vs WebRTC

| Dimension | WebSocket | WebRTC |
|-----------|-----------|--------|
| Transport | TCP (reliable, ordered) | UDP/SRTP (real-time, loss-tolerant) |
| Packet loss behavior | Head-of-line blocking, bursty recovery | Graceful degradation |
| Jitter handling | Your responsibility | Built-in jitter buffer |
| NAT traversal | Not needed (client-initiated) | ICE/STUN/TURN |
| Server complexity | Low | High (media server or SFU) |

WebSocket is the right default for most pipelines (server-to-server, desktop apps, browser on broadband, contact-center backends). WebRTC when capturing from consumer devices on unreliable mobile networks, when already running a WebRTC stack for two-way audio (voice agents that also speak back), or when low-loss real-time behavior matters more than implementation simplicity.

### Partials vs Finals
- **Partials (interim)** — model's best guess given audio so far; unstable by design (revised as later context resolves ambiguity: "I want to" → "I want two tickets"); arrive fast (~150ms) and are meant to be overwritten; drive the live transcript UX
- **Finals (committed)** — locked segments that persist; what you send to an LLM or store. Blurring the two breaks user experience, end-pointing, and persistence logic

### End-pointing, VAD, and Chunk Sizing
- **VAD** handles hands-free segmentation; **manual commit** gives the app an override when it knows the turn is over
- **Chunk sizing is the lever that most directly shapes perceived latency**: 20-250ms per chunk is practical; 100ms anchor (~3,200 bytes at 16kHz mono 16-bit PCM); smaller chunks = lower latency to first partial
- **Browser capture**: Web Audio API + **AudioWorklet** (runs on audio rendering thread, immune to main-thread jank), float → 16-bit PCM conversion, transferable buffer via `postMessage`
- **Server relay pattern**: API key stays server-side; if the browser must talk to the recognizer directly, mint short-lived single-use tokens
- **In-stream features**: language detection and speaker diarization; telephony audio arrives as 8kHz mu-law (Twilio) — forward in source format rather than transcoding twice

### Benchmarking
Measure latency (time-to-first-partial, end-to-end) and WER together — optimizing one alone is misleading. Scribe v2 Realtime positioned as the reference implementation of the guide's pipeline patterns.

Source: raw/articles/2026-06-26_elevenlabs_real-time-speech-to-text-under-200ms.md

### AI Virtual Receptionist (July 2026)

ElevenLabs launched **AI virtual receptionist** capabilities within ElevenAgents, enabling businesses to deploy conversational AI answering services that handle incoming calls around the clock. The system understands natural language, determines intent, and takes action on the caller's behalf — replacing traditional IVR phone trees with flexible human-like dialogue.

**Key capabilities:**

- **Call routing**: Direct callers to the right department or voicemail based on what they ask for
- **Natural voice response**: Human-sounding speech with low latency (~75ms model inference)
- **Appointment management**: Book, cancel, or reschedule appointments through natural conversation
- **Knowledge base grounding**: Auto-indexes business content (FAQ pages, internal docs, website URLs) to provide accurate answers
- **Lead capture**: Collects caller information in real time for follow-up

**Integration ecosystem**: Connects with CRMs (Salesforce), calendar/scheduling tools, telephony systems, and helpdesk software. Extends beyond voice to SMS and chat for omnichannel consistency.

**Voice pipeline flow**: Call received → Speech-to-text via Scribe v2 (~150ms, 90+ languages) → Intent classification → Response generation → Text-to-speech via Eleven v3 Conversational (expressive, <75ms) → Action execution (CRM update, ticket creation, calendar booking)

**Business benefits**: 24/7/365 availability, consistent on-brand tone at scale, instant scalability during call spikes, multilingual support (dozens of languages), reduced wait times. Small businesses (law firms, medical practices, real estate, HVAC) see particularly strong ROI by recovering calls that would otherwise go unanswered.

Source: raw/articles/2026-07-30_elevenlabs_ai-virtual-receptionist.md

### Valiant Finance Case Study — Voice AI for SME Lending (July 2026)

**Valiant Finance**, an Australian SME lending platform connecting small businesses with 90+ lending partners and 100+ advisers, deployed ElevenLabs across customer support and campaign production. Valiant chose ElevenLabs for authentic Australian voice variety, allowing fine-grained tone, age, and style customization.

**Sophia voice agent — after-hours support**: Valiant deployed an out-of-hours voice agent named Sophia that handles after-hours and public holiday calls. Sophia opens customer files and schedules broker callbacks, capturing requests that would otherwise be lost to voicemail. Early analysis shows **Sophia handling 29% of all after-hours calls** and identifying **$1.5M+ in commercial loan intent** during out-of-hours pilot.

**Integration stack**: ElevenAgents connected across Genesys, Zapier, and Salesforce — integrated by Valiant's operations team without dedicated engineering deployment.

**ElevenCreative — radio campaign production**: Valiant's marketing team uses ElevenCreative to produce and iterate radio advertising, turning scripts into broadcast-ready audio. Across two radio campaigns, the team developed **10 ad variants in one week** — compressing a process that would take a month into one week through fast audio generation and immediate feedback loops.

**Future developments:**
- **Internal training agent**: Plans to build a training agent for broker onboarding, using **45+ real-world conversational edge cases** from pilot logs (complex visa restrictions, irregular speech patterns) as training simulations
- **In-hours agent**: Developing an agent to reconnect with historically unassisted customers against expanded lending options (90+ partners)

Source: raw/articles/2026-07-30_elevenlabs_valiant-finance.md

### ElevenReader Voice Chat Case Study — ElevenAgents on a Consumer Product (August 2026)

ElevenLabs published a case study (Aug 7, 2026) on **ElevenReader Voice Chat**: an in-app conversational agent that lets readers talk to the same voice narrating their audiobook — asking about a character, clarifying a plot point, or digging into a theme without leaving the story. The entire experience is built on **ElevenAgents** with the native mobile SDKs, and is a flagship example of ElevenLabs deploying its own agent platform on its own consumer product.

**Adoption metrics:**
- **50,000+ unique users** engaged with Voice Chat across a dozen languages since launch
- **24% increase in listening time** — comparing each user's listening in the month before vs after their first conversation
- **78% book completion rate** for users with 5+ Voice Chat sessions; strong correlation between Voice Chat engagement and completion rate

**Architecture & design:**
- Native mobile agent SDKs (Android/iOS) integrated directly into the ElevenReader app; text-based conversation supported with seamless voice/text switching — users keep listening while chatting side-by-side
- System prompt defines the agent as a "reading companion": helps readers understand, enjoy, and reflect; gives accurate insight without spoiling unless asked
- **Context variables** tied to the reader's current position — book title, description, author, book summary, current chapter, and current paragraph — enable location-specific answers instead of generic whole-book responses
- **Planned**: tool calls so the agent can control playback directly (jump to a chapter, resume narration after a conversation ends)

**Guardrails & evaluation:**
- Guardrails keep the agent from going off-topic; the team actively tried to break their own guardrails inside the app before launch and hand-reviewed conversations in the first days to strengthen them (example: an off-topic "fast food" question was redirected back to the *Treasure Island* story)
- Usage is classified by reader intent, conversation theme, and positive-interaction criteria — not just conversation volume
- **Top query: summarize the plot (40% of conversations)**; hundreds of weekly conversations on quote analysis from specific passages — the reason location context matters

**Significance**: Part of ElevenLabs' thesis that content and IP experiences become interactive (comparing to MasterClass-style "speak with a well-known coach" experiences), with audiobooks expected to form deeper bonds between readers, authors, and even characters. See [[concepts/voice-agent-evaluation]] for the related evaluation-methodology coverage.

Source: raw/articles/2026-08-08_elevenlabs_how-elevenreader-used-elevenagents.md

### Admiral Case Study — Insurance Calls with AI Agents (August 2026)

ElevenLabs published a webinar recap (Aug 10, 2026) with **Admiral**, the UK insurance group handling millions of customer interactions a year across the UK, Italy, France, and Spain. Dominika Kampa (Group Head of Generative AI) walked through the AI layer her team built.

**Goals**: Admiral's north star was the most trusted customer experience in insurance; primary metric was **90% first contact resolution**, with 24/7 availability, concise interactions, and higher NPS as secondary. Containment was deliberately secondary — a deliberate handoff to a human is never counted as a failure as long as the customer got what they called for.

**Regulated-industry bar**: "We want to raise the validation bar, but not lower the compliance bar." Edge-case knowledge that used to live in the instincts of the most tenured agents now has to be tested explicitly per use case. Vulnerability and arrears cases stay routed to humans while the team learns edge cases.

**Architecture (Demo 1 — settlement quotes)**:
- Authentication runs as its own sub-agent at the start of the workflow, before anything else executes
- A **sentry sub-agent** checks eligibility — vulnerable customers and customers in arrears are transferred to a priority queue with a human
- API-driven rather than screen-driven: the same journey takes ~2.5 minutes with the agent vs ~5 minutes with a human
- A feedback agent asks customers to rate 1-5 at call end; non-escalated calls come through almost entirely as 4s and 5s

**Localization (Demo 2 — Olivia at L'Olivier)**: The team built a knowledge-base agent on ElevenLabs, live on the site, with system prompt, first message, workflows, and sub-agent written **directly in French** (not translated from English) — Dan Clark cites research that prompting in the customer's language engages the model differently and got significantly better results. Olivia auto-detects and responds in English when needed. Real customer conversations are reviewed against the knowledge base to spot gaps, with fixes reflected in the live agent within 1-2 hours.

**Rollout model**: choose one part of the group to experiment deeply on one topic, then copy learnings everywhere ("fast follows first and a full rollout after") — a discipline against reinventing the wheel ten times.

Source: raw/articles/2026-08-11_elevenlabs_webinar-recap-how-admiral-handles-insurance-calls-with-ai-agents.md

### Deutsche Telekom Case Study — Carrier-Grade Voice AI (August 2026)

ElevenLabs published a customer story (Aug 10, 2026) with **Deutsche Telekom**, Europe's largest telecommunications company, bringing AI voice technology across the network itself, from consumer products to customer service.

**Magenta AI Call Assistant**: unveiled at Mobile World Congress (March 2026) as the **world's first network-integrated AI call assistant** — ElevenAgents embedded directly in network infrastructure so the assistant works on any mobile device that can make a phone call. Capabilities: contextual assistance (answering questions, retrieving info, performing tasks in real time), real-time translation (each party speaks and listens in their own language), and call summarization (notes + follow-ups retrievable from the Magenta app). Requires low-latency, high-concurrency, carrier-grade audio quality.

**Contact center**: Deutsche Telekom handles millions of contact center calls a year; ElevenLabs voice quality earns trust from the first "hello" — a greater share of customers give the AI agent a chance to resolve questions end to end. "Given the state-of-the-art voice quality that ElevenLabs has, customers will give us a chance." — Sahil Sakhuja, Head of AI Products.

Source: raw/articles/2026-08-11_elevenlabs_deutsche-telekom.md

### Finch Legal Case Study — Pre-Litigation Legal Ops (August 2026)

ElevenLabs published a customer story (Aug 6, 2026) with **Finch Legal**, which runs pre-litigation operations for personal injury cases — call-heavy work spanning insurance carriers and medical providers (phone trees, confirming receipt of requests, following up on records).

**Results**: call success rate went from **59% to 93%** in the first month of deployment; weekly volume grew from ~500 to 3,800+ calls (15K+ calls/month); the team spends roughly **a sixth of the time on the phone** it used to, keeping pace with growth without scaling headcount in lockstep.

**Why they switched**: their previous vendor handled only 59% of calls successfully with little visibility into what ran under the hood or control over voice quality, latency, or reasoning models. ElevenAgents offered a configurable platform: choice of leading LLMs, control over voices and conversational behavior, tuning tradeoffs between response latency / voice quality / reasoning depth, and a more comprehensive analytics suite.

Source: raw/articles/2026-08-11_elevenlabs_finch.md

## ElevenLabs CLI v1 (Aug 2026)

ElevenLabs released **v1 of its CLI** (Aug 24, 2026), bringing the entire ElevenLabs API into the terminal with an **agents-first** design. Every endpoint in the published OpenAPI spec is available as a subcommand (`elevenlabs agents list --format json`, `elevenlabs music compose --prompt ...`, `elevenlabs text-to-speech convert ...`).

**Agents-as-code**: agent configuration is treated like application code. The workflow is three commands — `elevenlabs agents pull` (every workspace agent becomes a local config file), edit the files, `elevenlabs agents push --dry-run` (preview the exact diff), then `elevenlabs agents push` (apply). **Branches** keep dev and production separate (a dev branch can use a test phone number and a cheaper LLM while production runs the real number and a frontier model), and `elevenlabs agents init` scaffolds new projects with starter templates. The framing: when managing a fleet of agents across hundreds of customer orgs or bulk-migrating from another platform, "files and version control are the only workflow that scales."

**Designed for coding agents, not just humans**: an agent using a CLI fails differently than a person (it can't answer an interactive prompt, retries constantly, and learns from error messages). So:
- **`--help` is for humans, `--schema` is for agents** — every command prints a machine-readable contract (typed inputs, where each goes, what's required, exact response shape) so an agent can construct a valid call without guessing.
- **JSON error responses** — errors come back as parseable JSON for agents (with fix instructions); a plain, legible error is shown when a human TTY is detected.
- **`generate-skills`** — beyond `--help`/`--schema`, skills teach a coding agent complete workflows (building an agent, generating speech, transcribing a call), installable into a project.

A notable product milestone: it extends ElevenLabs' agentic positioning (ElevenAgents) into developer tooling, positioning the CLI as the surface where coding agents drive the voice/audio platform.

Source: raw/articles/2026-08-25_elevenlabs_elevenlabs-cli-v1.md

## Speaker Diarization Guide (Aug 2026)

ElevenLabs published an educational guide on **speaker diarization** (Aug 2026) — the process of partitioning an audio stream into speaker-labeled segments ("who spoke when?"), which makes multi-speaker audio (meetings, call centers, podcasts, legal records) usable. Key content:

- **Pipeline**: voice activity detection (VAD) → segmentation at speaker-change points → speaker embedding extraction → clustering (the system infers the number of speakers). Labels are anonymous and internally consistent; assigning real identities is the separate task of **speaker identification**, and **segmentation** (finding change boundaries) is just one stage within diarization — the three are often conflated.
- **Open-source landscape**: **pyannote.audio** (PyTorch toolkit with pretrained VAD/segmentation/embedding/clustering pipelines, the most common diarization layer), **WhisperX** (Whisper + forced word-level alignment + pyannote diarization, adding speaker labels to transcripts), **NVIDIA NeMo** (diarization among a broader audio toolkit), plus other options — choice driven by audio type, latency, and deployment constraints.
- **Evaluation metrics**: **DER** (diarization error rate, overall accuracy) and **JER** (Jaccard error rate, per-speaker fairness), plus the practical challenges of real-time diarization.

The guide extends the STT/transcription coverage in this page (Scribe v2, Fyxer case study, in-stream diarization) with an explicit taxonomy of the diarization stack and its evaluation.

Source: raw/articles/2026-08-26_elevenlabs_what-is-speaker-diarization.md

## Internal ElevenAgents: 1,200 hours/month saved + dogfooding lessons (October 2026)

ElevenLabs published its own internal-agent usage numbers (Jake Tennant, Product & Growth, 2026-10-29) — the self-hosted datapoint for [[concepts/enterprise-ai-operating-model]] adoption metrics:

- **>1,200 hours/month saved** across the company; **>5,000 questions answered/month**; agents also *act*: dozens of custom customer demos built, **150+ Linear tickets opened in the last month** (support↔engineering triage that used to be manual).
- Fleet: a **GTM bot** (customer questions), an **FDE bot** (product questions + builds a working prospect-configured demo agent directly from a Slack message), a **triage bot** (searches Slack for context → dedupes against existing tickets → opens a priority-correct Linear ticket routed via an uploaded ownership document, with separate Procedures per issue type), and data-analysis agents in domain channels.
- Trajectory matches the [[concepts/enterprise-ai-scaling-patterns]] pattern: Slack information retrieval → agents that take actions.

**Four operational lessons** (the transferable part, generalizable to any tool-using agent):

1. **Schema curation beats prompt engineering** — biggest answer-quality gains came from *removing* fields from retrieval schemas; every extra column is one more place for the model to guess wrong. Cutting to critical fields beat any prompt change tried.
2. **Picklist typings** — for Salesforce-style constrained fields (deal stage, account type), fetch valid values at startup and inject them into the **MCP tool's type definitions**, so the model can only choose real options (kills plausible-but-nonexistent values).
3. **Prune procedures** — over time procedures overlap; ElevenAgents' Architect restructures them so each has clear entry conditions and no conflicting logic.
4. **Task verification** — after creating a ticket, the agent verifies fields and team routing; curbed hallucinated/mis-routed tickets.

Reliability framing: internal agents must be accurate from day one or teams stop trusting them; shared channels make mistakes *and* successes visible, which helped adoption.

**Source:** [[raw/articles/2026-10-30_elevenlabs_internal-ops-agents]]

## Turn-taking guide: semantic VAD vs raw VAD (October 2026)

A user-guide post formalizing ElevenLabs' turn-taking taxonomy for [[concepts/speech-audio-asr-tts-voice]] conversational agents:

- **Three-point decision layer**: reply/engage, **hold the floor** (keep speaking, signaling unfinished speech across pauses), listen/be silent — with worked customer-service transcripts for each.
- **Semantic VAD** named explicitly: systems that combine voice activity detection with language understanding to judge whether a speaker is finished — evaluating **tone, rhythm, and word context continuously instead of strict silence timers**. Sharp distinction drawn: raw VAD is binary speech/silence classification; turn-taking adds semantic context, intent, and prosody. (Extends the diarization-taxonomy work on this page; consistent with the October 2026 "speculative turn-taking" entry above.)
- Engineering metrics named for conversational flow: **response latency and interruption rates**.

Positioned as vendor documentation of the design space rather than new research, but it is the clearest published articulation of the semantic-VAD-vs-VAD boundary as ElevenLabs implements it in ElevenAgents.

**Source:** [[raw/articles/2026-10-30_elevenlabs_what-is-turn-taking]]

---

## Scribe v3 / v3 Live — STT accuracy reset (November 2026)

ElevenLabs launched two new speech-to-text models on 2026-11-10, and the numbers are large enough to move the STT tier rather than merely refresh it. **Scribe v3** (recorded audio) makes **27% fewer word errors than Scribe v2 across 102 languages**; **Scribe v3 Live** (realtime) makes **43% fewer semantic-WER errors than Scribe v2 Realtime** and adds speaker diarization to the streaming path for the first time. Both are one model-ID change from v2 in ElevenAPI; v3 Live ships in ElevenAgents today.

**The three requested capabilities.** Feedback from teams already building on Scribe converged on: diarization that survives 3+ speaker meetings, turn detection that doesn't cut off a caller pausing mid-number, and not having to trade accuracy for latency in realtime.

- **Diarization**: 17% fewer errors than v2 on 3+ speaker recordings; **3.1% diarization error rate** for v3 Live on the English slice of an internal 16-language real-world set, vs 5.9–7.3% for competing realtime models. ElevenLabs notes this score is alignment-normalized (transcription errors excluded), so it is **not** comparable to the batch diarization figures.
- **Turn detection**: uses conversation context plus audio rather than silence timers — the same turn detector ElevenAgents already used, now exposed in ElevenAPI. See the semantic-VAD entry above.
- **Terminology control**: keyterm prompting scales to **1,000 terms**; v3 Live adds a **keyterm library** holding thousands of *possible* terms that the model consults only on a likely match. Plain-English formatting rules ("write every date as YYYY-MM-DD") and digit-vs-word number output are now switchable.

**Method caveat worth carrying forward.** Multilingual accuracy is measured on an internal FLEURS variant with each language scored separately and then averaged, so all 102 languages count equally; most published results pool clips into one score, which lowers the numbers. Cross-provider comparisons of these figures are therefore not directly comparable. Gains are largest in hard languages (Swahili −34%, Tamil −29%, Thai −28%) versus easy ones (German −42%, Spanish −35%, English −23%) — where "fewer errors" means different absolute volumes.

**Why a few points matter (ElevenLabs' own framing).** A one-hour meeting at 150 wpm is ~9,000 words: a 4% vs 2% WER gap is 180 wrong words, three per minute of speech. Each point of diarization error is 36 seconds attributed to the wrong person. Errors cluster in names, numbers, acronyms and jargon — exactly the tokens an agent's downstream check depends on.

**Production evidence.** Eneco (energy supplier to 2M+ homes/businesses in the Netherlands) ran Scribe v3 Live on its live ElevenAgents voice agent pre-launch: **Dutch postcodes recognized correctly on first try 40% more often**, house numbers 15% more often. This is the strongest third-party-flavored datapoint in the post, and the first public v3 deployment metric.

ElevenLabs says it will open-source the 16-language real-world meeting/agent-call/voice-note dataset used for diarization scoring — worth tracking, since FLEURS cannot measure diarization (single-speaker clips only).

**Source:** [[raw/articles/2026-11-11_elevenlabs_scribe-v3]]

## ElevenAgents Campaign Manager — outcome-driven outbound campaigns (November 2026)

ElevenLabs launched **ElevenAgents Campaign Manager** (Janpreet Khabra & Eli Goodman, Nov 9, 2026): give it a contact list and a target outcome — a qualified lead, a confirmed appointment — and it runs the whole campaign, following up with each contact over time and carrying context between touches. Positioned across sales, retention, patient care, collections, customer service and recruiting, and explicitly "built for the agents you already have", i.e. it orchestrates existing ElevenAgents rather than being a new agent type.

The product is the outbound-campaign analogue of the inbound voice-agent work above: the unit of work moves from a single call to a multi-touch sequence with per-contact state, which is where conversation-as-workflow products (see [[entities/decagon]]) and voice-infrastructure vendors now overlap.

**Source:** [[raw/articles/2026-11-10_elevenlabs_elevenagents-campaign-manager]]

## Kotoba acquisition — Japanese voice AI (November 2026)

ElevenLabs announced (Nov 16, 2026) the acquisition of **Kotoba**, self-described "the leading Japanese voice AI lab," founded 2023 by **Noriyuki (Nori) Kojima** (PhD CS, Cornell; ex-Hugging Face research scientist; co-built Japan's open-source **Fugaku-LLM** trained on the RIKEN Fugaku supercomputer) and **Jungo Kasai** (PhD UW; assistant professor at Toyota Technological Institute at Chicago; among Japan's most-cited researchers). Closing expected Q4 2026, subject to regulatory approval. Backed previously by Salesforce Ventures (Nowi Kallen quoted for both sides).

Kotoba's model **Koto** covers Japanese TTS, STT, and speech-to-speech for simultaneous interpretation, and already powers Japanese-language conversations in **Salesforce Agentforce Voice**. ElevenLabs frames the deal as the localization thesis for voice agents: Japanese interaction requires architecture-level handling of subject/object ellipsis, register-dependent vocabulary, deflected praise, indirect refusals, pause-as-thought (not awkwardness), and *kūki o yomu* ("reading the air") — cultural pragmatics the company argues must be baked into the stack "from the very start." Target market: the world's fourth-largest economy; ElevenLabs plans local sales leadership and Japan infrastructure investment. CTO Piotr Dąbkowski: Japanese research will "improve Japanese across the entire stack."

Strategically this is ElevenLabs' first country-lab acquisition and a direct entry into East Asian enterprise voice, where the localization barrier (dialects, honorifics, telephony audio over Japanese phone networks) is the moat. Related: [[concepts/llm-voice]], [[concepts/speech-audio-asr-tts-voice]].

**Source:** [[raw/articles/2026-11-17_elevenlabs_kotoba]]

## Customer case studies: PostNord (Yahoo Scout) and Autotorino (November 2026)

Two ElevenAgents deployment metrics published Nov 16-17, 2026:

- **PostNord** (Nordics' leading postal/logistics operator; Sweden, Denmark, Norway, Finland): replaced an existing AI phone system that had plateaued at **45% task completion** without escalation. New system on ElevenAgents: an orchestrator routes each caller to one of four specialized subagents (incl. a dedicated tracking agent), with intent classifier, guardrails, edge conditions, and **A/B testing infrastructure that splits live traffic between model configurations** — completion rose **45% → 60%**, previous system fully decommissioned in **~90 days**. Swedish tuning covered three fronts: transcription/turn-taking over compressed phone audio (incl. fixing short confirmations like "ja" being treated as background noise), voice-model iteration for naturalness vs speed, and carrier-grade telephony (ElevenLabs reproduced SIP issues independently and worked with Telia's architects; PostNord contributed packet-level SIP traces). Rollout was four staged phases (isolated weekend test → hybrid with human handover → weekday partial → full production) with per-phase call review at each go/no-go.
- **Autotorino** (Italian automotive dealership group, ~**100,000 calls/month**): earlier workflow was a static IVR message plus a Zapier chain (transcription + language tools) turning recordings into Salesforce leads. Rebuilt on ElevenAgents: 24/7 answer, request qualification, lead creation. About **70% of requests are post-sales** (workshop bookings, vehicle drop-off), which surfaced a roadmap item to expose workshop car status to customers. Evaluated **Eleven v4**: with identical voice, settings, and system prompt, the agent sounded more natural, with tone that adapts to conversation stage — an unusually clean same-prompt model-swap comparison. IVR replacement begins in November.

Both cases illustrate the same architectural pattern as the internal ElevenAgents usage above: orchestrator + cheap specialized subagents + production A/B loop as the mechanism for continued completion-rate gains, rather than a one-shot deployment. Related: [[concepts/ai-for-customer-and-voice-work]], [[concepts/voice-agent-evaluation]].

**Sources:** [[raw/articles/2026-11-17_elevenlabs_postnord]], [[raw/articles/2026-11-17_elevenlabs_autotorino-agents]]

## Government voice agents — "front door to government" thesis (November 2026)

Ben Supple (Global Public Policy lead, ex-OpenAI/Meta/WhatsApp policy; Harvard MPP) published ElevenLabs' public-sector thesis (Nov 25, 2026): the phone line is the front door of government for millions, and it is failing — with concrete failure statistics the company uses as its wedge.

**Failure baseline (third-party sources cited in the post):**
- **US SSA**: 25 million calls ended without service in 2025; average hold time peaked at 1h40m in Jan 2025 (US Inspector General) — improvement by year-end credited to a new phone platform plus more automation.
- **US IRS**: phone is still taxpayers' main channel; in 2025 the agency routed ~8 million calls to voice bots, which answered only **29%** — the other 71% disconnected or abandoned (National Taxpayer Advocate 2025 report to Congress). ElevenLabs' own framing: a scripted bot that can't finish the job "adds one more way for a call to fail."
- **Language access**: 26M US residents have limited English (GAO); the National Weather Service spent ~$2.7M (2022–2025) to add AI translation in 5 languages, vs ElevenLabs' 90+ language model coverage.
- **Connectivity**: ~10.5M Americans lack fixed high-speed internet (FCC 2026 report), 9M+ rural; 1-in-5 rural adults is smartphone-only (Pew) — for them the phone call is the only front door.

**Deployed government case studies:**
- **Ukraine Ministry of Economy** hotline (State Employment Service), built on ElevenAgents: 24/7 with human handoff; first 80 days handled **2,698 calls (~1/4 of line volume)**, answer time cut from 30–40s to **18s**; kept the line open during air-raid alerts when operators sheltered.
- **Poland Centralna e-Rejestracja** (central e-Health appointment system): voice agent calls landline-only patients for reminders/rescheduling; the system carries **40M appointments/year** with **10–20% no-show rates**.
- **Brazil TSE** (National Electoral Court): voice for the Electoral Assistant plus **No Go Voices** protection for senior political figures and Supreme Court justices — **~2,000 impersonation attempts blocked**.
- **India — Karnataka state** partnership (Nov 2026): pilots in grievance redressal, public helplines, entitlement schemes in Kannada and other Indian languages (14 supported nationally).
- **Greece**: May 2026 partnership to explore voice AI for gov.gr (2,200+ services) call centers, incl. the diaspora.
- Context: the US federal **America.gov** AI portal (Sept 2026, 29,000+ federal sites) is text-only through 2026; apply/enroll/track planned for 2027.

**The "not every caller will be human" argument**: Gartner projects **>10 billion autonomous AI agents** clogging public-service lines by end-2030 (benefits lookup, eligibility checks, claims filing); the IRS 2026 "Dirty Dozen" scam list includes AI voice-mimicry impersonation calls, and the IG lists audio deepfakes as a benefits-fraud vector. ElevenLabs' prescription is symmetric: agencies need their own AI to serve legitimate agents, catch fraudulent ones (synthetic-voice detection with human-priority queuing), and keep lines open for people — "fixing the front door also means securing it."

**Requirements framing** (their government product checklist): sound human; measure end-to-end resolution not containment; caller's own language; secure by design (data residency, zero retention, PII redaction, SOC 2 / GDPR / FedRAMP); detect and route AI callers; fraud boundaries via synthetic-voice detection.

Strategic read: this is a policy-led GTM post (author leads Global Policy & Public Sector Partnerships) rather than a product launch, but it consolidates ElevenLabs' public-sector evidence base — Ukraine/Poland/Brazil metrics are the hardest public numbers the company has published for government deployments, and the No Go Voices ~2,000-block statistic is its first quantified anti-impersonation claim. Related: [[concepts/llm-voice]], [[concepts/voice-agent-evaluation]], [[concepts/ai-for-customer-and-voice-work]].

**Source:** [[raw/articles/2026-11-26_elevenlabs_fixing-front-door-government]]

## Agent-to-agent communication explainer (Nov 27, 2026)

ElevenLabs published a definitions/orientation post (Jack Limebear, Nov 27, 2026) positioning ElevenAgents inside the agent-interoperability stack. It is marketing-adjacent but contributes two non-obvious architectural claims the wiki did not record.

**A2A vs MCP division of labour, stated by a voice-agent vendor**: A2A (Agent2Agent, Google/Linux Foundation) is named as *the* primary agent-to-agent standard - a client agent reads a remote agent's **agent card** to learn its skills, sends a task, and receives results plus artifacts in a message. MCP is positioned as complementary, not competing: A2A connects agents to agents, MCP connects agents to tools/data. Both are framed as the remedy for the **M x N integration bottleneck** (M agents each needing point-to-point APIs to N external resources) plus resource siloing.

**Four required capabilities of an agent-to-agent network** (the post's checklist): agent discovery (published capability descriptions or a registry), task delegation (a *coordinator* decomposes goals into atomic tasks), state and context control, and inter-agent messaging.

**Latency asymmetry between text and voice MCP** - the post's sharpest technical point: an MCP tool call's latency is tolerable in a text chat UI, but even a short delay breaks the experience for a conversational agent, so enterprise voice requires backend MCP integration operating in near real time. ElevenAgents treats MCP as one of several connection mechanisms alongside webhook tools, client tools, code tools, and system tools, and fetches context mid-conversation without interrupting conversational flow.

**ElevenAgents deliberately does NOT implement A2A for its own multi-agent orchestration.** Handoffs are native: the `transfer_to_agent` system tool routes on natural-language rules (e.g. "send billing questions to the billing agent") while passing conversation context forward, and **Workflows** chain steps - subagent conversation, tool call, call transfer - in the dashboard or via the SDK. Vendor-side rationale is focus: specialist agents stay inside better-defined context windows, which cuts hallucination risk and improves operational performance. Reference customer-service flow: front-line agent verifies identity via a CRM MCP integration, parses intent and sentiment, warm-transfers to a scheduling agent that books via MCP and returns a summary for the record update.

**MCP dual deployment model**: ElevenLabs ships an **ElevenAgents hosted MCP server** - a natural-language interface to the whole ElevenAgents workspace from Claude, Cursor, or ChatGPT (example given: ask Claude to clone a production agent with a new voice model and deploy it to a test environment) - and supports **ElevenAgents as an MCP client** against external MCP servers (CRM lookups during live calls, technician calendaring).

Strategic read: a definitions post, so low novelty on A2A/MCP themselves - its wiki value is the *negative* disclosure that a leading voice-agent vendor routes multi-agent coordination through proprietary transfer/Workflows primitives instead of A2A, plus the voice-specific latency constraint on MCP backends. Related: [[concepts/a2a-agent-protocol]], [[concepts/multi-agents/agent-communication-protocols]], [[concepts/mcp]], [[concepts/llm-voice]], [[concepts/voice-agent-evaluation]].

**Source:** [[raw/articles/2026-11-28_elevenlabs_what-is-agent-to-agent-communication]]

## Audio Effects in ElevenCreative (Dec 7, 2026)

ElevenLabs shipped **Audio Effects** inside ElevenCreative (Daniel Wei, Dec 7, 2026), collapsing a step that previously required exporting clean generated speech into a separate DAW. The pitch: "A voice is only as believable as the world around it... Your listeners hear the space before they hear the words." Five stackable controls, applied at generation time with no plugins or mixing knowledge:

- **Filter** — what the voice comes *through* (phone call, walkie-talkie, old radio, PA system, laptop mic)
- **Noise** — what's happening *around* the speaker (keyboard clatter, cafe chatter, crowds, traffic, rain)
- **Space** — the room (tight closet to concert hall / cathedral)
- **Distance** — how far the speaker is from the mic (intimate close-up to across-the-room)
- **Panning** — left/right stereo placement (exposed via API)

The controls **layer within a single generation** (e.g. a phone filter + busy-street noise + distance together). Wiki significance: this extends ElevenCreative from the Flows Agent *orchestration* layer (see ElevenCreative Flows Agent, June 2026) into **acoustic-scene synthesis** — spatial/environmental realism was previously outside the TTS product and required post-production, so it competes with DAW-native and audio-effects tooling rather than only voice-cloning rivals. The API surface on panning signals these effects are composable programmatically, not just a UI affordance. Related: [[concepts/llm-voice]], [[concepts/speech-audio-asr-tts-voice]], [[concepts/multimodal]], [[concepts/ai-for-customer-and-voice-work]].

**Source:** [[raw/articles/2026-12-07_elevenlabs_introducing-audio-effects]]

## Eleven Dubbing v2.5 — first dubbing model that can sing (Dec 15, 2026)

ElevenLabs shipped **Eleven Dubbing v2.5**, claimed as **the first dubbing model that can sing** — it carries a performance (narration, songs, dramatic delivery, disclaimers) across **90+ languages** while keeping the original speaker recognizable and the emotion of the source performance. Vendor-reported deltas vs Eleven Dubbing v2:

- **Word error rate −60%** (dubbed audio follows the translated script more closely)
- **Undubbed segments −64%** (fewer gaps where speech stays in the source language)
- **Duplicated voiceover −96%**
- **Source accent leakage −51%**
- Mix-level improvements: sharper loudness, timing aligned with the original audio

Launch customers: **Vimeo, monday.com, eToro**. Full-mix input/output through the Dubbing API. Wiki significance: singing capability pushes dubbing from *dialogue localization* into *music-ad and branded-content localization* — the last dubbing niches (jingles, vocal music beds, spoken disclaimers) previously required re-recording per market. Metrics are internal evaluations (see the vendor-benchmark caveat pattern). Related: [[concepts/llm-voice]], [[concepts/speech-audio-asr-tts-voice]].

**Source:** [[raw/articles/2026-12-15_elevenlabs_eleven-dubbing-v2-5]]

## ElevenAgents Architect upgrade: self-improving mode, goals, scheduled reports (Dec 14, 2026)

Architect — the "AI teammate" that builds and improves ElevenAgents deployments — gained three capabilities that move it from *ask-driven* to *goal-driven*:

- **Self-improving mode**: set a goal (e.g. higher resolution rate); Architect analyzes agent activity in the background, groups findings into opportunities, drafts a proposal per opportunity, **tests proposed changes in simulated conversations** before surfacing them; the team reviews, then A/B tests or rolls out in production, and Architect moves to the next opportunity autonomously.
- **Scheduled reports with attached next steps**: brief it once ("what are our customers' biggest pain points this month?"), run ad hoc or on schedule; each report lands in the inbox **with proposed changes attached**.
- **Out-of-conversation improvement**: proposals extend beyond the chat window (post-resolution experience, campaign/routine suggestions per conversation).

First-party dogfood datapoint: ElevenLabs' own two-person support engineering team runs an agent handling **30,000+ tickets/month**, shipped **260 updates since August**, and the agent resolved **68% of tickets end-to-end last month**; KPN (Dutch telecom) uses Architect for improvement-opportunity discovery. The goal→propose→simulate→A/B→rollout loop is the voice-agent instance of the continuous self-improvement pattern ([[concepts/self-evolving-agents]]); the simulate-before-ship gate is the safety-relevant piece. Related: [[concepts/ai-for-customer-and-voice-work]], [[concepts/security-and-governance/agent-safety-interventions]].

**Sources:** [[raw/articles/2026-12-15_elevenlabs_new-in-elevenagents-architect]], [[raw/articles/2026-12-15_elevenlabs_qida]] (Qida caregiver case-study metrics on the [[queries/qida-elevenlabs-case-study]] query page)

**Source:** [[raw/articles/2026-12-15_elevenlabs_elevenlabs-bengaluru-office-karnataka-mou]] — ElevenLabs opened its **first India office (Bengaluru)** with a second MOU signed with the Government of Karnataka (India is its second-largest market outside the US); government-partnership expansion follows the government-voice-agents thesis above.

## Related
- [[entities/openai]] — Competitor via GPT-4o voice and TTS capabilities
- [[entities/anthropic]] — Competitor in enterprise AI agent space
- [[entities/nvidia]] — Investor and partner; provides GPU infrastructure
- [[entities/runwayml]] — Fellow AI creative-workflow competitor (Runway Gen-3/Gen-4.5 video models)
