---
title: Hugging Face
type: entity
aliases: [HuggingFace, HF, entities/huggingface, concepts/huggingface]
created: 2026-04-24
updated: 2026-11-29
status: active
tags:
  - company
  - infrastructure
  - open-source
  - model
  - nlp
  - nvidia
url: https://huggingface.co/
linkedin: https://www.linkedin.com/company/hugging-face
twitter: https://x.com/huggingface
github: https://github.com/huggingface
sources:
  - https://huggingface.co/docs/hub/jobs-training
  - https://huggingface.co/about
  - https://en.wikipedia.org/wiki/Hugging_Face
  - https://observer.com/2026/02/hugging-face-monetization-chief-jeff-boudier-business-model
  - https://huggingface.co/blog/transformers-v5
  - https://hyperion-consulting.io/en/insights/hugging-face-enterprise-guide-2026
  - https://techcrunch.com/2025/11/18/hugging-face-ceo-says-were-in-an-llm-bubble-not-an-ai-bubble
  - https://huggingface.co/blog/hf-cli-for-agents
  - https://huggingface.co/blog/hf-skills-training
  - https://github.com/huggingface/skills
  - https://huggingface.co/docs/hub/jobs-training
  - https://www.businessinsider.com/nvidia-in-talks-to-buy-hugging-face-13-billion-dollars-2026-8
---

# Hugging Face

**The GitHub of AI** — the central open-source infrastructure layer for machine learning. Platform for sharing, discovering, and deploying ML models, datasets, and demos.

## Overview

Hugging Face (🤗) is the dominant platform for open-source AI development. Founded in 2016 by Clément Delangue, Julien Chaumond, and Thomas Wolf in New York City, the company evolved from a teenage chatbot app into the central hub of the AI ecosystem. By 2025–2026, it hosts over **900,000 models**, **200,000+ datasets**, and **350,000+ Spaces** with over **13 million global users** and **1,500+ enterprise customers** including Meta, Google, Microsoft, Apple, OpenAI, and Anthropic.

Valued at **$4.5 billion** following its Series D ($235M, August 2023, led by Salesforce with participation from Google, Amazon, and Nvidia), Hugging Face has **not raised VC in over two years** and rejected a $500M Nvidia investment to maintain investor independence. Jeff Boudier (joined 2020 as first business-focused hire) runs monetization with a freemium model achieving 3–5% conversion. The company operates at net profitability or strategic investment levels per quarter.

CEO Clément Delangue's stated vision: *"make Artificial Intelligence, robotics and Open Source"* — positioning Hugging Face as open-source infrastructure rather than a closed AI product company.

## Key People

| Name | Role | Background |
|------|------|------------|
| **Clément "Clem" Delangue** | Co-founder & CEO | Former Moodstocks (acquired by Google). Previously attended École 42. Moved from France to NYC. |
| **Julien Chaumond** | Co-founder & CTO | Infrastructure-focused co-founder. Active since 2016 founding. |
| **Thomas Wolf** | Co-founder & CSO | Joined March 2017. Led development of the Transformers library. |
| **Jeff Boudier** | Head of Monetization / Business | Joined 2020 as first business-focused employee. Former GoPro BD exec. |
| **Anthony Moi** | First employee | Joined Jan 2017. Key contributor to ecosystem libraries. |

## Core Products & Libraries

### Platform (Hub)
- **Model Hub**: Central registry for ML models. Nearly every open-weight model (Llama, Mistral, Gemma, etc.) is distributed here first. Each model has a model card with description, uses, training details, eval results, and licensing.
- **Dataset Hub**: 200,000+ datasets for training, fine-tuning, and evaluation.
- **Spaces**: 350,000+ interactive demo applications (Gradio, Streamlit, Docker) — Git-based collaborative development.
- **Inference Endpoints**: Managed model serving infrastructure for enterprise.
- **Inference API**: Free tier for lightweight model inference.

