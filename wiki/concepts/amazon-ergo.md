---
title: "Amazon Ergo"
type: concept
created: 2026-12-02
updated: 2026-12-14
tags: [open-weight, amazon, model-release, aws, model-economics, open-source, business-model, us-china-ai-race]
confidence: medium
related: ["[[concepts/open-source-ai]]", "[[concepts/open-weight-vs-closed-llm-gap]]", "[[concepts/open-weights-licensing-tightening]]", "[[concepts/open-weight-ai-regulation]]"]
sources: ["[[raw/articles/2026-12-02_aboutamazon_amazon-ergo]]", "[[raw/articles/2026-12-14_burritt-ergo_a-1-1-trillion-parameter-ai-on-a-499-laptop-comp]]"]
---

# Amazon Ergo

Amazon's first open-weights LLM, announced 2026-12-01 as "a fast, cost-effective open-weights model." It was the #2 front-page story on Hacker News (~1539 points, 606 comments) and immediately became a case study in how a hyperscaler uses open weights as a cloud-acquisition play rather than a pure research contribution.

## Overview

Ergo is Amazon's entry into the open-weights market, released alongside a TechCrunch framing that positions it as a way "to protect enterprise exhaust" (i.e. let enterprises run models on their own data without it leaving AWS). Unlike the community-driven open-weight labs (Mistral, Qwen, DeepSeek), Ergo ships from a hyperscaler whose revenue model is selling compute, which shaped both its licence and its reception.

## The licence

The licence is permissive for most uses but contains a clause that drew the most attention:

- If you earn **more than $20M offering Ergo as a service**, you must sign a **separate agreement with Amazon**.
- Absent direct resale, general use, fine-tuning, and deployment are broadly allowed.

HN commenters (`suthakamal`) read this as Amazon reserving the right to tax third-party *inference* of its own model, i.e. protect the AWS inference margin even while "opening" the weights.

## Analysis: why a hyperscaler opens weights

The dominant HN interpretation was commercial, not altruistic:

- **"Data centers are the moat, not models"** (`quicklywilliam`): open weights commoditize the model layer while Amazon monetizes hosting. "There is nowhere else to run it other than pay AWS" (`everfrustrated`), "designed specifically to run on their hardware" (`RussianCow`, compared to the Aurora/ElastiCache playbook).
- **Bedrock margin logic** (`hodder`): open-weight models "drive up Bedrock margins" by weakening the frontier-lab oligopoly; less lab spend → more Bedrock spend. Amazon also holds stakes in Anthropic/OpenAI and sells their closed models through Bedrock, so Ergo complements rather than cannibalizes (`conradkay`).
- **Geopolitical gap-filling** (`hgoel`): a credible Western open-weight option matters if the US government wants to suppress Chinese open weights; "many things don't need frontier intelligence while preferring the control of an open-weight model."
- **Cost-effectiveness = "cheaper than the competition"** (`no_function`): skeptics noted the real selling point is being cheaper than the frontier labs, which are "incentivized to overcharge for AI."

## Assessment

Ergo is best understood as **open-washing with a compute hook**: genuinely open weights, but with a licence and hardware optimization that route high-value inference back to AWS. Its significance for the wiki is that it marks the moment a top-3 hyperscaler joined Meta in the open-weights tier, changing the strategic map that [[concepts/open-source-ai]] and [[concepts/open-weight-vs-closed-llm-gap]] describe. Confidence is `medium` on the commercial-intent read (it is inference from HN commentary and the licence text, not an Amazon statement).

## Reception update (2026-12-03)

The HN thread (item 50718402, 1,795p) hardened the strategic reading: the $20M-as-a-service clause is widely interpreted as protecting AWS inference margin (`suthakamal`, `RussianCow` — "designed specifically to run on their hardware", same playbook as Aurora/ElastiCache), while `hgoel` and `whateveracct` read it as a government-adjacent move to give the Western market a non-Chinese open-weight option and undercut Anthropic/OpenAI oligopoly pricing. Amazon's partial ownership of both Anthropic and OpenAI (`conradkay`) complicates the "undercut the labs" reading — Bedrock monetizes all of them.

