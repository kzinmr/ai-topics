---
title: "MiniMax-M4 (technical report abstract, GitHub README)"
source: https://github.com/MiniMax-AI/MiniMax-M4
author: MiniMax
published: 2026-12-03
fetched: 2026-12-04
type: article
sha256: 053b51d67c3b5858536fb995e0b36662bfc621e9776e16b3ee9c5b8cf90e30f7
---

Release Status: We will release the weights soon. Introducing MiniMax-M4. MiniMax-M4 Technical Report (PDF).

We present MiniMax-M4, an open-weight, natively multimodal Mixture-of-Experts (MoE) model with 2.74T total parameters, 66B active parameters per token, and a 1M-token context window. To continue scaling model intelligence, we maximize compute efficiency through deep model-system co-design while expanding our usable compute capacity across a broader range of accelerators. Through hardware-aware model design, we push training and inference workloads to the hardware power wall, achieving high compute utilization. To mitigate HBM capacity constraints across diverse hardware, we introduce MiniMax Sparse Attention 2 (MSA2) alongside MFlashKV, enabling runtime KV caches to be offloaded directly to SSDs without compromising latency. Building on these foundations, we adopt a scale-out-then-scale-in strategy to scale the compute devoted to reinforcement learning (RL): we scale out across multiple clusters, collaborating with domain experts to train specialized models in parallel, and then scale in by consolidating their capabilities into a single unified model via multi-teacher on-policy distillation (MOPD). Evaluations show that M4 advances the intelligence frontier of open-weight models, demonstrating competitive performance on long-horizon coding and agentic tasks. At the same time, it delivers high inference efficiency — on the Ascend 950DT accelerator, M4 achieves higher throughput and lower latency than many smaller open-weight models running on GB300.

## HN discussion highlights (item 50747624, 514pts, 174c)

[ecshafer] There are a lot of AI companies releasing models that hit that GLM 5.3, Deepseek 4.1 range. But not a lot, just Google, Openai, Anthropic that is hitting this next tier up.
[thisisauserid] Only one of the companies you've mentioned uses their own chips. If they're all neck-and-neck, the future looks less unknown if you factor that in.
[YetAnotherNick] GLM 5.3, Deepseek 4.1 etc are in the range of best models Google and OpenAI had ~3 months back (Any model in Gemini 3, GPT 5 series).
[jbellis] DeepSeek is almost unique in beating GPT-5.6 at uncontaminated coding benchmarks. The only other lab that does is Moonshot. GLM (not flash) is luna class.
[arthur-st] First we'll need to figure out if the movement can actually happen when their access to distillation of top proprietary models is hampered.
[skeledrew] They don't really need distillation as much as better hardware. It's the export controls that're the real kicker.
[jiraiyasarutobi] That is insane. They managed to get insane cost efficiency for serving on Huawei chips. Even more so than GB300. Maybe Jensen's fears were warranted.
[bigbadfeline] The top proprietary models are running out of training data themselves and their quality curve is clearly flattening.