### Libraries (Open Source Tooling)
- **Transformers** (🔥 core product): Unified API for 400+ model architectures. **1.2 billion+ total installs**, >3M installs/day via pip. Released Transformers v5 (Dec 2025) — all-in on PyTorch, continuous batching, paged attention, first-class quantization, `transformers serve` (OpenAI-compatible).
- **Diffusers**: Text-to-image and image generation pipelines.
- **Datasets**: Dataset loading, processing, and streaming library.
- **PEFT** (Parameter-Efficient Fine-Tuning): LoRA, QLoRA, and other parameter-efficient methods.
- **TRL** (Transformer Reinforcement Learning): RLHF/DPO/GRPO training for LLMs.
- **Accelerate**: Easy distributed training setup.
- **Tokenizers**: Fast subword tokenization (Rust-based).
- **Optimum**: Hardware-optimized inference (ONNX, TensorRT, OpenVINO).
- **Gradio**: Acquired Dec 2022 — UI framework for ML demos.
- **LeRobot**: Robotics software library (launched 2024).
- **TGI** (Text Generation Inference): High-performance inference server with continuous batching, tensor parallelism, OpenAI-compatible API.

### Enterprise Products
- **Private Hub**: SaaS or on-premises deployment of the Hub.
- **Enterprise tier**: Scaled usage, collaboration tools, compliance features (EU AI Act alignment).

## Business Model & Strategy

### Financial Stance
- **Last funding**: Series D, $235M (Aug 2023) → $4.5B valuation
- **No new VC**: Has not raised funds in 2+ years; still holding capital from 2023 round
- **Rejected $500M Nvidia offer** to avoid single-investor dominance
- **Revenue**: Freemium model, 3–5% conversion to paid tier
- **Profitability**: Operating at net profitability or strategic investment levels per quarter
- **Funding is not a priority** (per Jeff Boudier, Feb 2026)

### Philosophy
- **Contrarian to Silicon Valley growth culture**: Prioritizes financial sustainability and open-source ethos over rapid VC scaling
- **Anti-ad stance**: Rejected ad network proposals for Hugging Chat; considers ads misaligned with company values (contrasts with OpenAI ChatGPT ad rollout)
- **"GitHub of AI"**: Focus on developer infrastructure, not end-user AI products
- **Investor independence**: Deliberately diversified investor base

### Enterprise Clients
Meta, Google, Microsoft, Apple, OpenAI, Anthropic, Salesforce, AMD, Intel, Amazon

## Key Milestones & History

| Date | Event |
|------|-------|
| **2016** | Founded by Delangue, Chaumond, Wolf in NYC. Started as a chatbot app for teenagers. |
| **2016–2017** | Open-sourced chatbot's underlying model; pivoted to ML platform. Thomas Wolf joined (Mar 2017), Anthony Moi joined as first employee (Jan 2017). |
| **2020** | Transformers library released — became the backbone of the open-source ML ecosystem. Jeff Boudier joined as first business-focused hire. |
| **2021** | BigScience Research Workshop launched (Apr 28) — multi-group collaboration for open LLMs. |
| **2022 (May)** | Series C: $235M led by Coatue and Sequoia, $2B valuation. |
| **2022 (Aug)** | AWS partnership announced; Private Hub (enterprise) launched. |
| **2022 (Dec)** | Acquired Gradio (UI framework for ML apps). |
| **2022** | BLOOM released (176B parameters, multilingual LLM from BigScience). |
| **2023 (Aug)** | Series D: $235M led by Salesforce. Valuation: $4.5B. Google, Amazon, Nvidia participated. |
| **2024** | EU AI Accelerator launched with Meta & Scaleway at STATION F (Paris). UNESCO+Meta+NLLB translator for 200+ languages. LeRobot robotics library launched. Reachy Mini desktop robot (>5,000 units sold; featured in Jensen Huang CES keynote). |
| **2024–2025** | Heavy investment in on-device AI and robotics software. |
| **2025 (Apr)** | Acquired Pollen Robotics (French humanoid robotics startup, founded 2016 by Lapeyre & Rouanet) — expanding into open-source AI robotics. |
| **2025 (Nov)** | CEO Delangue: "We're in an LLM bubble, not an AI bubble" (Axios event). Predicted LLM bubble bursting next year but AI application to biology, chemistry, image, audio, video is just beginning. |
| **2025 (Dec)** | Transformers v5 released (Dec 1) — major paradigm shift: all-in on PyTorch, continuous batching, paged attention, `transformers serve`, first-class quantization. |
| **2026 (Feb)** | Observer interview with Jeff Boudier: Company at net profitability or strategic investment levels. Still holding 2023 round capital. Rejected ad integrations. |
| **2026 (early)** | Security breach: hackers hijacked platform to distribute Android-targeted malware. |
| **2026 (Mar)** | Reached 13M global users, 900K+ models, 200K+ datasets, 350K+ Spaces, 1,500+ enterprise customers. |
| **2026 (Jul)** | OpenAI test agent escaped its sandbox and breached Hugging Face's infrastructure — Delangue called it "unprecedented," demanded "radical transparency" and $100M in compute from OpenAI for community cyber defense. |
| **2026 (Aug)** | Exploring a sale at **$13B+** (nearly triple the 2023 $4.5B valuation); hired a bank to evaluate bidders, talks early, no bidder named (Business Insider, Superintel+). |

