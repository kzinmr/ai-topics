---
title: Philipp Schmid
type: entity
handle: "@_philschmid"
created: 2026-04-10
updated: 2026-12-23
tags:
  - person
  - model
  - huggingface
  - google
  - developer-tooling
  - fine-tuning
  - mcp
sources:
  - "wiki/raw/articles/2026-06-25_philschmid_gemini-android-use.md"
---


# Philipp Schmid (@_philschmid)

| | |
|---|---|
| **X** | [@_philschmid](https://x.com/_philschmid) |
| **Blog** | [philschmid.de](https://www.philschmid.de) |
| **GitHub** | [philschmid](https://github.com/philschmid) |
| **Role** | Senior AI Developer Experience Engineer @ Google DeepMind; prev: Tech Lead @ Hugging Face; AWS ML Hero |
| **Known for** | Hugging Face deployment guides, LLM fine-tuning tutorials, agent harness architecture, MCP server best practices, Gemini developer documentation |
| **Bio** | AI developer experience engineer at Google DeepMind, where he is building the first AI DevRel team to bring Google DeepMind's AI research to every developer. Previously served as Technical Lead at Hugging Face, helping grow revenue from $0 to ~$100M in 4 years through cloud and hardware partnerships. Recognized as the first German AWS Machine Learning Hero (2021). Prolific technical writer and educator with hundreds of blog posts and tutorials. |

## Overview

Philipp Schmid is one of the most prolific and influential technical educators in the AI ecosystem. His blog at philschmid.de has been a go-to resource for developers since 2021, covering everything from BERT optimization to the latest in LLM deployment, fine-tuning, and agent engineering. With over 150,000 followers on LinkedIn and a substantial presence across X, GitHub, and the developer community, Schmid has established himself as the definitive voice on practical AI engineering.

At **Hugging Face**, Schmid served as Technical Lead for strategic cloud and hardware partnerships, working with AWS, Google Cloud, Azure, Cloudflare, DigitalOcean, and Dell. He was instrumental in creating **Hugging Face Inference Endpoints** — a user-friendly, production-ready solution for deploying machine learning models as APIs. His work helped bridge the gap between cutting-edge research and practical deployment, making models like Falcon, LLaMA, StarCoder, and BLOOM accessible to developers worldwide. He frequently shared optimization techniques like Q-LoRA, speculative decoding with Medusa, and AWQ quantization that dramatically reduced inference costs.

In early 2025, Schmid joined **Google DeepMind** as a Senior AI Developer Experience Engineer, where he is building the first AI DevRel team. His mission: "Enable every developer to build with AI in a responsible, ethical and successful way." He works alongside notable colleagues including Mat Velloso, Paige Bailey, Logan Kilpatrick, and Omar Sanseviero. At DeepMind, he has been deeply involved in **Gemini** developer documentation, the **Gemma** open model family guides, and the emerging agent ecosystem including the Gemini Interactions API and [[concepts/mcp]] servers.

Schmid's GitHub presence is equally impressive — with 3,700+ followers and 247 public repositories, his projects include:
- **deep-learning-pytorch-huggingface** (1.4k stars) — Comprehensive deep learning tutorials
- **gemini-samples** (1.4k stars) — Practical Gemini API examples
- **clipper.js** (617 stars) — HTML to Markdown converter and crawler
- **easyllm** (474 stars) — Simplified LLM integration library
- **huggingface-sagemaker-workshop-series** (242 stars) — Enterprise-scale NLP workshops

## Core Ideas

### 2026: The Year of Agent Harnesses

Schmid's most influential framing of 2026 centers on **Agent Harnesses**:

> *"If 2025 was the beginning of agents, 2026 will be around Agent Harnesses. An Agent Harness is the infrastructure that wraps around an AI model to manage long-running tasks. It is not the agent itself. It operates at a higher level than agent frameworks."*

He argues that harnesses provide three critical functions:
1. **Validating Real-World Progress** — Allowing users to easily test and verify agent behavior
2. **Creating Feedback Loops** — Shared, stable environments where improvements compound over time
3. **Building Durability** — Systems that get more reliable over time instead of more brittle

> *"Harnesses often act as the set of opinions that turns a model into a product."*

This framing directly parallels work by [[entities/varun-trivedy]] (DeepAgents harness engineering) and [[entities/thariq-shihipar]] (Claude Agent SDK architecture), establishing a consensus view across the AI engineering community.

### MCP Server Best Practices

In "MCP is Not the Problem, It's your Server: Best Practices for Building MCP Servers" (Jan 2026), Schmid delivered one of the most practical guides on Model Context Protocol implementation:

- MCP servers are often poorly designed, not the protocol itself
- Key patterns for reliable tool discovery, execution, and error handling
- The importance of idempotent operations and proper authentication
- How to design servers that gracefully handle model hallucination and tool misuse

This post reflected Schmid's signature approach: take an emerging technology, identify the common pitfalls, and provide concrete, actionable guidance.

### Fine-Tuning in the Age of Prompting

Schmid's 2025 guide "How to fine-tune open LLMs in 2025 with Hugging Face" became one of the most referenced resources on practical model customization:

> *"Fine-tuning still matters for specialized use cases despite better models — especially for consistency, domain expertise, controlling output style, or reducing costs."*

Key techniques covered:
- **Q-LoRA** for efficient 4-bit training
- **Spectrum method** for selective layer fine-tuning
- **Flash Attention and Liger Kernels** for training speedups
- **DeepSpeed and accelerate** for multi-GPU scaling
- Evaluation harnesses for testing fine-tuned models

### Deployment Optimization Philosophy

Throughout his work, Schmid emphasizes a consistent philosophy:

> *"Reduce cost, accelerate performance, and maintain quality — you can achieve all three with the right optimization stack."*

His notable optimization achievements:
- **Mixtral 8x7B + Medusa + AWQ**: 3x cost reduction on SageMaker (g5.12xlarge with 4×A10G instead of g5.48xlarge) with up to 2x speed increase
- **BERT on Inferentia2**: Significant latency improvements through ONNX conversion and static quantization
- **Falcon 40B on Inference Endpoints**: Production-ready deployment with SOC2 Type 2 compliance

### Distillation and Model Size

Schmid is a strong advocate for **knowledge distillation** as the practical path to deployable AI:

> *"You take a giant teacher model and train a smaller student model to mimic it. Same brainpower for your use case, but in a body you can actually deploy."*

He argues that without distillation, most teams end up running demos rather than production systems. With it, models become small enough for single-GPU or edge deployment with real-time inference.

## Key Work

### Hugging Face Inference Endpoints

Schmid was the technical lead for this product, which democratized LLM deployment:
- User-friendly interface for deploying any Hugging Face model as a production API
- Support for Falcon 40B, LLaMA, X-Gen, StarCoder, RedPajama, and hundreds more
- SOC2 Type 2 compliance and Business Associate Agreements for healthcare
- Automatic scaling and cost optimization
- Integration with AWS, GCP, Azure, and other cloud providers

### Google DeepMind AI DevRel Team

Since joining in 2025, Schmid has been central to:
- **Gemini API developer skills** — A "Gemini API developer skill" that provides agents with live documentation, boosting success rates from 28.2% to 96.6%
- **Gemini 3 developer guides** — Comprehensive documentation for the latest Gemini model family
- **Gemma 3 introduction** — Developer guide for Google's open model family
- **Gemma 4 documentation portal (Oct 2026)** — Schmid announced the new official Gemma docs at **https://gemma.ai/** (2026-10-15): a single central portal for Google Gemma 4 open-weight models covering capabilities, fine-tuning guides, inference optimizations, educational content on how the models work, interactive WebGPU playgrounds, and partner integrations. See [[entities/gemma-4]].
- **Agent framework collaborations** — Working with ADK, Agno, Browser Use, Eigent, Letta, and mem0
- **Closing the knowledge gap** — Bridging static model knowledge with rapidly evolving software practices

### Blog and Technical Writing

Schmid's blog has been continuously updated since 2021 with hundreds of posts covering:
- LLM deployment and optimization
- Fine-tuning methodologies
- Agent architecture and harnesses
- Cloud infrastructure for AI
- Open model ecosystem analysis

### Gemini Android Computer Use Guide (June 2026)

Schmid published a comprehensive tutorial on controlling Android devices with Gemini 3.5 Flash's native [[concepts/gemini-computer-use]] capability. The guide details the complete screenshot→model→function_call→ADB execution loop, covering all 10 supported mobile actions (`open_app`, `click`, `type`, `long_press`, `drag_and_drop`, `press_key`, `go_back`, `wait`, `list_apps`, `take_screenshot`), the normalized 0–999 coordinate mapping system, and the `ADBBridge` Python class that translates model actions into ADB commands. Accompanied by a full open-source implementation at `google-gemini/gemini-android-computer-use-quickstart` with an automated emulator setup script, this guide represents Schmid's signature approach of making cutting-edge AI capabilities accessible to developers with production-ready code.

### Open Source Contributions

| Repository | Stars | Description |
|------------|-------|-------------|
| deep-learning-pytorch-huggingface | 1,364 | Comprehensive deep learning tutorials with PyTorch and Hugging Face |
| gemini-samples | 1,361 | Practical Gemini API examples and guides |
| clipper.js | 617 | HTML to Markdown converter and web crawler |
| easyllm | 474 | Simplified LLM integration library |
| document-ai-transformers | 394 | Document AI with Hugging Face Transformers |
| huggingface-sagemaker-workshop-series | 242 | Enterprise-scale NLP workshop materials |

### AWS ML Hero Recognition

Schmid was recognized as the **first German AWS Machine Learning Hero** in 2021, acknowledging his contributions to making ML accessible on AWS through:
- SageMaker integration tutorials
- Inferentia and Trainium optimization guides
- Cost-effective deployment strategies using Spot Instances
- Multi-container endpoint architectures

## Blog / Recent Posts

| Date | Title | Summary |
|------|-------|---------|
| 2026-09-30 | Gemini 4 Argon — new frontier model | Schmid announced/amplified **Gemini 4 Argon**: up to **1M output tokens** (from 64K), **$2 in / $10 out** at launch, rolling out to trusted partners first. DeepMind's frontier model for coding, enterprise knowledge work, and cyber defense. See [[events/2026-10-01-gemini-4-argon-release]]. |
| 2026-09-30 | Interactions API on Gemini Enterprise Agent Platform | The **Interactions API** now works on the **Gemini Enterprise Agent Platform** (prev. Vertex AI) with Gemini models, using the same `google-genai` SDK. See [[concepts/gemini/gemini-enterprise-agent-platform]]. |
| 2026-08-21 | Gemini 3.1 Flash Live tops new Artificial Analysis Speech Agent Arena | Schmid highlights that the new blind-preference speech-to-speech arena (artificialanalysis.ai/speech-to-speech/arena) is #1'd by Gemini 3.1 Flash Live — humans prefer talking to Gemini. New evaluation surface for real-time voice agents; tracks live voice conversations with blind user preference. |
| 2026-06-25 | Control an Android Phone with Gemini 3.5 Flash Computer Use | Comprehensive tutorial covering Gemini 3.5 Flash's Computer Use feature for Android — the screenshot→model→function_call→ADB execution loop, 10 supported mobile actions, normalized coordinate mapping, ADBBridge class, and setup instructions. Companion repo at github.com/google-gemini/gemini-android-computer-use-quickstart. See also: [[concepts/gemini-computer-use]] |
| 2026-03-28 | How Kimi, Cursor, and Chroma Train Agentic Models with RL | Analysis of how leading AI companies use RL for agent training |
| 2026-03-24 | Combine Built-in Tools and Function Calling in Gemini Interactions API | Guide to tool integration in Google's agent framework |
| 2026-03-16 | Developer Guide: Nano Banana 2 with Gemini Interactions API | Practical deployment guide for multimodal models |
| 2026-03-10 | How Autoresearch will change Small Language Models adoption | Impact of automated research on SLM ecosystems |
| 2026-03-04 | Practical Guide to Evaluating and Testing Agent Skills | Comprehensive evaluation framework for agent capabilities |
| 2026-02-24 | Writing a Good AGENTS.md | Best practices for agent context files |
| 2026-02-20 | Agents: Inner Loop vs Outer Loop | Architecture patterns for agentic systems |
| 2026-02-17 | Can We Close the Loop in 2026? | Predictions on agent feedback loop maturity |
| 2026-02-13 | Multimodal Function Calling with Gemini 3 and Interactions API | Guide to multimodal agent development |
| 2026-02-01 | The Agent Client Protocol Overview | Framework for agent-client communication |
| 2026-01-21 | MCP is Not the Problem, It's your Server | Best practices for building reliable MCP servers |
| 2025-12 | How to fine-tune open LLMs in 2025 with Hugging Face | Comprehensive guide covering Q-LoRA, Spectrum, Flash Attention, DeepSpeed |

## Related People

- **[[entities/varun-trivedy]]** — Both work on agent harness engineering; Schmid's "2026 will be around Agent Harnesses" framing aligns with Trivedy's DeepAgents work
- **[[entities/thariq-shihipar]]** — Both contribute to the Claude Agent SDK ecosystem; complementary perspectives on harness design and agent architecture
- **[[entities/florian-brand]]** — Both focus on open model deployment and evaluation; Brand on benchmark analysis, Schmid on deployment optimization
- **[[concepts/logan-kilpatrick]]**, ****, ****, **** — Colleagues on the Google DeepMind AI DevRel team
- **[[entities/nathan-lambert]]** — Both active in the open model ecosystem; Lambert at Ai2, Schmid at DeepMind

## X Activity Themes

Schmid's X activity (@_philschmid) typically covers:

1. **Agent harness architecture** — Deep analysis of how infrastructure around models determines real-world performance
2. **Deployment optimization** — Practical guides on reducing costs, improving latency, and scaling LLM inference
3. **Fine-tuning techniques** — Q-LoRA, distillation, Spectrum methods, and when fine-tuning beats prompting
4. **Gemini and Google AI ecosystem** — Updates on Gemini API, Interactions API, Gemma models, and developer tools
5. **[[concepts/mcp]] server design** — Best practices for building reliable, production-grade Model Context Protocol servers
6. **Developer education** — Tutorials, guides, and workshop materials for the broader AI development community
7. **Industry commentary** — Thoughts on the shift from model-centric to infrastructure-centric AI development, the economics of AI deployment
8. **Gemini API CLI + agent skill** (Nov 3, 2026): announced the `gemini-api-cli` skill for the experimental Gemini API CLI — "It gives your agent a CLI to call Gemini models (images, TTS, video, files) without writing one-off scripts" (`npx skills add google-gemini/gemini-skills --skill gemini-api-cli`). See [[events/gemini-api-cli-agent-skill]].

## X Activity Log (Dec 2026)

- **Dec 23 — `google-gemini/demolab` skills via `npx skills add`.** Schmid pointed at
  **[google-gemini/demolab](https://github.com/google-gemini/demolab)** — "Skills, prompts, and
  scripts used to build and reproduce Gemini model demos" — with two install lines to run
  *alongside deep-research*: `npx skills add google-gemini/demolab --skill deep-research` and
  `npx skills add google-gemini/demolab --skill research-visuals`. The durable signal is not the
  repo itself but the **distribution convention**: Google is shipping official agent skills through
  the third-party **`npx skills add`** installer (same pattern Schmid himself used for the
  `gemini-api-cli` skill, and for `warpdotdev-demos`, `elevenlabs/skills`, `togethercomputer/skills`),
  i.e. `npx skills add <org>/<repo> --skill <name>` is converging into a **cross-lab standard for
  distributing first-party agent skills**. Continues his DevRel pattern of surfacing same-day
  Gemini tooling at the agent-usable angle.

- **Dec 22 — Antigravity's one-click Claude Code migration.** Schmid suggested trying "a new harness
  or coding agent during the holidays" with a link to
  [Migrate from Claude Code](https://antigravity.google/docs/migration/claude-code/) — Google
  Antigravity's **single reversible plugin** that imports a Claude Code setup's **MCP servers,
  skills, slash commands, subagents, `CLAUDE.md` instructions, and plugins**. The durable fact:
  Antigravity now treats Claude Code as a **first-class migration source**, explicitly mapping each
  Claude Code artifact type onto its Antigravity equivalent — a competitive move to lower switching
  cost into the [[entities/google-antigravity|Antigravity]] harness. (logged; folded on
  [[entities/google-antigravity]]).

- **Dec 16 — Gemini Decision 2 + Decisions API on Google Cloud.** Schmid amplified the
  **Gemini Decision 2** launch blog (*"Read more"*) and, in two replies, pushed its availability in
  **Google Cloud**: *"In Cloud now"* / *"Now supported"*, both pointing at the new
  [Decisions API overview](https://docs.cloud.google.com/gemini/platform/models/capabilities/decisions).
  The Decisions API is described as *"a stateless single-pass interface for evaluating yes-or-no,
  multiple-choice, and rubric-scored questions with calibrated probabilities"* — i.e. the production
  Cloud deployment surface for the [[concepts/gemini/gemini-decision-2|Gemini Decision 2]] decision
  model (and the `concepts/decision-model-playbook` pattern). For agents the calibrated-probability
  output is what makes a decision model usable as a cheap routing / gating / scoring primitive. This
  continues his DevRel pattern of surfacing same-day Gemini capabilities at the agent-useful angle.
  Raw: `raw/articles/2026-12-16_googlecloud_gemini-decisions-api-overview.md`.

## X Activity Log (Nov 2026)

- **Nov 28 — autonomous-loop case study: Gemini 4 Neon on his own Next.js blog.** Schmid ran a
  single prompt (*"Make it faster, cheaper on @vercel, modern web standards and don't change how it
  looks"*) against **Gemini 4 Neon** ([[concepts/gemini/gemini-4-neon|Gemini 4 Neon]]) overnight; across **13 autonomous runs** it converted
  accidentally-dynamic Next.js routes to 100% static/SSG, built a cached Sharp AVIF/WebP + OG-image
  pipeline, scoped CSS/JS per route, and added Speculation Rules, **verifying every run with
  pixel-level desktop+mobile screenshots and auto-reverting regressions** ([parent tweet](https://x.com/_philschmid/status/2126701934010630545),
  [blog](https://www.philschmid.de/)). Headline 24h results at +63% traffic: mobile LCP 912→380 ms
  (2.4×), daily infra cost $0.36→$0.16 (−55%), compute 0.94→0.01 GB-h/day (−99%), client JS −40%,
  CSS −54%, 27/27 pixel-matched. Load-bearing pattern for the wiki: the **screenshot-verification +
  git-commit + auto-revert-on-regression loop** is the same harness-safety idea as
  [[concepts/dev-state-sandbox-snapshots-for-coding-agents]] — visual acceptance gating that lets an
  agent refactor a live site without changing its appearance. He also surfaced Chrome's
  [modern-web-guidance](https://github.com/googlechrome/modern-web-guidance) repo, which injects
  current web best practices into coding agents (a guardrail against agents writing dated web code).
  This is a DevRel hands-on endorsement of Gemini 4 Neon; treat the vendor-run metrics as claims.

- **Nov 12 — Gemini 4 Hydrogen hands-on endorsement**: Schmid posted a long-form endorsement of the day's [[concepts/gemini/gemini-4-hydrogen|Gemini 4 Hydrogen]] launch — "Today, we're shipping Gemini 4 Hydrogen in @GoogleAIStudio, the Gemini API! It became my daily driver for day-to-day fast execution, research loops and is a great subagent, paired with Carbon. Hydrogen is great at the fast code-to-test loops." He cited **outperforming Argon on Artificial Analysis**, **57% on Terminal-Bench 4.0**, **four thinking levels (low / medium / high / xhigh)**, and **$1.50/$7.50 pricing with a free tier in Google AI Studio and the Gemini API**, plus rollout to paid Google AI Pro/Ultra subscribers in Antigravity, the Gemini App and Google Search. His follow-up reply pointed at the AI Studio playground (`?model=gemini-4-hydrogen`) and the official "What's new & migration guide" docs. Note the framing tension worth keeping: Schmid positions Hydrogen as a **subagent / fast code-to-test executor alongside Carbon**, while Willison's pelican-grid testing reports a **stark quality drop** vs Carbon/Argon — Schmid's pitch is throughput-per-dollar, not frontier quality. See `raw/articles/blog.google--introducing-gemini-4-hydrogen.md`.
- **Nov 23 — Gemini API file slicing controls (launch amplification).** Schmid pushed the official announcement of **native file slicing controls** in the Gemini API ([blog post](https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls/)), his usual devrel pattern of surfacing a same-day API capability at the agent-useful angle. The capability: pass PDFs, Office/OpenDocument files, audio and video to the API and request **only the pages, cell ranges, media segments and layers** you need — *"billing tokens only for the parts Gemini inspects."* For agents the load-bearing features are (a) **upload once, slice across turns** via a Files API URI, (b) the agent specifying the slice **inside a `function_result`**, and (c) the **skim-cheap-then-zoom-in** pattern (extracted text → high-res page image). Google's own motivation statement is an agent-harness argument: without server-side slicing, agents have to run *"LibreOffice, PDF renderers, and ffmpeg inside the client harness,"* which *"forces enterprise platforms to maintain per-user sandboxes just to slice files."* That is the same harness-bloat cost as [[concepts/stateful-api-emulators]] and the sandbox tiers in [[concepts/agent-sandbox-patterns]] — capability pushed server-side to shrink what the sandbox needs. Raw: `raw/articles/2026-11-23_blog.google_gemini-api-file-slicing-controls.md`.