A beehiiv AI digest the same day framed the release as "Amazon releases Ergo, **America's strongest open model**" — a narrative that only holds comparatively: per Artificial Analysis v5 (~38), Ergo tops *US* open weights (above Thinking Machines' Inkling 2 Small) but trails China's Kimi K3.1 Pro (low 40s). The claim's real content is the gap-closing: six months behind closed GPT-5.5, the first US open-weight model in the 4–6-month band Chinese models have held. See [[concepts/amazon-ergo-interconnects-podcast-21]] for Lambert's quantitative check on the same framing.

## Hardware & architecture detail (SemiAnalysis, 2026-12-04)

SemiAnalysis's Re:Invent deep dive adds the silicon-side picture the official post omits: Ergo is a **1.1T-parameter MoE** whose architecture is deliberately **conservative — nothing new since DeepSeek R1** (no gated attention / attention-sink work, no hyper-connections), with two exceptions: **ReLU^2 FFN experts** (NanoGPT-speedrun / Nemotron lineage, instead of SwiGLU) and a **variance-preserving gated residual stream on top of Sandwich Norm** (plus per-head QK-norm), all aimed at training stability and quantization friendliness rather than benchmark wins.

Ergo is also the launch model for **Trainium3SR (Trn3SR)**, Amazon's new SRAM-based decode chip (4 GB SRAM/package, ~400 TB/s, 2,200 tok/s/user = 5x Trn3 alone; UltraSpeed vs UltraEfficient/AFD modes). Amazon is now selling Annapurna silicon externally on a merchant basis (Trainium + Graviton5). Full hardware breakdown: [[concepts/custom-ai-silicon#Annapurna Goes Merchant: Re:Invent 2026 Deep Dive (SemiAnalysis, December 2026)]].

(Source: raw/newsletters/2026-12-04-semianalysis-the-everything-store-now-sells-annapurna-silicon-FULL.md)

## Pricing (Bedrock)

Amazon lists Ergo at **$1 per million input tokens** on Bedrock — aggressively cheap, consistent with the strategic reading that the open-weight release is a Bedrock-margin play (draw workloads onto Amazon inference rather than the frontier-lab APIs). Corroborated by the *AI by Aakash* digest (Dec 5, 2026) noting "it's $1 per million input tokens on Bedrock, cheap."

## First CPU-only offline run on a 16 GB laptop (Ken Rheingans, Dec 10, 2026)

Ken Rheingans (The Burritt Center) reports what he believes is the **first CPU-only execution of Ergo on any machine with 16 GB of RAM** — running the full **1.1T-parameter, 622 GB** build (36× the machine's memory), **entirely offline, no network/account/cloud**, on a **$499** Costco-sale Acer Aspire Go 15 (16 GB LPDDR5, 4-core AMD Ryzen 5 Zen 2, iGPU unused). The model is used **exactly as Amazon published it** — MXFP4 expert weights, no further quantization or pruning ("nothing cut, nothing shrunk"); all speed comes from how the engine *reads and schedules* the model.

**Engine — "stream it, don't load it" (four ideas):**
- **Stream from 3 drives at once** at ~3.7 GB/s, keeping only a small working slice in RAM.
- **Read ahead** of the processor: 126 reader threads prefetch up to 3 layers ahead.
- **Read only the experts needed** — MoE sparsity means each token consults 8 of 256 experts, ~3% of expert weights.
- **Speculative decoding** — a small draft model proposes several tokens, Ergo verifies them in one expensive pass (answer identical, faster).

**Measured:** ≈90 min for a one-page expert answer (a 473-word photosynthesis explanation took 93 min); ~0.21 output tok/s on a translation task. A 2019 Dell Precision 7540 (i7-9850H, 128 GB) ran the same model offline at **0.79 tok/s** (~3.7× faster). Framing is **not agentic/vibe-coding** (needs sub-second calls) but *one hard question answered by a frontier-class model on a machine you own* — air-gapped privacy (lawyer/executive/homeschool docs never leave the room) and resilience. Draws ~44 W under load → a folding solar panel + power station can run it off-grid (~4 h sun per expert answer). HN 50868221 (86p).

Confidence: `medium` — single practitioner report, self-published, no third-party reproduction; but the speed math (0.21 tok/s × 90 min ≈ 1100 tokens) is internally consistent. See [[concepts/local-llm/llama-cpp]] and [[concepts/model-quantization]] for the streaming/quantization mechanics this exploits.

## Related Pages

- [[concepts/amazon-ergo-interconnects-podcast-21]] — Nathan Lambert's Interconnects Podcast #21 reaction (Ergo + US-China gap + 2027 RSI)

- [[concepts/open-source-ai]] — the broader open-source AI movement and Western vs China strategies
- [[concepts/open-weight-vs-closed-llm-gap]] — how open weights compare to frontier closed models
- [[concepts/open-weights-licensing-tightening]] — the trend of adding commercial clauses to open licences
- [[concepts/open-weight-ai-regulation]] — policy angle on Western open-weight alternatives
- [[entities/hetzner-ai]] — EU inference provider in the same compute-as-moat space

## Sources

- Raw: [[raw/articles/2026-12-02_aboutamazon_amazon-ergo]]
- HN discussion: https://news.ycombinator.com/item?id=50718402
- SemiAnalysis Re:Invent 2026 deep dive: raw/newsletters/2026-12-04-semianalysis-the-everything-store-now-sells-annapurna-silicon-FULL.md
- Primary: https://www.aboutamazon.com/amazon-ergo
- Same-day beehiiv digest ("America's strongest open model" framing): `raw/newsletters/2026-12-02-amazon-releases-ergo-america-s-strongest-open-model.md`