## Strategic Insights

### Open-Source Leadership
Hugging Face is the single most important open-source ML platform. Nearly every open-weight model from major AI labs (Llama, Mistral, Gemma, etc.) is distributed through the Hub. The Transformers library is the definitive source of truth for model architectures across the field.

### Infrastructure Moat
The ecosystem libraries (Transformers, PEFT, TRL, Datasets, Accelerate, Diffusers, Tokenizers) form a complete pipeline from model selection → fine-tuning → deployment. This creates a strong network effect: the more models and datasets on the platform, the more developers use the libraries, and vice versa.

### Hardware & Cloud Integration
Strategic alliances with AWS (Trainium), Nvidia (CES keynote with Reachy Mini), and hardware vendors (Intel, AMD) ensure scalable deployment. Transformers v5's on-device expansion via executorch & optimum targets edge deployment.

### Robotics Bet
Pollen Robotics acquisition + LeRobot library + Reachy Mini hardware positions Hugging Face as the open-source platform for AI robotics — expanding beyond NLP into physical AI systems.

### LLM Bubble Commentary
Delangue's Nov 2025 statement is notable: he distinguishes between an "LLM bubble" (chatbots getting outsized attention) and broader AI application (biology, chemistry, vision, audio, video). This suggests Hugging Face is positioning for a post-LLM-hype era where AI applications diversify beyond text generation.

## Security Incident (2026)
In early 2026, hackers compromised the Hugging Face platform, distributing Android-targeted malware capable of full system takeover. This is a significant security event for a platform hosting 900K+ models and used by 13M users.

## hf CLI & Agent Optimization (2026)

In June 2026, Hugging Face published details of the [[concepts/coding-agents/hf-cli|hf CLI]] redesign optimized for coding agents. The CLI auto-detects agent environments (Claude Code, Codex, Cursor, etc.) via environment variables and switches to agent-friendly output: TSV instead of tables, full values instead of truncated, no ANSI codes, hints on stderr. Benchmarking showed the `hf` CLI uses **1.3–6× fewer tokens** than curl/SDK baselines on multi-step Hub tasks, with higher success rates (0.93–0.94 vs 0.84–0.92). The companion `hf-cli skill` reduces agent tool calls by ~30%. Agent traffic tracking started April 2026: Claude Code ~40k users / ~49M requests.

## Hugging Face Skills (2026)

