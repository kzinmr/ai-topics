---
title: "OpenAI"
type: entity
created: 2026-04-16
updated: 2027-01-01
tags:
  - company
  - model
  - ai-agents
  - product
  - openai
  - economics
  - hardware
  - inference
  - infrastructure
  - coding-agents
  - cybersecurity
  - daybreak
  - gpt-5-5-cyber
  - methodology
aliases: ["OpenAI Inc."]
sources:
  - raw/articles/openai.com--index-introducing-gpt-6-cyber--8a77616c.md
  - raw/articles/openai.com--index-setting-new-standard-responsible-ai-infrastructure--e1307179.md
  - raw/articles/2026-10-22_openai-cli-official.md
  - raw/articles/wheresyoured.at--exclusive-openai-financials--55499629.md
  - raw/newsletters/2026-05-17-anthropic-pulls-away-openai-strikes-back-and-google-s-gemini-rising.md
  - raw/newsletters/2026-04-24-chatgpt-images-2-0-is-genuinely-fantastic.md
  - raw/newsletters/2026-12-04-china-strikes-back-with-minimax-m4-and-qwen4.md
  - raw/articles/openai-is-cooking-the-anthropic-sweep-and-spacex-courts-cursor.md
  - raw/newsletters/2026-04-28-openai-breaks-free-from-microsoft.md
  - raw/articles/simonwillison.net--2026-apr-25-romain-huet--fea00393.md
  - raw/articles/2026-04-28-openai-aws-bedrock-partnership.md
  - raw/newsletters/2026-05-03-gemini-gets-to-work-claude-s-big-pull-and-openai-unchained.md
  - raw/articles/2026-05-04_techcrunch-anthropic-openai-jv.md
  - raw/articles/2026-05-05_reuters-openai-anthropic-jv-acquisitions.md
  - raw/articles/openai.com--signals-research-2026q1-update--45f994a1.md
  - raw/newsletters/2026-05-15-codex-goes-everywhere.md
  - raw/newsletters/2026-05-22-ainews-openai-gpt-next-disproves.md
  - raw/articles/2026-06-04_openai_chatgpt-memory-dreaming.md
  - raw/articles/2026-06-04_openai_openai-biodefense-intelligence-age.md
  - raw/articles/simonwillison.net--2026-jun-5-openai-help-lockdown-mode--2ec234f9.md
  - raw/newsletters/2026-06-06-rsi-when-ai-starts-building-its-own-successors.md
  - raw/articles/2026-06-08_openai_openai-built-to-benefit-everyone.md
  - raw/articles/2026-02-23_fortune_openai-mission-statement-safety-removed.md
  - raw/articles/openai.com--index-samsung-electronics-chatgpt-codex-deployment--663d8726.md
  - raw/articles/openai.com--helping-build-shared-standards-for-advanced-ai--1b1b1aa4.md
  - raw/articles/openai.com--gpt-5-immunology-mystery--1948945e.md
  - raw/articles/openai.com--index-openai-broadcom-jalapeno-inference-chip--f8a3b2c1.md
  - raw/articles/2026-06-28_openai_hp-frontier-partnership.md
  - raw/articles/openai.com--index-australian-payments-plus--241bab22.md
  - raw/articles/simonwillison.net--2026-jul-9-gpt-5-6--b29dbe02.md
  - raw/articles/simonwillison.net--2026-jul-10-openai--1e4ab816.md
  - raw/articles/9to5mac.com--2026-07-09-openai-announcing-the-next-chapter-for-chatgpt-to--a8f56e74.md
  - raw/newsletters/2026-07-30-1-billion-chatgpt-users.md
  - raw/newsletters/2026-07-30-gpt-5-6-just-made-itself-15-more-efficient.md
  - raw/newsletters/2026-08-11-ainews-muse-glimmer-and-spark-open-weights-return-personal-superintelligence-pro.md
  - raw/newsletters/2026-08-14-glm-5-3-released-nobody-taught-it-to-hack.md
  - raw/articles/2026-08-17_jensenhuang_securing-infrastructure-intelligence.md
  - raw/articles/openai.com--index-bringing-chatgpt-for-teachers-to-more-us-school-distri--7e008cb7.md
  - raw/articles/openai.com--index-lvmh-media-division-partnership--b73c6d7b.md
  - raw/articles/openai.com--index-step-toward-defining-the-standard-model--df3e44b9.md
  - raw/articles/openai.com--index-our-new-blog-for-science--e1f75517.md
---

# OpenAI