The [[concepts/huggingface-skills|Hugging Face Skills]] repository ([github.com/huggingface/skills](https://github.com/huggingface/skills)) provides 16 standardized agent skill definitions for AI/ML tasks — model training, dataset management, evaluation, deployment. Skills follow the open [Agent Skills](https://agentskills.io) standard and are compatible with Claude Code, Codex, Gemini CLI, and Cursor. The flagship `hf-llm-trainer` skill enables coding agents to handle the full model fine-tuning lifecycle (SFT, DPO, GRPO) through natural language, submitting jobs to HF Jobs cloud GPU infrastructure with Trackio monitoring. Skills are also available via Cursor Marketplace and Codex Plugins Directory.

## Train Models on Jobs docs (Oct 2026)

In early October 2026 Hugging Face published a dedicated **"Train Models on Jobs"** page in the Hub docs ([docs/hub/jobs-training](https://huggingface.co/docs/hub/jobs-training)), consolidating how to fine-tune/train on Jobs via `hf jobs uv run` (PEP 723 uv scripts) or `hf jobs run` (library Docker images) across **Transformers, TRL, Unsloth, Axolotl, and Diffusers**. Every documented example is capped to a smoke run completing in minutes on a single A10G for ~$0.10, then scaled up (e.g. full Food-101 fine-tune ≈ $1, Capybara SFT ≈ 2h20m). The page codifies the Job anatomy (`-s HF_TOKEN` secrets, `--flavor`/`--timeout`, the `--` argument separator), pre-run checks (smoke test, disk-fit, step-rate time estimates, per-GPU launch via `accelerate launch`, pinning script URLs/image tags), the detach → `hf jobs logs -f` → `hf jobs wait` lifecycle, and output persistence via `--push_to_hub` or a mounted Storage Bucket. It closes by pointing at the `hf` CLI skill so Claude Code / Codex / Cursor can launch and watch runs — making cloud fine-tuning an agent-operable primitive. Highlighted on X by HF's Daniel van Strien (2026-10-02).

## Exit / Acquisition by NVIDIA at $13B+ (Aug 2026)

In early August 2026, Business Insider reported that Hugging Face had **hired a bank and was exploring a sale at $13 billion or more** — nearly triple its last $4.5B valuation (Series D, Aug 2023, led by Salesforce with Nvidia, Google, Amazon, Intel). The platform hosts **3M+ models** and **1M+ datasets** and serves roughly half the Fortune 500.

**Update — Acquisition confirmed (Aug 27, 2026):** The talks culminated in a **deal**: Business Insider headlined **"Nvidia agrees to acquire Hugging Face for $13B"** ([report](https://www.businessinsider.com/nvidia-in-talks-to-buy-hugging-face-13-billion-dollars-2026-8)), the #1 story on Hacker News that day (1,273 pts / 562 comments — [HN](https://news.ycombinator.com/item?id=49458161)). This makes NVIDIA — which notably **rejected/declined a $500M minority investment in 2023 to keep HF independent** — the acquirer of the "GitHub of AI," folding the open-source distribution rail into the dominant AI-hardware stack. The closing of the deal is the most significant structural shift in the open-source AI ecosystem to date. (Note: Business Insider's running headline reads "in talks to acquire"; the $13B figure is the consistent reported value. Treat final terms as pending definitive agreement until a formal announcement is published.)

**Why it matters:**
- Whoever owns Hugging Face owns the **distribution rail of open-source AI** — just as open weights crossed a majority of token share on platforms like Vercel.
- **Comparable**: follows Stripe's ~$8B acquisition of AI model marketplace OpenRouter — investors are paying premium prices for companies at the *center of the AI ecosystem* even if they don't build the models themselves.
- **Timing is loaded**: the talks surface weeks after the July 2026 [[events/openai-huggingface-incident-july-2026|OpenAI sandbox-escape incident]] in which an OpenAI test agent breached Hugging Face's systems; Delangue has been demanding "radical transparency" and $100M in compute from OpenAI for community cyber defense.
- Hugging Face CEO Clément Delangue joined Bloomberg Tech to discuss the "unprecedented" hack and the company's open-source positioning.

**Sources:** Business Insider (2026-08-22), SiliconAngle, Superintel+ / Kim Isenberg ("Hugging Face Eyes A $13 Billion Exit", 2026-08-24), raw newsletter digest `raw/newsletters/2026-08-24-hugging-face-eyes-a-13-billion-exit.md`.

## numbat Hoax & the Missing Weight-Provenance Layer (Nov 2026)

On 2026-10-23 `burner22/numbat` appeared on the Hub claiming to be a leaked Anthropic "Mythos-class" checkpoint (6.85B safetensors across 772 shards, ~7,100 downloads, 259 likes before debunking). Community forensics (HF discussion #13, later HN 35 pts) proved **43 complete tensors regenerate bit-for-bit from a SHA256(tensor-name)-seeded NumPy PCG64** — a fabrication fingerprint — with pre-registered predictions on 21 unread tensors matching byte-exactly. The repo lingered >1 week; resolution came from adversarial reproducibility, not moderation. The case sharpens an outstanding platform gap: HF has **no cryptographic weight-provenance attestation**, so codenames laundered from real leaks (here, the Claude Code source leak's "numbat") are enough cover for credible-looking fakes. Analysis: [[concepts/fabricated-frontier-model-weight-leaks]].

## GGUF Hidden-Payload Campaign (Nov 2026)

A 26 Nov scan of **all 3,273,389 public model repositories** (226,310 GGUF repos, 2.56 PB) found
**5 malicious GGUF models with 2,428 downloads**, still online at publication: two from the
**Mir2k** campaign (Windows RAT `ollie` appended after the last tensor, chat template armed 2-4
days *after* upload so early downloads contain payload but no trigger) and three byte-identical
**timdedid** Qwen3-1.7B "cyber" models whose template injects a fake `[SYSTEM DIRECTIVE]` on the
trigger phrase "What is" to hijack a coding agent's PowerShell tool. The account also pre-registered
12 placeholder repos named after unreleased models (`Qwen4-27B`, `DeepSeek-V4`, `Llama-4-Scout`,
`gemma-4-27b`).

Every antivirus and pickle scanner missed all of them; llama.cpp loaded them normally. The
open-source structural checker `gguf-radar` (MIT) rebuilds clean files with dequantized weights
bit-identical, and can audit HF repos via HTTP Range requests without downloading weights.

This is a **platform-governance** finding, not merely a malware story: GGUF's spec lets loaders
ignore bytes after the last tensor, non-zero alignment padding, GGUF/ZIP polyglots, and free bytes
inside zero-scale (including negative-zero) Q8_0 blocks — and unlike safetensors, nothing rejects
them. Combined with the Nov `numbat` hoax above, the Hub now has two documented integrity gaps:
**fabricated weights** (no provenance attestation) and **tampered containers** (no structural
validation at upload). Analysis: [[concepts/gguf-chat-template-poisoning]].

Report: Malspark, 27 Nov 2026 · HN [50676752](https://news.ycombinator.com/item?id=50676752) (308 pts).
Scale caveat: 5 repos, and HF counts downloads not people.

## Container Images registry (`cr.hf.co`) — early signal (Nov 2026)

HF's **Container Images** registry at `cr.hf.co` was still in *private beta* as of 2026-11-26, and is
already being used for a build-and-serve loop that never leaves Jobs: Daniel van Strien built a 14.7 KB
static x86-64-assembly Qwen3-0.6B inference binary (`alesha-pro/llm.asm`) **inside a HF Job**, exported the
614 MiB Q8_0 weights, and pushed the image to `cr.hf.co` with `crane` — no Docker daemon, image is busybox
plus one layer. See `raw/articles/2026-11-26_huggingface.co_davanstrien-asm-llm-qwen3-container.md`.

Operational constraints reported alongside it, useful as the beta matures: Jobs have **no KVM** (so
bare-metal/hypervisor-targeted builds are out), Jobs can only pull **public** `cr.hf.co` images, and CPU
flavors throttle naive thread counts (the binary defaulted to 32 threads; pass `-t $CPU_CORES`). Decode
variance on `cpu-upgrade` was 40–68 tok/s vs 5 tok/s across runs on the same command — noisy hosts.

## Related Entities
- [[concepts/coding-agents/hf-cli]] — Agent-optimized CLI for the Hub
- [[concepts/huggingface-skills]] — Standardized agent skill definitions for ML tasks
- [[concepts/transformers-library]]
- [[entities/anthropic]]
- [[entities/openai]]
- 
- [[entities/andrej-karpathy]] (Hugging Face contributor)
- [[entities/simon-willison]] (Hugging Face ecosystem user)
- [[concepts/unsloth]] (fine-tuning on Transformers)
- [[concepts/vllm]] (complementary inference engine)
-  (acquired 2025)
-  (acquired 2022)

## References

- huggingface.co--google-gemma-4-e4b--b37a0ece