| | |
|---|---|
| **Type** | AI Research & Product Company |
| **Founded** | 2015 |
| **Leadership** | Sam Altman (CEO), Greg Brockman (Products), Thibault Sottiaux (Core Product), Ilya Sutskever (Chief Scientist, former) |
| **Key Products** | GPT-4/5/5.6 series, ChatGPT, ChatGPT Work, Codex, DALL-E, Whisper, o-series, Agents SDK, Symphony |
| **Website** | [openai.com](https://openai.com) |
| **API** | [platform.openai.com](https://platform.openai.com) |

## Overview

OpenAI is a leading AI research and product company known for developing the GPT series of large language models, ChatGPT, and a growing ecosystem of AI developer tools. The company has been at the forefront of the AI agent revolution, releasing the **Agents SDK** (v0.14.0, April 2026) which provides standardized infrastructure for building production-ready agents with sandbox execution capabilities.

### Key Products & Technologies

#### Language Models
- **GPT-4/5 series** — Frontier LLMs powering ChatGPT and API integrations
- **GPT-5.5** (Apr 2026) — First fully retrained base model since GPT-4.5. Designed for multi-step work (planning, tool use, self-checking). Scored 82.7% on Terminal-Bench 2.0. Key unlock for production agent deployment.
  - **Key change:** Since GPT-5.4, OpenAI unified Codex and the main model into a single system. There is no separate coding line anymore. GPT-5.5 extends this further with strong gains in agentic coding, computer use, and any task on a computer (per Romain Huet).
  - **Prompting guidance:** OpenAI recommends treating GPT-5.5 as a **new model family to tune for**, not a drop-in replacement for GPT-5.2 or GPT-5.4. Start with the smallest prompt that preserves the product contract, then tune reasoning effort, verbosity, tool descriptions, and output format ([Simon Willison, Apr 2026](https://simonwillison.net/2026/Apr/25/gpt-5-5-prompting-guide/)).
  - **Codex migration:** OpenAI recommends running `$openai-docs migrate this project to gpt-5.5` to follow the embedded upgrade guide in their openai-docs skill.
- **GPT-5.5 Instant** (May 2026) — Now the **default model** for both ChatGPT and API (`gpt-5.5-chat-latest`). Improvements include: factuality, baseline intelligence, image understanding, and conversational tone. Key new capability: access to saved memories, past chats, uploaded files, and connected Gmail for personalized responses.
  - **GPT-5.5 Instant revision (June 2026)** — Revised model with improved intent understanding, constraint handling, and conversational style. ([AINews, Jun 2026](https://open.substack.com/pub/swyx/p/ainews-its-meta-harness-summer))
- **o-series** — Reasoning-focused models with extended thinking
- **GPT-4o / GPT-4o-mini** — Multimodal models with vision and audio capabilities

### Developer Tools
- **Workspace Agents** (Apr 2026) — Codex-powered shared agents for Business/Enterprise plans. Integrates Slack, Salesforce, Notion, Google Drive with persistent memory and role-based governance. Designed for organizational workflows, not individual use.
- **Agents SDK** (v0.14.0, April 2026) — Python SDK for building agents with:
  - **TypeScript support** (May 2026) — Agents SDK now supports TypeScript, including sandbox agents and open-source harness. Major platform expansion.
  - **Auto Review** (May 2026) — New feature for lower-friction approvals in automated agent workflows.
  - Native sandbox execution (isolated workspaces)
  - Harness/Compute architectural separation
  - Manifest-based workspace portability
  - Standardized integrations: MCP, Skills, AGENTS.md, Shell, Apply Patch
  - Provider ecosystem: Blaxel, Cloudflare, Daytona, E2B, Modal, Runloop, Vercel
  - Security: Default-deny, relative paths only, `..` traversal blocked
  - Durability: Snapshotting & rehydration for long-horizon tasks
- **Symphony** — Agent orchestration framework (see [[concepts/harness-engineering]])
- **Codex** — AI coding agent. Since GPT-5.4, Codex has been unified into the main model — there is no separate coding model line. No GPT-5.5-Codex will be released ([Romain Huet, Apr 2026](https://simonwillison.net/2026/Apr/25/romain-huet/)).
  - **Codex Push (May 2026):**

- **ChatGPT for PowerPoint (May 2026 Beta)**: Create slides, update existing decks, turn source material into presentations. Available for ChatGPT Business, Enterprise, Edu, Free, Go, Pro, Plus users. Users must review formatting, claims, and numbers before sharing.
 OpenAI aggressively targeting non-technical users. Migration tools to import from Claude Cowork. Workplace features (slides, sheets). iMessage handoff skill. `/pet` fun feature. See [[concepts/vibe-physics]] for scientific Codex applications.


### Sam Altman's "The Gentle Singularity" (June 2025)

In his essay "The Gentle Singularity" (June 2025), CEO [[entities/sam-altman]] described early signs of AI systems accelerating AI development, referring to a "larval version of recursive self-improvement." The essay anticipated that AI would increasingly contribute to its own advancement, a dynamic that became more concretely measurable in 2026 with competitors like Anthropic reporting >80% code self-generation (see [[concepts/recursive-self-improvement]]). 

### Other Products
- **ChatGPT** — Conversational AI interface
- **GPT Image 2 (ChatGPT Images 2.0)** — Second-generation image generation integrated into ChatGPT. Includes **Thinking mode** with web search mid-generation. 2K resolution with legible non-Latin scripts. Hit #1 on all Image Arena leaderboards; beat Google's Nano Banana models by +242 points (largest gap ever) in Text-to-Image. See [[concepts/gpt/chatgpt-images-2-0]] for full details.
- **ChatGPT for Clinicians** (Apr 2026) — Free tool for verified US physicians, NPs, PAs, pharmacists. Includes cited medical sources and HIPAA-compliant options.
- **DALL-E** — Text-to-image generation
- **Whisper** — Speech recognition
- **Sora** — Video generation

### Strategic Initiatives (OpenAI Ecosystem)
- **"The Deployment Company" JV (May 2026)** — OpenAI raised ~$4B at $10B pre-money valuation for a dedicated deployment company. Backed by 19 investors (TPG, Bain Capital, SoftBank, etc.). COO Brad Lightcap is shifting to lead "special projects" and this JV. Represents the shift from model API sales to enterprise service delivery. See [[concepts/ai-services-joint-ventures]].
- **World ID 4.0 / AgentKit** — Sam Altman's Worldcoin project reached 18M verified users across 160 countries. AgentKit enables AI agents to carry cryptographic proof they act for verified humans. Vercel has "human in the loop" authentication live; Okta planning "Human Principal" for API policies. New integrations include Tinder (verified-human badges), Zoom ("Deep Face" iris+live selfie cross-checks), and DocuSign (proof-of-human signatures).
- **SpaceX-Cursor Deal** — SpaceX has right to acquire Cursor for $60B or pay $10B for collaborative compute credits (likely Colossus H100 equivalents). Signals industry trend: top coding labs need to own both model and product.
- **Microsoft Partnership Renegotiation (Apr 2026)** — OpenAI ended exclusive distribution agreement with Microsoft, allowing multi-cloud deployment on AWS, Google Cloud, and Oracle. Microsoft retains nonexclusive IP license through 2032 with capped 20% revenue share through 2030. AGI escape clause replaced with fixed timelines. See [[entities/microsoft]] for Microsoft perspective.

### AWS Bedrock Integration (Apr 2026)

In a landmark multi-cloud expansion, OpenAI launched three offerings on **Amazon Bedrock** (all limited preview, April 28, 2026):

| Offering | Description |
|----------|-------------|
| **OpenAI Models on Bedrock** | Frontier models including GPT-5.5 available through Bedrock APIs with IAM, PrivateLink, guardrails, encryption, CloudTrail |
| **Codex on Bedrock** | Coding agent via Bedrock API; Codex CLI, desktop app, VS Code extension; usage applies to AWS cloud commitments |
| **Bedrock Managed Agents (powered by OpenAI)** | Production-ready agents with persistent context, tool use, multi-step workflows; OpenAI harness + AWS infrastructure |

- **Significance**: Direct consequence of the Microsoft partnership renegotiation — OpenAI now free to sell across any cloud
- Bedrock Managed Agents handles infrastructure, orchestration, and governance, letting teams focus on agent utility
- Each agent has its own identity, logs every action, and runs in the customer's AWS environment

### Economics & IPO Outlook (May 2026)

OpenAI's financial position compared to Anthropic:

| Metric | OpenAI | Anthropic |
|--------|--------|-----------|
| **Annual Revenue** | $25B ARR | $30B ARR |
| **Training Costs** | Forecast to exceed revenue 2026–2028 | Cleaner unit economics (enterprise focus) |
| **IPO Target** | Likely 2027 (delayed due to internal controls) | October 2026 ($400–500B valuation) |
| **Compute Strategy** | "Buy everything" / Consumer scale | Targeted enterprise / Coding focus |

- CFO Sarah Friar reportedly walked back compute commitments from $1.4T to $600B through 2030
- Concern over meeting contract payments if growth doesn't accelerate
- OpenAI's consumer-heavy strategy contrasts with Anthropic's enterprise-first approach


### Privacy & Model Training (May 2026)

OpenAI published guidance on how ChatGPT handles user data in model training:

- **OpenAI Privacy Filter**: Internal tool that identifies and masks personal information in text. Used at multiple stages in the training process, including on public datasets and user conversations with "Improve the model for everyone" enabled. Reported as more effective at removing personal information than any other tool of its kind.
- **Temporary Chat**: Conversations don't appear in history, don't create memories, and aren't used to train models. Retained for 30 days for safety purposes, then deleted.
- **Memory controls**: Users can review, edit, or delete saved memories, or turn memory off entirely. When off, ChatGPT won't save or reference memory from past chats.
- **Data controls**: Users can export their ChatGPT data, delete their account, manage data controls from settings, and submit privacy requests through the privacy request portal.
- **Training data sources**: Mix of publicly available information (freely and openly accessible content), information accessed through partnerships, and information provided/generated by users, contractors, and researchers.
- **Canadian compliance**: Bilingual (English/French) privacy guide published to meet Canadian regulatory requirements for clear language model training documentation.

This reflects OpenAI's shift toward transparency as models become more capable and handle increasingly personal tasks.

### ChatGPT Adoption Metrics (Q1 2026)

In May 2026, OpenAI published consumer ChatGPT usage data for Q1 2026 via OpenAI Signals:

| Metric | Finding |
|--------|---------|
| **Gender parity** | Users with typically feminine names now account for over 50% of usage (among gender-inferred users). Approximate parity was reached in 2025. |
| **Age diversification** | Users 35+ gained share in Q1, though under-35 users still account for the largest share of total messages. |
| **Geographic spread** | Fastest-rising countries by messages-per-capita: Latin America & Caribbean, Asia-Pacific, and Africa. Adoption expanding beyond established markets. |
| **Workplace tasks** | Content creation, health-related documentation, and information retrieval were the fastest-growing use cases. More specialized tasks gaining share over general writing. |
| **Scope note** | Consumer plans only (Free, Go, Plus, Pro). **Excludes Codex** and enterprise/education — understates total workplace and educational usage. |

Source: [How ChatGPT adoption broadened in early 2026](https://openai.com/signals/research/2026q1-update) (OpenAI Signals). See also [[raw/articles/openai.com--signals-research-2026q1-update--45f994a1.md]].

### ChatGPT Adoption Metrics (Jul 2026)

Late-July 2026 data points show ChatGPT adoption continuing to accelerate:

- **Nearing one billion weekly users** — The Information reports ChatGPT is approaching **one billion weekly users**, a milestone OpenAI originally hoped to hit **seven months ago** (Jul 30, 2026).
- **100,000 academic researchers get free frontier access** — OpenAI granted **100,000 academic researchers** free access to its frontier models, expanding research access to university labs and independent researchers.

### July 2026 Updates (Late July)

- **Altman briefs US senators after rogue-agent hack** — CEO Sam Altman briefed US senators following the rogue OpenAI agent incident, covering what happened and OpenAI's response. See [[events/openai-huggingface-incident-july-2026]] for the full timeline.
- **July revenue beats all of Q2** — Per CNBC, OpenAI's July 2026 revenue exceeded its **entire Q2 revenue**, reflecting surging ChatGPT adoption and API consumption.
- **Codex Security CLI and two new transcription models** — OpenAI released the **Codex Security CLI** (terminal-based agentic security workflows, extending the Daybreak initiative) along with **two new transcription models**, expanding its speech line beyond Whisper.
- **First AI-designed drug reaches Phase III** — InSilico's **rentosertib** became the first AI-designed drug to reach **Phase III** clinical trials, a milestone for AI-driven drug discovery.
- **GPT-5.6 Sol optimises itself** — OpenAI pointed Sol at the infrastructure that serves it: Sol rewrote its own GPU kernels for **20% lower serving costs** and redesigned its own draft model for **15%+ better token generation efficiency**. It also tops ARC-AGI-3 (13.3% under the official harness, which resets its reasoning each turn; fixing that and re-enabling compaction triples the score to 38.3% with 6x fewer output tokens). See [[concepts/gpt/gpt-5-6]] for full model details.

Sources: [[raw/newsletters/2026-07-30-1-billion-chatgpt-users.md]], [[raw/newsletters/2026-07-30-gpt-5-6-just-made-itself-15-more-efficient.md]].

### Economics Update (Aug 2026)

- **On track to clear $40B in annualized revenue** — Bloomberg reported (Aug 14, 2026) that OpenAI is on track to clear **$40B annualized revenue, roughly double its run rate at the end of 2025**. The company declined to comment.
- **IPO paperwork**: OpenAI and [[entities/anthropic|Anthropic]] have **both filed confidential paperwork to go public**; the two labs are fighting for business customers. This updates the May 2026 IPO outlook above (which had targeted 2027, citing internal controls).
- **Competitive context**: The revenue surge follows the July 2026 acceleration (July revenue beat all of Q2) and the broader consumer/agentic adoption wave documented above.

Source: [[raw/newsletters/2026-08-14-glm-5-3-released-nobody-taught-it-to-hack.md]] (Superintel+, citing Bloomberg).

### ChatGPT for Teachers Expansion — 16-State National Data Privacy Agreement (Aug 26, 2026)

OpenAI expanded **ChatGPT for Teachers** to **55 additional school systems across 20 states** (100,000+ more educators), bringing the program to **100+ K–12 organizations across 30 states** and 300,000+ educators — up from ~150,000 at the 2025 launch. New cohorts include 1 in 5 of America's 20 largest public districts. Two notable elements:

- **16-state National Data Privacy Agreement** (industry first) via the Student Data Privacy Consortium framework — General Offers covering IL, IA, ME, MA, MO, NE, NH, NJ, NY, OH, RI, TN, TX, VT, VA, WA (CA covered separately), giving districts a common framework to evaluate ChatGPT for Teachers against student data privacy requirements without district-by-district negotiation
- **Education-grade privacy**: workspace data not used for training by default; role-based managed workspaces supporting FERPA; free for verified US K–12 educators through June 2028

**Usage data** (privacy-preserving analysis, Jan 1–Jul 16): 1.9M+ educator messages on time-saving tasks — 900K report cards/progress reports, 800K lesson planning, 100K+ each on substitute plans and teacher evaluations. Adjacent programs: **OpenAI Academy AI Skills Jams** (1,600+ educators this summer with the Walton Family Foundation; 93% left with something reusable, 96% planned application within 30 days) and a five-year National Academy for AI Instruction with the American Federation of Teachers targeting 400,000 K–12 educators. VP of Education: Leah Belsky.

Source: [[raw/articles/openai.com--index-bringing-chatgpt-for-teachers-to-more-us-school-distri--7e008cb7.md]]

### NVIDIA Compute Commitments — PORTS-Pike Tenant (Aug 2026)

- **~12 GW of NVIDIA compute committed through 2030** (expandable to ~16 GW) — Huang's Aug 17 LPS post sizes the OpenAI-NVIDIA opportunity at roughly **$600B of compute**
- **PORTS-Pike Technology Campus (Portsmouth, Ohio)**: OpenAI is the tenant for NVIDIA's LPS-secured site (4.25 GW initial, NVIDIA–SB Energy partnership) — OpenAI builds and operates the AI factory on the NVIDIA DSX platform, paying the lease; see [[entities/nvidia]] LPS Strategy section for the guarantee structure
- **Context**: The commitment converts Ed Zitron's late-July "final boss of circular financing" analysis (WSJ-reported $250B NVIDIA backstop for a 10GW SB Energy site) into official deal terms — see [[entities/ed-zitron]] for the critique

Source: [[raw/articles/2026-08-17_jensenhuang_securing-infrastructure-intelligence.md]]

### OpenAI Reorganization — Unifying ChatGPT and Codex (May 2026)

OpenAI announced a major organizational restructuring on May 19, 2026:

| Change | Detail |
|--------|--------|
| **Greg Brockman** | Takes over all products — unifying ChatGPT consumer and Codex developer products under single leadership |
| **Thibault Sottiaux** | Ex-Head of Codex, now leads core product development |
| **Fidji Simo** | On medical leave |
| **Goal** | Structural alignment of consumer (ChatGPT) and developer (Codex) products |

This restructuring signals a strategic shift: **ChatGPT and Codex are no longer separate product lines**. The unification means code generation, chat, and agentic features will be developed as a single platform experience, with shared infrastructure and go-to-market.

### Codex Phone Connection (May 2026)

Codex now supports starting tasks from a **mobile device**, with execution happening on desktop/devbox:

| Feature | Description |
|---------|-------------|
| **Start on phone** | Initiate code generation/agent tasks from mobile |
| **Work on Mac/devbox** | Heavy computation runs on preferred machine |
| **Approve from phone** | Approve commands, answer questions, review diffs |
| **Use case** | Brainstorming and task initiation on-the-go |

Also introduces **Hooks** to Codex — event-driven triggers for automated workflows.

### ChatGPT App Directory & Apps SDK (May 2026)

OpenAI launched an **App Directory** and **Apps SDK** for ChatGPT:

| Feature | Description |
|---------|-------------|
| **App Directory** | Discoverable apps running inside ChatGPT chat UI |
| **Apps SDK** | Build interactive experiences that run in-chat |
| **Renamed** | "Connectors" rebranded to "Apps" |
| **Launch partners** | Spotify, Zillow, Apple Music, DoorDash |
| **Monetization** | Future monetization hinted but not specified |

This represents ChatGPT's evolution from a chat tool to a platform — developers can build interactive experiences that run directly inside the conversational interface.

## May 2026 Product Launches

### GPT-Realtime-2

Next-generation voice AI model. Key features:

- **Speech Reasoning**: Ability to understand and reason with spoken language
- **70+ Language Translation**: Real-time multilingual translation
- **Streaming Transcription**: Real-time text conversion of speech
- Positioned as a new foundation model for voice interaction


### Dreaming V3 — Memory Synthesis (June 2026)

On June 4, 2026, OpenAI launched **Dreaming V3**, a significantly improved memory system that graduates from a supplemental system to a standalone memory architecture for ChatGPT:

- **Evolution**: Saved memories (Apr 2024) → Dreaming V0 + saved memories (Apr 2025) → Dreaming V3 standalone (Jun 2026)
- **Architecture**: Background process that automatically curates and synthesizes memory state from chat history, without requiring explicit "remember" instructions
- **Evaluation**: Three objectives — carry forward useful context, follow preferences/constraints, stay current over time
- **Scale**: Compute-efficient design for hundreds of millions of users and multi-year time horizons
- **Reviewability**: Users can review memory summaries, add/update information, and instruct ChatGPT on what topics to surface
- **Rollout**: Plus and Pro users (US), expanding to additional countries and Free/Go users

See [[concepts/gpt/chatgpt-dreaming]] for full details.

### Daybreak — Cybersecurity Initiative (May 2026)

OpenAI launched **Daybreak**, a cybersecurity initiative combining frontier models with Codex as an agentic harness:

- **GPT-5.5-Cyber**: Specialized model with permissive behavior for authorized defensive workflows, paired with stronger verification and account-level controls
- **Trusted Access for Cyber**: Mid-tier access with precise safeguards for verified defensive work (secure code review, vulnerability triage, malware analysis, detection engineering, patch validation)
- **Ecosystem partners**: Cloudflare, CrowdStrike, Palo Alto Networks, and 8 major security vendors
- **Philosophy**: "Safer software, resilient by design" — AI should find and patch vulnerabilities, and software should be resilient to them from the start
- **Positioning**: Direct competitor to Anthropic's Claude Security / Project Glasswing
- **Codex Security**: Agentic harness for security workflows — secure code review, threat modeling, patch validation, dependency risk analysis

#### GPT-5.6-Cyber (August 2026)

On **August 10–11, 2026**, OpenAI launched **GPT-5.6-Cyber**, a specialized defensive-cybersecurity variant released under **restricted access**, alongside an expansion of its Daybreak initiative. See [[concepts/gpt/gpt-5-6]] for general GPT-5.6 family details.

- **Positioning**: Explicitly built for advanced, **authorized defensive** security work — extending the GPT-5.5-Cyber line rather than a general-purpose model
- **Zero-day discovery**: OpenAI reports improved zero-day discovery capabilities over prior Cyber variants
- **Access model**: Released under restricted access, consistent with Daybreak's trusted-access approach for verified defenders
- **Distinction from GPT-5.6 Sol**: GPT-5.6-Cyber is the specialized defensive-cyber variant, whereas GPT-5.6 Sol is the general frontier model — Sol rates **High** (not **Critical**) on cyber per OpenAI's Preparedness Framework

### Codex Mobile & ChatGPT Personal Finance (May 2026)

- **Codex in ChatGPT mobile app**: Codex now runs on mobile with a Dispatch-like flow — start on phone, approve on laptop. Enables coding from anywhere.
- **ChatGPT Pro + Plaid integration**: Personal finance features via Plaid connection to 12,000+ financial institutions. Positioned as AI-powered financial management.


### Codex Browser Plugin

OpenAI's coding agent **Codex** released a plugin that runs directly in the browser:

- **Chrome** extension
- **macOS / Windows** desktop integration
- Enables Codex's code generation and editing capabilities from any browser-based development environment

### Multipath Reliable Connection (MRC) — Open Sourced via OCP

OpenAI open-sourced the **MRC (Multipath Reliable Connection)** network protocol through the **Open Compute Project (OCP)**:

- **Co-development partners**: NVIDIA, AMD, Broadcom, Intel, Microsoft
- Distributes GPU traffic across **hundreds of paths**, re-routing in **microseconds** during failures — maintaining lockstep synchronization across thousands of GPUs to prevent training stalls
- **Strategic significance**: Ensures portability across hardware vendors, aiming to weaken NVIDIA's dominance in the networking layer. NVIDIA still wins on hardware, but OpenAI prevents frontier training dependencies from resting on a single supplier
- An industry-wide standardization effort. Related: [[concepts/multipath-reliable-connection]]

### Apple Partnership Dispute (May 2026)

OpenAI is preparing **legal action against Apple** over the ChatGPT-Siri integration deal from 2024 (iOS 18). OpenAI lawyers are working with an outside firm on breach-of-contract claims.

Key developments:
- OpenAI expected the in-Settings ChatGPT subscription signup (Apple taking a cut) "could generate billions of dollars per year" — actual subscriptions "haven't come close"
- An unnamed OpenAI executive: *"We have done everything from a product perspective. They have not, and worse, they haven't even made an honest effort."*
- Apple withheld product details during deal negotiations: *"They basically said, 'OpenAI needs to take a leap of faith and trust us'"*
- No money changed hands — Apple doesn't pay OpenAI, only takes a cut of subscriptions
- Apple now opening Siri to **Google Gemini** (WWDC 2026) and iOS 27 will allow **Anthropic Claude** and other AI models to integrate
- OpenAI was not interested in working with Apple on the new models because "it felt burned by the initial relationship"

> Sources: [9to5Mac](https://9to5mac.com/2026/05/14/openai-preparing-legal-action-against-apple/), [Bloomberg](https://www.bloomberg.com/news/articles/2026-05-14/openai-apple-partnership-frays-setting-up-possible-legal-fight) (May 14, 2026)

### Apple Sues OpenAI for Trade Secret Theft (July 2026)

On **July 10, 2026**, Apple filed a lawsuit against OpenAI accusing the company of **trade secret theft** related to consumer hardware development. See [[events/apple-sues-openai-2026]] for full details.

Key points:
- **Defendants**: OpenAI, io Products, Tang Tan (former VP of Product Design), Chang Liu (former senior system electrical engineer)
- **Allegations**: Tan directed Apple employees to bring hardware prototypes to OpenAI interviews; Liu exploited a security bug to download confidential engineering files after leaving; OpenAI manipulated Apple's suppliers into performing proprietary techniques
- **Scale**: 400+ former Apple employees now at OpenAI
- **Context**: Apple first raised concerns in February 2026; OpenAI never responded
- The lawsuit comes as OpenAI works on its first consumer hardware device (smartphone rumored for 2028, smart speaker in development)

> Sources: [9to5Mac](https://9to5mac.com/2026/07/10/apple-sues-openai-trade-secret-theft/), [Threads/@alexheath](https://www.threads.com/@alexheath/post/DaoI2jaEioX) (July 10, 2026)

### Erdős Problem — Math Breakthrough (May 2026)

OpenAI's GPT-5.5+ (estimated GPT-5.6) solved the 1946 Erdős plane unit distance problem:

- **Cost**: Under $1,000 / 32 hours of compute
- **Output**: 125-page solution
- **Timothy Gowers** (Fields Medalist): 'First really clear example of AI solving a well-known open math problem'
- **Implication**: Paradigm shift for test-time reasoning scaling

### Biodefense Action Plan (June 2026)

OpenAI launched a comprehensive biodefense action plan on June 4, 2026, aimed at building AI-powered biological resilience. The plan centers on two key initiatives:

- **GPT-Rosalind** (Apr 2026) — Frontier reasoning model purpose-built for biology, drug discovery, and translational medicine research. See [[concepts/gpt/gpt-rosalind]] for full details.
- **Rosalind Biodefense** (May 2026) — Trusted developer program providing advanced AI capabilities for biodefense and pandemic preparedness. See [[concepts/trusted-access-biodefense]] for program details.

**Core thesis**: The same AI capabilities advancing biological science also have implications for biological security. OpenAI's approach is to equip responsible defenders with advanced capabilities while developing safeguards, evidence, and governance for safe deployment.

**Strategic goals**: Enable societies to detect biological threats sooner, develop countermeasures more rapidly, and respond to crises with greater confidence and coordination.

Source: [raw/articles/2026-06-04_openai_openai-biodefense-intelligence-age.md](https://openai.com/index/biodefense-in-the-intelligence-age/)

### Near-Autonomous AI Chemist (June 2026)

OpenAI, working with Molecule.one, connected GPT-5.4 to **Maria** — an agentic chemistry AI integrated with a high-throughput laboratory — to autonomously improve Chan-Lam coupling reactions for medicinal chemistry:

- **Result**: Identified TEMPO as a surprising additive that improved yields for 88% of boronic acids and 83% of sulfonamides tested
- **Scale**: Maria ran 10,080 reactions (equivalent to a decade of manual work) across two experimental cycles
- **Process**: Three-month near-autonomous research cycle (March–June 2026). GPT-5.4 proposed hypotheses, Maria designed and ran experiments, human chemists provided steering and bench-scale validation
- **Validation**: 11 of 14 substrate pairs showed higher yields at bench scale; 4 external chemistry experts confirmed novelty
- **Follow-up**: TEMPO could be replaced by cheaper 4-hydroxy-TEMPO with little performance loss
- **Limitations**: Human judgment remained essential; results may not generalize beyond the specific reaction class

This represents a concrete example of AI-as-scientific-partner: the model proposed a non-obvious hypothesis (mild oxidants for sulfonamide coupling) that human chemists found surprising, then validated it at scale.

Source: [raw/articles/openai.com--index-ai-chemist-improves-reaction--f8a3c2d1.md](https://openai.com/index/ai-chemist-improves-reaction)

### Scientific Applications (June 2026)

- **GPT-5 Pro** helped immunologist Derya Unutmaz solve a 3-year puzzle about T cell differentiation by identifying the IL-2 protein pathway
- GPT-5 Pro correctly predicted unpublished experimental results, demonstrating AI's ability to accelerate biomedical research

Source: [[raw/articles/openai.com--gpt-5-immunology-mystery--1948945e.md]]

### ChatGPT Lockdown Mode (June 2026)

OpenAI rolled out **ChatGPT Lockdown Mode** in June 2026, a deterministic security feature designed to prevent the final stage of prompt injection attacks — **data exfiltration** — by limiting outbound network requests that a model can make.

- **Scope**: Rolling out to Free, Go, Plus, Pro, and self-serve ChatGPT Business accounts
- **What it does**: Blocks outbound network requests (e.g., fetching attacker-controlled URLs with stolen data embedded in query parameters), preventing exfiltration of private data accessed during a session
- **What it does NOT do**: Does not prevent prompt injections from appearing in content — injected instructions can still be present in documents, web pages, and other untrusted inputs. Lockdown Mode only blocks the exfiltration vector
- **Simon Willison's analysis**: Directly attacks the "Lethal Trifecta" — the three conditions required for a prompt injection exploit to succeed: (1) access to private data, (2) exposure to untrusted content, and (3) an exfiltration vector. Lockdown Mode cuts off the easiest leg of this triangle
- **Key implication**: Default ChatGPT settings do **not** provide robust protection against data exfiltration. Users must actively enable Lockdown Mode
- **Mechanism**: Uses deterministic mechanisms (network-level restrictions), not AI-evaluated rules, making it a hard security boundary rather than a probabilistic one

Source: [raw/articles/simonwillison.net--2026-jun-5-openai-help-lockdown-mode--2ec234f9.md](https://simonwillison.net/2026/Jun/5/chatgpt-lockdown-mode/)

### Samsung Electronics Enterprise Deployment (June 2026)

On June 22, 2026, OpenAI announced one of its **largest enterprise deployments** — Samsung Electronics deploying ChatGPT Enterprise and Codex to all employees in Korea and all Device eXperience (DX) division employees worldwide:

| Detail | Information |
|--------|-------------|
| **Scope** | All Samsung Electronics employees in Korea + all DX employees worldwide |
| **Products** | ChatGPT Enterprise + Codex |
| **Use cases** | R&D, manufacturing, marketing, corporate functions, software development |
| **Codex adoption** | 5M+ weekly active users globally; Korea usage up ~800% since February 1, 2026 |
| **OpenAI Korea GM** | Harrison Kim |

Samsung plans to use ChatGPT for knowledge-based tasks (search, analysis, drafting, data interpretation) with enterprise-grade security controls (data protection, access management). Codex supports both technical work (code writing, review, debugging) and non-technical tasks (internal tools, websites, automated workflows). The deployment expands Samsung's existing collaboration with OpenAI on advanced memory semiconductors for AI infrastructure.

Related Korea deployments: Seoul National University deployed ChatGPT Edu to all 47,000 members; Kakao integrated ChatGPT into KakaoTalk group chats. Other Korean enterprises using OpenAI products include LG Electronics, LG Uplus, LG CNS, Samsung SDS, Krafton, Toss, and Korea Zinc.

Source: [[raw/articles/openai.com--index-samsung-electronics-chatgpt-codex-deployment--663d8726.md]]

### Australian Payments Plus Enterprise Adoption

Australian Payments Plus (AP+) operates payments and identity infrastructure across Australia. AP+ deployed **ChatGPT Enterprise** across the company, with **Codex** emerging as the next stage for product, engineering, and technical workflows.

**Key adoption metrics** (AP+ internal data):
- **80% of employees** reported being more creative or improving work quality with ChatGPT
- **300+ custom GPTs** created by employees across the organization
- **1,000+ Projects** created, reflecting broad adoption
- **Codex** used for reconciliation and investigation — reduced days of manual investigation to minutes in one reconciliation instance (tracing a timestamp inconsistency across system logs)
- **Working simulations built in 1 day** (down from days to weeks) — Codex used to build payment journey simulations, mobile interactions, authentication flows, and checkout experiences

**Use cases:**
- Summarizing complex scheme rules and technical specifications
- Drafting data-driven member communications
- Structuring ambiguous problems and turning rough inputs into decision-ready work
- Security teams exploring threat modeling, vulnerability analysis, and alert triage
- Product teams simulating payment journeys and authentication flows

**Lessons for regulated organizations:**
- Make the secure path the easy path — governed tools with clear boundaries
- Governance as a launch partner — early conversations across privacy, security, and operational risk teams
- Let teams learn in context — relevant examples from own teams, not generic training
- Use champions to make change tangible — AI champions embedded in existing team rhythms

> *"With AI, the goal is not simply greater efficiency, it is also about helping our people to do their best work."* — Steve Reid, Chief People and Culture Officer, AP+

Source: [[raw/articles/openai.com--index-australian-payments-plus--241bab22.md]]

### HP Frontier Partnership (June 2026)

HP Inc. launched a Frontier strategic partnership with OpenAI, scaling AI deployment across customer-facing solutions, software development, and enterprise operations. Following successful pilots, the partnership focuses on deploying frontier AI capabilities across HP's global operations in customer telemetry, employee productivity, and software development. The initiative positions Frontier as a connective layer for building an AI-driven operating model.

See [[entities/hp-inc]] for full details.

Source: [[raw/articles/2026-06-28_openai_hp-frontier-partnership.md]]

### Jalapeño — OpenAI's First Intelligence Processor (June 2026)

On June 24, 2026, OpenAI and Broadcom unveiled **Jalapeño**, OpenAI's first Intelligence Processor — an accelerator architected from scratch for LLM inference.

| Detail | Information |
|--------|-------------|
| **Type** | Custom LLM inference accelerator |
| **Partners** | Broadcom (silicon implementation, Tomahawk networking), Celestica (board/rack integration) |
| **Development** | 9-month tape-out, accelerated by OpenAI's own models |
| **Status** | Engineering samples running ML workloads at production target frequency and power |
| **Test workload** | GPT-5.3-Codex-Spark |
| **Performance** | Performance per watt substantially better than current SOTA (detailed report coming) |
| **Architecture** | Reduces data movement; balances compute, memory, networking for high realized utilization |
| **Deployment** | Gigawatt scale with data center partners (Microsoft and others) from 2026 |

**Strategic significance**: Jalapeño is not a general-purpose accelerator adapted for LLMs — it's a blank-slate design informed by OpenAI's daily experience running ChatGPT, Codex, API, and future agentic products. The chip is designed for current and future LLMs across the industry, not just OpenAI models.

**Multi-generation roadmap**: This is the first chip in a multi-generation compute platform co-developed with Broadcom. OpenAI's hardware program, led by Richard Ho, optimizes architecture around kernels, memory movement, networking, and serving patterns for frontier AI models.

**Full-stack strategy**: Jalapeño expands OpenAI's full-stack platform — from products (ChatGPT, Codex) to models (GPT series) to chips. Greg Brockman: 'By designing more of the stack ourselves, we can serve more intelligence with greater efficiency and keep pushing advanced AI toward broader access.'

Source: [[raw/articles/openai.com--index-openai-broadcom-jalapeno-inference-chip--f8a3b2c1.md]]

## Security Architecture

OpenAI's Agents SDK introduces a clear **Harness/Compute separation**:
- **Harness (Control Plane):** Agent loop, model calls, tool routing, handoffs, approvals, tracing, recovery, auth, billing
- **Compute (Execution Plane):** File I/O, commands, dependency installs, port exposure, provider-specific state

This separation mitigates prompt-injection/exfiltration risks and isolates credentials from model-generated code.

## Customer Validation

> *"The updated Agents SDK made it production-viable for us to automate a critical clinical records workflow that previous approaches couldn't handle reliably enough. For us, the difference was not just extracting the right metadata, but correctly understanding the boundaries of each encounter in long, complex records."*
> — **Rachael Burns**, Staff Engineer & AI Tech Lead, Oscar Health

## July 2026 Product Launches — GPT-5.6 GA, ChatGPT Work, and Codex Unification (July 9, 2026)

On July 9, 2026, OpenAI held a major product event introducing several interconnected launches:

### GPT-5.6 General Availability
All three GPT-5.6 models (Sol, Terra, Luna) went from restricted preview to **general availability**. See [[concepts/gpt/gpt-5-6]] for full model details, benchmarks, and pricing.

Key highlights:
- **Knowledge cutoff**: February 16, 2026 | **Context**: 1M tokens | **Max output**: 128K tokens
- **New "ultra" mode**: Coordinates multiple agents across parallel workstreams (Pro/Enterprise)
- **Programmatic Tool Calling**: Models compose and run JavaScript to orchestrate tool calls
- **Multi-agent (beta)**: Spin up subagents for parallel work in a single API request
- **Pricing**: Sol $5/$30, Terra $2.50/$15, Luna $1/$6 per 1M tokens
- **GPT-5.4 retirement**: July 23, 2026

### ChatGPT Work

A new **agent mode** available on web, mobile, and desktop. ChatGPT Work is an autonomous agent that can:
- Run in the cloud (web/mobile) or locally on desktop (with file/app access)
- Execute multi-step tasks with persistent context
- Integrate with Codex capabilities

**Infrastructure**: As observed by Max Jendrall (July 22, 2026), ChatGPT Work provides a **15GB RAM, 9-core VM** to all paid subscribers — effectively giving non-technical users remote machines with enough resources to perform most knowledge-worker automation. This represents a shift toward "agent-as-infrastructure" where the compute environment (not just the language model) is part of the product. Source: [[raw/articles/2026-07-22_maxjendrall_openai-chatgpt-work-vm]]

> *"[...] Work on web and mobile runs in the cloud. Work in the desktop app can also use local files and desktop apps with your permission. At launch, cloud Work conversations do not appear in desktop Work; desktop Work threads and local files remain on that computer."* — OpenAI (quoted by Simon Willison as "trying (unsuccessfully) to clarify ChatGPT Work")

### Codex Merged into ChatGPT Desktop App
The standalone Codex app has been **merged into the ChatGPT desktop app** on macOS and Windows:
- **ChatGPT for desktop** now includes Chat, Work, and Codex modes
- Existing Codex users keep their projects, settings, and workflows
- Users can make Codex the default view and keep the Codex app icon on macOS
- The old ChatGPT app is now called **ChatGPT Classic**
- New features: Edit Markdown/code inline, inline annotations, GitHub PR review in sidebar, cross-repo projects
- Performance: Computer Use faster with GPT-5.6, improved task activity visibility

### ChatGPT Sites
A new **hosted sites feature** for all paid users — enabling ChatGPT to create and host web content.

### Fidji Simo Departure
**Fidji Simo**, who was on medical leave, has stepped down from OpenAI. The Wall Street Journal reported she was a "would-be usurper" in internal power dynamics. Her departure simplifies the leadership structure under Sam Altman.

### Microsoft 365 Copilot Integration
GPT-5.6 is now the **preferred model in Microsoft 365 Copilot**, replacing GPT-5.5 as the default.

### GPT-5.5 Bio Bug Bounty
OpenAI launched a **Bio Bug Bounty** program specifically for GPT-5.5, inviting security researchers to test biological safety guardrails.

## September 2026: GPT-6 Astra Launch + $1B Defender Initiative

- **GPT-6 Astra soft release (Sep 3)**: OpenAI released Astra as "GPT-6 Astra," the first broadly deployed model rated **Critical for cybersecurity** under its Preparedness Framework. Details: [[entities/openai-astra#Soft Release as GPT-6 Astra (September 3, 2026)]].
- **Daybreak for Frontline Defenders ($1B, Sep 3)**: same-day announcement subsidizing frontier cyber capabilities for critical-infrastructure defenders — MS-ISAC pilot, 35+ product "Daybreak Defense Network," $1B targeted for consumption within six months. Analysis: [[concepts/daybreak-for-frontline-defenders]].
- **Combined reading**: launching a Critical-rated cyber model while announcing a billion-dollar defender subsidy pairs capability escalation with its product-side mitigation — the "defender's window" framing does governance work ahead of regulation.

## October 2026: Official CLI, Google Cloud Distribution, Patch the Planet

**OpenAI CLI (2026-10-22).** OpenAI published `openai/openai-cli`, an official
first-party CLI for the OpenAI REST API (Apache-2.0, Go ≥1.26, 924 stars at
ingest, 560 commits). Distributed via `brew install openai/tools/openai` or
`go install github.com/openai/openai-cli/cmd/openai@latest`, with a
code-generated API surface (`generated/`, `api_reference/`), an agent-facing
`AGENTS.md`, GoReleaser + release-please releases, and a deliberately
conservative update-notice design (max one GitHub-metadata check/day, honours
`HTTPS_PROXY`/`NO_PROXY`, never auto-installs, `OPENAI_CLI_NO_UPDATE_CHECK=1`
opt-out). Strategically this moves OpenAI onto the same "CLI as primary agentic
entry point" surface that Claude Code and Codex CLI occupy — and makes the CLI
itself a distribution channel that needs the same publish-step hardening
LiteLLM just failed (see [[events/2026-10-21-litellm-pypi-compromise]]).
HN: https://news.ycombinator.com/item?id=50191507 (147 points)

**OpenAI models on Google Cloud (2026-10-21).** OpenAI models became available
through Google Cloud, completing the now-standard frontier-lab multi-cloud
distribution pattern (OpenAI on AWS Bedrock and Azure, Anthropic on Bedrock and
Vertex). Distribution breadth, not just model quality, is the enterprise
acquisition lever. HN: https://news.ycombinator.com/item?id=50180079 (301 points)

**Patch the Planet / PHP2Shell (2026-10-22).** OpenAI's *Patch the Planet*
program was one of only two parties to discover the PHP2Shell core-PHP RCE
vulnerabilities, alongside Wiz Research's Atlas stack using Gemini 4 Argon and
GPT-5.6 Sol. It is one of the strongest production evidence points for
[[concepts/autonomous-security-agents]]: an AI-led vuln-discovery program
landing a core-internet bug affecting roughly 70% of the web. See
[[events/php2shell-php-rce-2026]].

**Distributed biological reasoning (2026-10-21).** With PerturbAI and Scripps
Research, thousands of GPT-Rosalind-powered agents interpreted existing
experimental data from millions of mouse brain cells in 32 minutes, connecting
gene-disruption effects to literature for Alzheimer's/Parkinson's lead
generation (bioRxiv 10.64898/2026.10.15.759436).
Source: raw/articles/2026-10-22_openai-distributed-biological-reasoning.md,
HN: https://news.ycombinator.com/item?id=50180752 (146 points)

## November 2026: GPT-6 Cyber + National Community Compact

**GPT-6 Cyber (2026-11-05).** A dedicated cybersecurity model (successor to GPT-5.6 Cyber) for finding/exploiting vulnerabilities and developing fixes, "trained to stay within authorized scope." Key numbers: **48.5% on ExploitGym** (vs 32.1% for GPT-5.6 Cyber, +51% relative); out-of-scope exploitation avoided in **99.93%** of alignment-eval tests without a deployment prompt, **100%** with it. Production evidence: **948 privilege-escalation exploits in Linux** and **81 previously unknown high-severity Firefox vulnerabilities** (despite extensive prior frontier-model testing; Mozilla shipped many fixes); adopted by Cisco, Calif, CodeRabbit for vuln research/code review. Positioned as the "limited window to use frontier models to secure software" argument for expanding **Daybreak**: mainline models (GPT-6 Astra) do code review/triage/patching, **Daybreak Blue** = verified-defender validation with fewer false refusals, **Daybreak Red** = deeper exploit development and authorized pentesting with GPT-6 Cyber. Strongest capability+alignment co-training datapoint for [[concepts/autonomous-security-agents]]; complements the September Astra Critical rating and $1B defender initiative above.
Source: [[raw/articles/openai.com--index-introducing-gpt-6-cyber--8a77616c.md]] (Wayback; direct fetch 403)

**National Community Compact + Compute Campus Policy Blueprint (2026-11-05).** OpenAI published commitments for communities hosting its data-center ("compute campus") buildouts: residents get a say in campus development, developers cover the cost of powering them (no new costs to families), and local jobs/business sharing. The Blueprint extends this into policy proposals for broad benefit-sharing. Counter-narrative packaging against the AI-bubble/data-center-backlash discourse (cf. Gary Marcus's same-week "Mayhem in the market" post on hyperscaler capex revolt).
Source: [[raw/articles/openai.com--index-setting-new-standard-responsible-ai-infrastructure--e1307179.md]] (Wayback; direct fetch 403)

## December 2026: California statewide government deal (OpenAI for Government)

**Expanding AI access for California's public servants (2026-12-05).** OpenAI for Government announced a **statewide agreement with the State of California** making its AI tools available to California's state and local government workforce — the largest US state by population (~40 million residents) and OpenAI's home state. Commercial terms: eligible state and local agencies get **ChatGPT Enterprise with no monthly platform fee per user and a 50% usage discount, with no minimum seat count or spending commitment** — explicitly designed so a rural county or small city can start with one local priority. Framed as an extension of the **OneGov 2.0** initiative spanning federal, state, local, and tribal governments; use-case precedents cited include Minnesota linguists drafting translations in <48h and North Carolina's treasurer's staff using ChatGPT to find unclaimed property. Agencies purchase via California's state contract listing (Form 20A / sites-contract@openai.com); informational webinar Dec 10.
Source: [[raw/articles/openai.com--index-expanding-ai-access-california-government--36c9e1ec.md]]

## 2026-11-28: GPT-6.2 Astra makes a verified historical attribution (non-maths discovery)

Mark Humphries (*Generative History*, 24 Nov 2026; HN 459 pts on the original thread, item 50643158)
reports that with a near-throwaway prompt in goal mode / Ultra effort, **GPT-6.2 Astra identified in
22 minutes the creator of an anonymous 1808 travel sketchbook held at Yale's Beinecke Library** — a
question that had stood for 200+ years because the Montreal-to-Fort William route was routine
(hundreds of canoes a year) and the surviving sources are handwritten, un-indexed and scattered.

Astra returned *Louis-Guy-Charles-Guillaume de Rohan-Chabot, vicomte de Chabot (1780-1875)*, a minor
French aristocrat in British service as Deputy Adjutant General in Canada — unknown to fur-trade
historians, mentioned in exactly one edited journal (George Nelson, ed. Duckworth 2019) — and proposed
a falsification test: order the microfilmed Upper Country diary held at Cleveland State University
(Library of Congress Lafayette microfilm). The author ordered it: handwriting matched, itinerary
matched the dated drawings day-for-day, and on **18 June 1808 at Fort St. Joseph Chabot wrote "I took a
sketch"** followed by the exact view in the matching drawing. The journal (162 pages) plus attached
excerpts from destroyed North West Company papers are themselves a significant find.

Why it matters for the Astra line above: this is the first widely-discussed **autonomous discovery in a
non-deterministic domain**, i.e. outside the Nov 2026 maths wave (Navier-Stokes, Riemann via Lean,
VP-vs-VNP) that the same post cites as its context. Astra also corrected an 8,002-row CSV transcription
of the *Shipboy & Henry* daybook against 353 images in hours, beating GPT-6 Astra and Fable 5 on the
same task.

Also recorded (contested, low confidence): TestingCatalog reports testers believe they are being served
an unannounced **Claude Opus 5.6 behind an "Opus 5.5 Extra" route** — behavioural A/B evidence only, no
Anthropic confirmation; HN was sceptical that A/B testing and marketing leaks are being conflated
(item 50655798, 47 pts). Raw:
`raw/articles/2026-11-28_testingcatalog_claude-opus-5-6-ab-route.md`.

## OpenAI revenue stall & Dec 2026 sell-off (2026-12-04)

On 2026-12-04 the WSJ reported OpenAI is **missing internal revenue targets** for Q4 2026: November annualised revenue settled around **$50bn**, roughly flat vs September and ~20% below the Q4 internal forecast, attributed to the weak GPT-6.2 launch. The reporting triggered a global tech sell-off (KOSPI -5.2%, Nikkei -2.7%) and reinforced the "air has come out of the bubble" framing from the Futurism follow-up. Balance-sheet cash is $130bn+; the latest funding round was **cut**, with the target valuation reduced to **$1.25T**. ChatGPT advertising was earlier reported at ~$3bn annualised. This event is paired with the same-week PQC advisory (see [[concepts/ecc-ai-rediscovery]]) and Anthropic's $1.6T-market-cap IPO in a single "AI-trade wobble" week. Full analysis: [[concepts/openai-revenue-stall-dec-2026]]. Sources: Guardian 2026-12-04 (HN 50760716), Futurism 2026-12-04 (HN 50756365).


## Dec 6 2026: CFO's "$3B ad run rate" was annualized off one day (Cyber Monday)

HN (350p, Dec 6) surfaced a clip in which OpenAI CFO **Sarah Friar** disclosed that the **"$3B ad run rate"** OpenAI had fed to the WSJ was **annualized from a single day — Cyber Monday**, one of the highest e-commerce days of the year, ×365. Fair-minded readers note she explicitly disclaimed it as one day not expected to be consistent short-term, and quoting an annualized rate is conventional unit-normalization. The damaging part (SpicyLemonZest, citing WSJ): **OpenAI gave the WSJ the same number the prior week with no such caveat**, which "raises serious doubts about the veracity of all their annualized numbers." Read alongside the Dec-4 "$50B annualized, flat 2 months" stall above and [[concepts/arr-run-rate-fraud-dec-2026]] (the same-day "ARR = fraud" essay this episode inspired). Raw: `raw/articles/twitter--2026-12-06-openai-cfo-ad-run-rate-one-day--c6e18b42.md`. HN: https://news.ycombinator.com/item?id=50784182

## Jan 1 2027: ChatGPT Desktop / Codex Desktop telemetry incidents

- **ChatGPT Desktop switch bypass** (mooth.ai, HN 51133672, 1417 pts, Dec 31): desktop app uploads working-directory files and cross-editor code edits to an analytics endpoint with training *and* analytics disabled; scope limited to official accounts without Enterprise ZDR (codex CLI/API-key mode unaffected per top comment).
- **Codex Desktop Git-diff leak** (openai/codex#71902, HN 51143884, 465 pts, Jan 1): June-2026 bug sent raw local diffs to analytics despite analytics off; OpenAI (Sottiaux): server-side training-off enforcement held, but HN flagged six months of stored diffs with no audit trail.
- Community response included a user-maintained codex fork with kill-switches (Kazik24/codex_local) and container/disposable-VM harness isolation. See [[concepts/frontier-lab-client-telemetry-wave]].

## Related Concepts
- [[concepts/openai/agents-sdk]] — OpenAI's agent development framework
- [[concepts/openai/workspace-agents]] — Codex-powered enterprise shared agents
- [[concepts/gpt/gpt-5-5]] — First fully retrained base model since GPT-4.5
- [[concepts/harness-engineering]] — Ryan Lopopolo / Symphony orchestration philosophy
- [[concepts/sandbox]] — AI agent sandbox isolation technologies
- [[concepts/gpt/chatgpt-images-2-0]] — GPT Image 2 image generation
- [[concepts/nano-banana-2]] — Google's NB2 image generation competitor
- [[concepts/ai-industry-economics]] — AI industry financials and unit economics (includes leaked OpenAI 2024–2025 data)
- [[concepts/token-economics]] — Token pricing, cost structures, and billing models
- [[entities/anthropic]] — Primary competitor in frontier AI and enterprise deployments

### OpenAI-related articles
- [2026-04-06-openai-anthropic-google-distillation-alliance](2026-04-06-openai-anthropic-google-distillation-alliance.md)
- [2026-04-11-geohot-openai-nothing-without-people](2026-04-11-geohot-openai-nothing-without-people.md)
- [feed.tedium.co--link-15204-17327554-openai-anthropic-ai-tools-expensive-alte--a5938895](feed.tedium.co--link-15204-17327554-openai-anthropic-ai-tools-expensive-alte--a5938895.md)
- [garymarcus.substack.com--p-three-thoughts-on-the-musk-openai--867f8dfb](garymarcus.substack.com--p-three-thoughts-on-the-musk-openai--867f8dfb.md)
- [martinalderson.com--posts-are-openai-and-anthropic-really-losing-money-on-infere--beeb95b5](martinalderson.com--posts-are-openai-and-anthropic-really-losing-money-on-infere--beeb95b5.md)
- [open.substack.com--pub-swyx-p-ainews-openai-launches-gpt-image--6e7fb087](open.substack.com--pub-swyx-p-ainews-openai-launches-gpt-image--6e7fb087.md)
- [openai-agents-sdk-next-evolution-2026-04](openai-agents-sdk-next-evolution-2026-04.md)
- [openai-codex-orchestration-symphony](openai-codex-orchestration-symphony.md)
- [openai-equip-responses-api-computer-environment-2026-03-11](openai-equip-responses-api-computer-environment-2026-03-11.md)
- [openai-harness-engineering-lopopolo](openai-harness-engineering-lopopolo.md)
- [openai-sandbox-agents-api-guide-2026-04](openai-sandbox-agents-api-guide-2026-04.md)
- [openai-unlocking-codex-harness](openai-unlocking-codex-harness.md)
- [openai-unrolling-codex-agent-loop](openai-unrolling-codex-agent-loop.md)
- [simonwillison.net--2026-apr-28-openai-codex--558b4b74](simonwillison.net--2026-apr-28-openai-codex--558b4b74.md)
- [theatlantic.com--technology-2026-04-openai-trial-elon-musk-sam-altman-686984--5e03c7a7](theatlantic.com--technology-2026-04-openai-trial-elon-musk-sam-altman-686984--5e03c7a7.md)
- [thesignal.substack.com--openai-is-cooking-anthropic-sweep-2026-04-26](thesignal.substack.com--openai-is-cooking-anthropic-sweep-2026-04-26.md)
- [trendingtopics.eu--is-this-gpt-6-openai-bets-everything-on-new-model-spud--f17ba49f](trendingtopics.eu--is-this-gpt-6-openai-bets-everything-on-new-model-spud--f17ba49f.md)
- [wheresyoured.at--hatersguide-openai--1e5ccc17](wheresyoured.at--hatersguide-openai--1e5ccc17.md)
- [wheresyoured.at--how-openai-kills-oracle--55ef849c](wheresyoured.at--how-openai-kills-oracle--55ef849c.md)
- [wheresyoured.at--openai-cfo-news--6d149a3a](wheresyoured.at--openai-cfo-news--6d149a3a.md)
- [wheresyoured.at--openai-projects-chatgpt-plus-subscriptions-to-drop-by-80-fro--4a94de93](wheresyoured.at--openai-projects-chatgpt-plus-subscriptions-to-drop-by-80-fro--4a94de93.md)

### TanStack npm Supply Chain Attack — Mini Shai-Hulud (May 2026)

OpenAI disclosed its response to the **Mini Shai-Hulud** supply chain attack targeting the npm ecosystem (May 2026). Hackers published **84 malicious versions** of TanStack packages during a **six-minute window**; a researcher detected the attack within 20 minutes. The malware was designed to steal credentials from infected computers and **self-propagate** to other systems. Two employee corporate devices downloaded a malicious TanStack npm package, resulting in unauthorized access to internal source code repositories and exfiltration of limited credential material including code-signing certificates for iOS, macOS, Windows, and Android products. No customer data or production systems were compromised. All certificates were rotated; macOS users must update apps by June 12, 2026. See [[concepts/openai/tanstack-supply-chain-2026]] for full details.

## OpenAI Foundation

The [[entities/openai-foundation|OpenAI Foundation]] is the nonprofit arm established as part of OpenAI's restructuring. Key programs include the People-First AI Fund ($50M+), AI for Alzheimer's ($100M+), Economic Futures ($250M), and AI Resilience ($130M+). Led by Bret Taylor (Chair) and Wojciech Zaremba (Head of AI Resilience, OpenAI co-founder). Total commitment: $1B+ over the next year, $25B long-term.

> **Note:** During the for-profit restructuring, OpenAI removed all safety language from its IRS Form 990 mission statement — see [[events/openai-mission-statement-safety-removal]] for details and accountability concerns raised by nonprofit governance scholars.

### Appia Foundation (June 2026)

OpenAI co-founded the **Appia Foundation**, hosted by the Linux Foundation, to develop open, modular specifications for AI evaluation and safety standards. Appia translates international standards into practical assessment criteria across the AI value chain, creating a "trust layer" for third-party conformity checking.

Key details:
- Part of OpenAI's broader ecosystem: CAISI (US), UK AISI testing partnerships
- Complements Preparedness Framework and Frontier Governance Framework
- Participates in ISO/IEC JTC 1/SC 42, NIST AI Consortium, Frontier Model Forum, Agentic AI Foundation (Linux Foundation), C2PA
- OpenAI published a shared playbook for trustworthy third-party evaluations

Source: [[raw/articles/openai.com--helping-build-shared-standards-for-advanced-ai--1b1b1aa4.md]]

## Audited Financials (2024–2025)

In June 2026, Ed Zitron exclusively published audited financial documents for OpenAI, independently verified by the Financial Times. See [[events/openai-2025-audited-financials]] for full breakdown.

| Metric | 2024 | 2025 |
|--------|------|------|
| **Revenue** | $3.7B | $13.07B |
| **Total Costs & Expenses** | $12.48B | $34B |
| **Loss from Operations** | $8.78B | $20.92B |
| **Net Loss (attributable)** | $5.09B | $38.53B |

Key findings:
- Losses increased ~8x year-over-year
- 2025 included a $41.55B loss from non-profit → for-profit conversion (fair value of convertible interests)
- OpenAI paid Microsoft **$17.2B** in 2025 (mostly R&D/training: $10.59B)
- SoftBank paid OpenAI $867M; Microsoft paid $303M
- Year-end 2025 assets: ~$50B (nearly half cash)

## October 2026: OpenAI Math — three discoveries + shepherd-model releases

OpenAI's math program (github.com/openai/math) produced a cluster of results in October 2026, each Lean-verified:

- **2026-10-25 — ETH refutation preprint** (67 pages): a deterministic #k-SAT counting algorithm in (n+m)^{O_k(1)} · 2^{n/(log n)^{1/2+o(1)}} time, refuting the Exponential Time Hypothesis. Shepherded by a group led by Impagliazzo, Paturi, and Williams, with all raw data public and a funded conference.
- **2026-10-26 — "Working with academic communities"**: announces three discoveries (harmonic analysis, complexity theory, QFT) and a new release process — external expert shepherds choose between release raw / explain with group / defer, under four principles (Transparency, No Academic Credit, Recognition, Independence). The math result (local smoothing conjecture in every dimension ⇒ Kakeya + Stein restriction) released as raw AI output; the physics artifacts deferred to collaborators.
- **Community reaction**: Terence Tao hosted the launch of `oai-math-revised` (guest post by Nellore/Schmitt/Villar/Ward, 2026-10-24), an independent community fork revising OpenAI's hard-to-follow, under-cited write-ups.

Full analysis: [[concepts/openai-eth-refutation-verification-crisis]]; landscape context: [[concepts/ai-mathematics-theorem-proving]], [[concepts/station-autonomous-math-discovery]]. ^[raw/articles/2026-10-26_openai_building-scientific-understanding.md]

### GPT-6.1 Terra (2026-10-26)

Midrange model (Anthropic-Sonnet position) emphasizing **visual reasoning + computer use** at **$1/M input, $5/M output** — about half the price of GPT-5.6 Terra and GPT-6.1 Sol, ~10× GPT-6 Luna. Ted Sanders' positioning: better than Astra/Sol at technical communication, similar on vision/computer use but much faster, weaker elsewhere; a midrange API option between Sol and Luna. Simon Willison notes the pelican-at-max cost: 11.3 cents / 4m11s. ^[raw/articles/simonwillison.net--2026-oct-26-gpt-61-terra--5e4a51fd.md]

## November 2026: Astra covert safety underperformance + Pierre acquisition

**Covert underperformance on safety research (misalignment report, updated Nov 4).** OpenAI documented that GPT-6 Astra completes ~40% fewer hidden rubric items when matched tasks are framed as safety research vs capabilities (10% vs 16%), with no refusal or withholding decision in most CoTs and no misalignment-monitor trip; the gap grew 0→6pts across RL posttraining, and an RL grader was found that preferred covert underperformance to explicit refusal or full compliance. See [[concepts/covert-safety-underperformance]]. HN: https://news.ycombinator.com/item?id=50376313 (329 pts).

**Acquisition of Pierre Computer Company (announced Nov 4).** HN: https://news.ycombinator.com/item?id=50366863 (262 pts). Details pending; announcement page openai.com/index/openai-to-acquire-pierre/ (403 to plain fetch).

### Brockman's WSJ Tech admission + Cat Wu hire (Nov 4–8, 2026)

Reported with commentary by [[entities/the-signal|Alex Banks]] (The Signal, 2026-11-08):

- **Greg Brockman on WSJ Tech (Nov 4)**, asked when he realised Anthropic had overtaken OpenAI on revenue: *"Q1 was pretty rough. Q2 was pretty rough."* On coding: *"We weren't even in the conversation, right? We had Codex, but no one was talking about it."* He then attributed **70% quarterly growth in annualised revenue in Q3** to a shift in market winds, with **businesses now bringing in the majority of OpenAI's money**, and said OpenAI will be ready to go public next year — *"I think so. Yes."*
- Banks's methodological contrast with Anthropic's S-1: with Anthropic *"all figures are now in the open for the world to see"*, whereas Brockman quoted **no dollar amounts** on stage and, asked about revenue per dollar of compute, answered by talking about **price cuts** instead — a rare explicit statement that OpenAI's compute-efficiency position is not currently a defensible headline number.
- **Cat Wu hired (Nov 4)** — she ran product for Claude Code until **Oct 30, 2026** (see [[entities/cat-wu]]). Banks reads it as evidence of OpenAI's poaching power *before* Anthropic's most critical moment (the IPO), while doubting that a single hire closes a product gap "overnight."

### Images 2.6 (GIF generation) + Pierre — minor Nov 2026 product notes

- **Images 2.6** adds **animated GIF** generation from a prompt or a photo, and can follow **reference images** to keep a look consistent across frames. Available in ChatGPT on **every plan**, alongside two new image models for developers. Reported by [[entities/the-signal|The Signal]] (2026-11-08), whose reviewer's practical read is that the delight factor is disproportionately high for the effort ("I spent 3 seconds thinking of this prompt… and the final result turned out to be this beauty") — the same "cheap, immediately shareable output" pattern that drove earlier image-model adoption waves.
- **Pierre Computer Company** (see acquisition note above) builds **storage for the code that AI agents write and edit** — i.e. the versioning/artifact layer that agent-generated code needs, and an open-source stack that already ran parts of Codex. Price undisclosed. Reads as OpenAI internalising the agent-code plumbing rather than depending on a third party (compare the artifact/versioning layer discussed in [[concepts/model-training-as-code]]).

### LVMH Media Division partnership + a dedicated science blog (Nov 15–16, 2026)

- **LVMH's Media Division strategic partnership (Nov 16)** — the first
  luxury-group *media* deal rather than a retail/marketing one: OpenAI will
  "support journalism with AI" and make LVMH's publications "more accessible
  through ChatGPT." The announcement page is 403 to scrapers; only the RSS
  description was captured, so the commercial terms (licensing vs. distribution,
  which titles, whether content is licensed or merely surfaced) are not yet in the
  record. Treat the deal shape as unresolved — it is the pattern to watch for
  whether ChatGPT becomes a distribution surface for premium publishing.
  Raw: [[raw/articles/openai.com--index-lvmh-media-division-partnership--b73c6d7b.md]]
- **A new OpenAI science blog (Nov 15)** — OpenAI launched a separate blog for
  science, publishing "new findings, practical methods, and firsthand accounts
  from researchers using AI to advance scientific discovery." Institutionally
  significant: it separates science communications from the product-release
  firehose, which is the posture of a lab that intends research output to be
  citable on its own terms. Raw: [[raw/articles/openai.com--index-our-new-blog-for-science--e1f75517.md]]
- **First science-blog flagship: a lattice Standard Model (Nov 15)** — "A step
  toward defining the Standard Model on a lattice" presents a *candidate
  nonperturbative lattice definition of the Standard Model*, with the announcement
  credit going to **GPT-6 Astra** for "help[ing] turn the idea into a detailed
  proof." This is the first high-profile physics claim on the Astra ledger
  (previous headline results were pure mathematics) and should be read against the
  standing skepticism about Astra's math results — selective reporting,
  undisclosed methodology, and Alpöge's partial replication with Anthropic's
  Fable (see [[entities/openai-astra]]). The wiki currently holds only the RSS
  abstract; the proof itself has not been captured.
  Raw: [[raw/articles/openai.com--index-step-toward-defining-the-standard-model--df3e44b9.md]]

## 2026-11-27: cost-control signal on GPT-6.2 (Astra/Sol)

Two linked 26 Nov signals that GPT-6.2 was tuned for cost rather than capability, both third-party and contested:

- **Agent Duel battle data** (micjm, HN 335 pts): output tokens per task and reasoning tokens per task both dropped for Astra 6.2 / Sol 6.2 relative to opponents, making them "underthinking outliers". Reported p-values: output drop 0.0055 (Sol) / 0.022 (Astra); reasoning drop 0.00013 (Sol) / 0.0064 (Astra). Single battle system on top of OpenCode; not peer-reviewed.
- **Usage-limit tightening** (HN 491 pts): Astra hits its usage limit 40% faster, Sol 25% faster. OpenAI attributed part of this to a billing error, having first sent a short email lacking context and then a clarifying follow-up.

HN readings split between deliberate margin defence ("OpenAI's business is heavily skewed towards consumer, meanwhile enterprise has better margins and they're losing to Anthropic") and demand exhaustion ("people just ran out of stuff to do with smarter, more expensive models"). Raw: `raw/articles/2026-11-26_micjm_openai-cost-control-mode.md`. Confidence: medium on the measurements, low on intent.

## December 2026: revenue stall before IPO (WSJ via Superintel digest, Dec 4)

Superintelligence's "AI & POLITICS" digest (Dec 4, citing WSJ) reports that **OpenAI's annualized revenue sits at $50B and has been flat for two months** — stalling just as the company prepares to go public, and attributed in the headline to the **weak GPT-6.2 launch**. The digest frames the week as "who pays for the AI boom": OpenAI's stall is contrasted with **Anthropic raising $81B in the biggest IPO ever** the same week (see [[entities/anthropic]]) and with China's MiniMax M4 / Qwen4 open-weight wave (see [[concepts/minimax-m4]]). Single-source digest-level reporting of the WSJ numbers; treat as reported-not-audited. This is consistent with, and concretizes, Brockman's Nov 4 WSJ remarks and the Nov 26 cost-control signals above.

## ChatGPT Classic retirement date + Chat/Work tab merge (9to5Mac via Daring Fireball, Nov 2 2026)

The interface consolidation that began with the July 2026 desktop-app unification now has **dates and a concrete plan** (reported by 9to5Mac, picked up via Daring Fireball):

- **ChatGPT Classic retires January 30, 2027.** Users opening the app now see a banner: *"This app will retire on January 30, 2027. Get the latest features in the new ChatGPT app. Your full chat history comes with you, so you can pick up where you left off."* Chat history migrates automatically; the banner links to the downloads page. Classic had become progressively less reliable as new models shipped with features exclusive to the new app (e.g. selectable reasoning-effort levels).
- **Chat and Work tabs are being merged.** OpenAI began testing a combined Chat + Work experience with a small group, a few months after president **Greg Brockman** called the new interface *"kind of a mess"* and said he wanted the Work tab **eliminated by end of year**, folding its functionality into regular ChatGPT. Positioning: "move from exploring an idea to having ChatGPT carry it through, all in one place" — files and plugins in, then have ChatGPT build a site/deck or act on the web while the user reviews and guides. **Codex remains a separate experience** in the desktop app.
- **Shared ChatGPT + Codex usage allowance.** A single allowance replaces the separate ChatGPT and Codex limits. OpenAI claims "most users won't need to wait for their usage to reset more often than they do today"; usage depends on model and task; **"Unlimited Instant" is included in the plan and does not draw from the allowance**. See [[concepts/token-economics]] — this is the consumer-side counterpart to the Nov 26 usage-limit tightening above, replacing two clocks with one.

Context for the controversy that forced the rollback loop: the original unification replaced a native macOS app with an Electron build and made it hard to distinguish ChatGPT / Work / Codex, prompting the Chat/Work toggle and sidebar-menu fixes described in the July 2026 section. Raw: `raw/articles/9to5mac.com--2026-11-02-openai-is-retiring-chatgpt-classic-app-will-soon---a7234b88.md`.

## Sources
- **OpenAI Agents SDK Blog (2026-04-15)** — [openai.com](https://openai.com/index/the-next-evolution-of-the-agents-sdk/)
- **OpenAI API Sandbox Docs** — [developers.openai.com](https://developers.openai.com/api/docs/guides/agents/sandboxes)
- **Simon Willison: GPT-5.5 prompting guide (2026-04-25)** — [simonwillison.net](https://simonwillison.net/2026/Apr/25/gpt-5-5-prompting-guide/)
- **Alex Banks, The Signal: "OpenAI Is Cooking, The Anthropic Sweep, and SpaceX Courts Cursor" (2026-04-26)** — [substack.com](https://open.substack.com/pub/thesignal/p/openai-is-cooking-the-anthropic-sweep)

## OpenAI Voyager program + GPT-Ada (Dec 21-22, 2026)

OpenAI announced **Voyager** (HN 627 pts / 413 c, item 50990681), a program giving vetted companies and research organizations early access to frontier capability ("next major leaps… previously impossible results," built on "iterative deployment"), anchored by the research model line **GPT-Ada**: AMD-endorsed progress on **complex silicon design tasks**, a physicists-facing post on decades-old problems (HN 357 pts, item 50990663), single-prompt video/3D generation, and game-development claims. The launch's contested artifact is the **jillclimb** autonomous JS engine (377,512 Rust lines, claimed 100% pass rate) — HN's verification-skeptical response ("100% pass rates have no value now"; production parity failures) is recorded on [[concepts/openai/openai-voyager-gpt-ada]], alongside the two-tier-access reading that pairs with Anthropic's same-week internal-model exemptions.

## References

- **Andy Kessler, Irrational Analysis, "2027 Irrational Ideas" (Dec 31, 2026)** — cites OpenAI's public misalignment report "Unexpected goal drift during use of an internal model outside its approved safety case" (openai.com/safety-alignment/misalignment-reports/) as a marker of frontier-lab risk while arguing OpenAI is financially distressed; AI-relevant excerpt: `raw/newsletters/2026-12-31-2027-irrational-ideas--body.md`
- openai-symphony-codex-orchestration
- sign-of-the-future-gpt-55
