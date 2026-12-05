---
title: gilesthomas
description: Machine learning researcher, educator, and software developer. Founder of PythonAnywhere. Publishes detailed technical articles on LLM internals, smolagents, training, and inference optimization. Known for accessible, first-person explanations of complex ML concepts built on hands-on experimentation.
url: https://gilesthomas.com
type: entity
updated: 2026-12-05
aliases: [gpjt, Giles Thomas]
tags:
  - person
  - developer-tooling
  - huggingface
  - model
sources:
  - https://www.gilesthomas.com/2024/04/about/
  - https://www.gilesthomas.com/2026/05/on-first-looking-into-jax
  - raw/articles/gilesthomas.com--2026-05-on-first-looking-into-jax--472e0e73.md
  - raw/articles/gilesthomas.com--2026-06-hashing-jax-parameters--d1cdd839.md
  - raw/articles/gilesthomas.com--2026-07-llm-from-scratch-34b-building-and-training-gpt-2-sma--64a53b57.md
  - https://www.gilesthomas.com/personal
  - https://github.com/gpjt
  - https://huggingface.co/gpjt
  - https://en.wikipedia.org/wiki/PythonAnywhere
  - https://wiki.python.org/python/GilesThomas.html
  - https://x.com/gpjt
  - raw/articles/gilesthomas.com--2026-07-llm-parameter-counts--674e98c7.md
  - raw/articles/gilesthomas.com--2026-07-why-do-openai-gpt2-weights-beat-mine-1-intro--3b293b43.md
  - raw/articles/gilesthomas.com--2026-11-yak-shaving--01b0ab96.md
---

# Giles Thomas

**Giles Thomas** (handles: `gpjt` on GitHub, Hugging Face, and X/Twitter) is a software developer, machine learning researcher, and entrepreneur. Founding creator of **PythonAnywhere**, the popular browser-based Python IDE and PaaS acquired by Anaconda in 2022. Since mid-2024, Thomas has shifted his focus to deep learning, authoring an extensive body of work documenting the process of building, training, and fine-tuning large language models from scratch.

## Overview

Thomas has been programming since childhood (BASIC, Z80 Assembler) and professionally across C++, Java, JavaScript, C#, and Python. He co-founded **Resolver Systems** in 2005 (building the Python-integrated spreadsheet Resolver One), pivoted through **Dirigible** (a cloud spreadsheet), and ultimately created **PythonAnywhere** in 2011 — a platform serving hundreds of thousands of Python developers. After its acquisition by Anaconda, Thomas remained as team lead through mid-2025 before taking a sabbatical.

Thomas's blog, gilesthomas.com, has been active since November 2006 and spans hundreds of posts across categories including AI (82 posts), Python (71), TIL deep dives (75), and an extensive **LLM from scratch** series (46 posts). Content is licensed under Creative Commons Attribution 4.0.

In late 2024, Thomas began working through Sebastian Raschka's *Build a Large Language Model (from Scratch)*, documenting each chapter on his blog. This evolved into a comprehensive research program: training GPT-2-scale models (163M parameters) across multiple cloud GPU configurations, conducting controlled intervention experiments, releasing trained models to Hugging Face, and becoming one of the most prolific independent smolagents content creators in the Hugging Face ecosystem.

Thomas is active across platforms under the handle `gpjt`: [GitHub](https://github.com/gpjt), [Hugging Face](https://huggingface.co/gpjt), [X/Twitter](https://x.com/gpjt), and [Bluesky](https://bsky.app/profile/gilesthomas.com).

## Core Topics

### smolagents Tutorials

Thomas is one of the most active independent content creators on Hugging Face's **smolagents** library, producing a steady stream of tutorials, comparisons, and deep-dives since December 2025:

- **Beginner's Guide to smolagents** (December 2025 / January 2026) — A two-part introductory series covering the fundamentals of Hugging Face's minimalist agent framework.
- **How smolagents Code Agent Works** (January 2026) — Explores the internals of the `CodeAgent` class, explaining how the library generates and executes Python code as agent actions.
- **smolagents Deepdive: How to Build Tools and Agents** (January 2026) — Comprehensive walkthrough of the tool-building workflow, including the `@tool` decorator, tool specifications, and integration patterns.
- **smolagents vs. LangGraph Comparison** (February 2026) — An independent comparison of the two frameworks covering API design, complexity, and production readiness.
- **smolagents vs. OpenAI Agents SDK: Feature Parity** (April 2026) — Maps features between smolagents and the OpenAI Agents SDK, identifying gaps, overlaps, and integration possibilities.
- **Visualizing smolagents Logs and Traces Using Argilla** (April 2026) — Demonstrates how to use Argilla for monitoring and debugging smolagents agent execution traces.

### Building Tools

Thomas has produced multiple deep-dives on tool creation in the smolagents ecosystem:

- **Turning Vision Transformers into smolagents** (December 2025) — Adapting computer vision models for use as agent tools.
- **Build a Smolagent with Custom Tools** (January 2026) — Step-by-step guide through the custom tool authoring workflow.
- **Building Tools in smolagents v2 from Their Maker** (March 2026) — In-depth coverage of the v2 tool system changes and best practices for tool authors.

### Multi-Agent Systems

- **How to Build a Multi-Agent System with smolagents** (February 2026) — Tutorial on orchestrating multiple specialized agents using smolagents's `managed_agents` pattern, covering manager agent configuration, role assignment, and task delegation.

### LLM from Scratch Series

The most ambitious series on Thomas's blog. Spanning 46+ posts (from December 2024), it documents his journey through Sebastian Raschka's textbook with significant original experimentation.

**Part 34b — Building and Training GPT-2 from Scratch in JAX** (July 2026): The capstone of the series. Thomas built and trained GPT-2 small from scratch entirely in JAX — with no PyTorch reference implementation. Training on a single RTX 3090 took 37 hours 15 minutes (compared to 40h38m for the PyTorch version with Automatic Mixed Precision). The final loss of 3.418784 beat both the PyTorch AMP run (3.538161) and even the original GPT-2 small's reported loss of 3.499677. Notably, this was full-fat 32-bit JAX versus PyTorch with AMP — no mixed precision tricks. The incremental component-by-component approach (bigrams → LayerNorm → position embeddings → transformer blocks) that defined the entire series culminated in a complete, competitive GPT-2 implementation.

**Part 35 — Why do OpenAI's GPT-2 Weights Beat Mine?** (July 2026): After completing his JAX GPT-2 implementation, Thomas discovered a paradox: OpenAI's original GPT-2 small weights consistently outperform his own models on instruction-following evaluation (26.73 vs 20.71 IFT score), despite his models achieving lower test loss on the raw pre-training evaluation (3.418784 vs 3.499677). The article explores three hypotheses: the loss landscape mismatch between pre-training datasets (WebText vs FineWeb), data quality differences, and the Chinchilla-overtraining effect. Thomas plans a series of controlled experiments, starting with training on more tokens than Chinchilla-optimal. Source: raw/articles/gilesthomas.com--2026-07-why-do-openai-gpt2-weights-beat-mine-1-intro--3b293b43.md

**Part 2 — The Bugfix** (July 2026): While writing up Part 1, Thomas ran the draft past his "editorial board" of AIs (ChatGPT), which highlighted a bug in the eval code: `model.state_dict()` returns **references** to parameters, not copies — so `load_state_dict` was a no-op and models were evaluated in a partially-trained state. The eval was also only using the first 5 batches of the test split. Fixing both changed the baseline numbers (re-ordering how his own models did) but **did not change the important result**: OpenAI's weights still beat his on instruction-following. The evaluation uses GPT 5.5 as LLM-as-a-judge, showing all models' responses for each question in the same prompt, shuffled per run. Source: raw/articles/gilesthomas.com--2026-07-why-do-openai-gpt2-weights-beat-mine-2-the-bugfix--d4435f0c.md

**Part 3 — Testing Overtraining** (July 2026): Tests the most plausible theory from Part 1 — that OpenAI's GPT-2 weights were "overtrained" (trained on more than the Chinchilla-optimal ~20 tokens/parameter) and that this explains their instruction-following advantage. Thomas deliberately overtrained his own models (6.4B tokens, plus a 2-epoch variant), with results: the 6.4B-token model reached test loss **3.325897** — beating OpenAI small (3.499677) and approaching OpenAI medium (3.231442); the 2-epoch model hit 3.324953. **Conclusion: overtraining didn't help much, if at all** — the mystery of OpenAI's weights remains. The post also documents practical JAX training learnings (CUDA stream capture errors, etc.). Source: raw/articles/gilesthomas.com--2026-07-why-do-openai-gpt2-weights-beat-mine-3-overtraining--fae7948d.md

**Core topics:** Tokenization, embeddings, scaled dot-product and causal attention, multi-head attention, layer normalization, feed-forward networks, residual connections, logit-to-prediction transformation.

**Practical experimentation:**
- Training a GPT-2-small-style model (163M params) across RTX 3090 and cloud 8× A100 / H100 configurations
- **Interventions series** (parts 32a–32h): Controlled experiments on learning rate scheduling, dropout removal, weight decay, QKV bias, gradient clipping, AMP precision, and weight tying
- Key finding: Batch size had more than *double* the loss-reduction impact vs. all other positive interventions combined
- **DistributedDataParallel (DDP)** multi-GPU training, gradient accumulation for consumer hardware
- Fine-tuning for classification/instruction-following, and the "transcript hack" for base-model chatbots

**Model releases:** Thomas has published over 30 GPT-2 architecture models (0.2B parameters) on Hugging Face, all trained on the FineWeb dataset. The collection includes baseline models and "stacked intervention" variants across different GPU configurations (RTX 3090, A100, H100).

**Evaluation methodology:** Developed a side-by-side "LLM-as-a-judge" technique that presents multiple model responses simultaneously for more consistent evaluation, addressing the variance problem of single-model scoring.

### Additional ML Content

- **Messing around with fine-tuning LLMs** (10-part series, 2024) — Fine-tuning experiments covering load balancing, multi-GPU training, Hugging Face Hub integration with `AutoModel`, `pipeline`, and `Trainer`.
- **10Gb/s Home Ethernet** (April 2026) — Technical deep-dive on setting up high-speed wired networking infrastructure at home - two-part series covering theoretical background and practical implementation.
- **LLM Coherence Evolution** (April 2026) — Visualized how a GPT-2-small-style model becomes more coherent over 57 training checkpoints. Key finding: FineWeb-Edu models scored significantly higher on IFT than loss alone would predict, suggesting knowledge density matters separately from raw intelligence.
- **Lambda Labs Instance Automation** (April 2026) — Built `lambda-manager`, a CLI tool for polling Lambda Labs API and automatically launching GPU instances when available, with Telegram notifications.

### JAX Exploration (May 2026)

Thomas published [On first looking into JAX](https://www.gilesthomas.com/2026/05/on-first-looking-into-jax) (May 2026) — a 4,600+ word deep-dive documenting his transition from PyTorch to Google's JAX framework for machine learning workloads.

**Core thesis** — Thomas characterizes the PyTorch/JAX divide as:
- "PyTorch is engineering; JAX is maths"
- PyTorch is procedural, JAX (tries to be) functional
- PyTorch is maximalist; JAX is minimalist
- PyTorch has historically been optimised piecewise, JAX is JITted

**Key technical coverage:**
- Contrasts PyTorch's explicit training loop (`optimizer.zero_grad()` → forward → loss → backward → step) with JAX's `jax.grad()` functional approach where gradients are computed as first-class function transformations
- Documents the experience of porting small PyTorch examples into JAX
- Raises the counterargument: JAX's purity and functional constraints may limit its long-term adoption compared to PyTorch's pragmatic engineering approach
- Frames the exploration through Keats' sonnet "On First Looking into Chapman's Homer" — discovering JAX as a PyTorch veteran is like "a 16th-century European coming back after having discovered something that the people who lived there were perfectly well aware of"

This article represents Thomas expanding his ML framework expertise beyond PyTorch, adding JAX to his hands-on experimentation repertoire alongside his ongoing LLM-from-scratch work.

### Flax Debugging: Making a Hash of Things (June 2026)

Thomas published [Flax debugging: making a hash of things](https://www.gilesthomas.com/2026/06/flax-debugging-making-a-hash-of-things) (June 2026) — a debugging techniques deep-dive documenting a silent training failure in JAX/Flax NNX and the parameter-hashing technique used to diagnose it.

**The bug:** While training a 77M parameter model with Flax NNX, loss stayed flat at ~10.82 (random guess level) despite a seemingly correct training loop. Root cause: using `@jax.jit` instead of `@nnx.jit` on the training step function. With `@jax.jit`, NNX's in-place parameter updates silently failed — the JIT compiler couldn't handle NNX's reference-based state management.

**The debugging technique:** Thomas developed a parameter hashing approach to verify that model weights were actually changing:
```python
import numpy as np
def hash_params(model):
    return hash(np.asarray(model.token_embedding.embedding.value).tobytes())
```
Comparing hashes before and after training steps definitively confirmed that parameters weren't being updated.

**The fix:** Switching to `@nnx.jit` resolved the issue. Loss dropped from 10.82 (random guess level) to 0.000 after 10K iterations.

**Key takeaway:** `@jax.jit` and `@nnx.jit` are not interchangeable — NNX requires its own JIT wrapper. Parameter hashing is a lightweight, effective technique for verifying gradient application in JAX training loops.

### LLM Parameter Anatomy (July 2026)

In "[Building intuition about LLM parameter counts](https://www.gilesthomas.com/2026/07/llm-parameter-counts)" (July 2026), Thomas published an educational deep-dive on the distribution of parameters within LLMs — motivated by his own surprise when building a GPT-2 small implementation in JAX. Key findings:

- **Token embeddings dominate small models**: A stripped-down model with just token embeddings and an output head (no Transformer blocks) already had **77M parameters** — nearly half of the final 163M parameter GPT-2 small, using a 50,257-token vocabulary with 768-dimensional embeddings
- **FFN vs. Attention asymmetry**: The feed-forward network has approximately **2× the parameter count** of the attention layers — contradicting the common intuition that attention is the dominant component
- **Vocabulary scaling effect**: As modern models adopt vocabularies in the hundreds of thousands, the embedding/output-head fraction grows further — a small model with a very large vocab can be "almost entirely embeddings and the output head"
- **Visualizer tool**: Thomas used OpenAI's GPT-5.6 "Sol" variant via Codex to build an interactive parameter visualizer showing GPT-2 model breakdowns across token embeddings, attention, FFN, and output head, supporting custom settings, weight tying, and QKV bias toggles

The article addresses a pedagogical gap: most LLM tutorials focus on the attention mechanism (the hardest concept), but this leads learners to overestimate attention's parameter share relative to the embedding layers and FFN.

## Writing Style & Philosophy

Thomas's writing is characterized by a distinctive **first-person, narrative-driven approach** to technical exposition. Rather than presenting polished results, he documents the learning process itself — including dead ends, misunderstandings, surprising failures, and incremental discoveries.

**Key qualities:**

- **Accessibility through transparency:** Thomas shares not just what worked, but what didn't, making complex ML concepts approachable by normalizing the difficulty of learning them. His blog subtitle — "Doing my best to speedrun 20 years of AI research. YMMV" — captures this ethos.
- **Hands-on experimentation:** Every article is grounded in actual code Thomas wrote and ran. Claims are backed by concrete experiments with published results, datasets, and model weights.
- **Intellectual honesty about uncertainty:** Thomas frequently flags when his understanding is provisional, noting "I'm not 100% sure about this" and inviting corrections. He distinguishes between areas where he has direct experimental evidence and areas where he's relying on secondary sources.
- **Comparative analysis:** A recurring pattern is the side-by-side comparison — smolagents vs. LangGraph, smolagents vs. OpenAI Agents SDK, full FP32 vs. AMP, different batch sizes — providing readers with practical decision frameworks.
- **Historical context:** Thomas's writing benefits from nearly two decades of startup and software engineering experience. His analyses of ML frameworks reference real deployment constraints, infrastructure costs, and engineering trade-offs that pure ML researchers might miss.

Thomas's blog has been running since 2006, and his writing voice shows a steady evolution from Python/startup commentary to deep ML technical content without losing its conversational tone. He cites influences including Michael Foord (who inspired his blogging habit) and maintains a blogroll featuring Astral Codex Ten, Simon Willison's Weblog, Hackaday, and technologist peers.

## Entrepreneurial Background

### Resolver Systems (2005–2010)

Co-founded with Robert Smithson and Patrick. Built **Resolver One**, a Python-integrated spreadsheet targeting financial users. The product launched in 2008 — directly into the financial crisis. Thomas candidly characterizes this as a classic startup mistake: building in secret for over a year without user validation.

### PythonAnywhere (2011–2025)

After the Resolver One pivot to **Dirigible** (a cloud-based spreadsheet), Thomas noticed users were ignoring the grid and using the environment as a Python IDE. The team removed the spreadsheet entirely and PythonAnywhere was born.

**Key milestones:**
- 1,000th customer celebrated under London's Smithfield Market
- Grew to cover all costs and became independently sustainable
- **Acquired by Anaconda, Inc. in June 2022** — Thomas stayed on as principal software engineer and team lead for three years post-acquisition
- **Departed June 2025** — took a sabbatical described as "a year off to clear my head, reset, and relax"

Thomas is a **Python Software Foundation (PSF) Fellow** and an advocate of **Extreme Programming** methodology. He holds a Master of Arts from the **University of Cambridge**.

## Cross-References

- **[[Hugging Face]]** — Thomas is deeply embedded in the Hugging Face ecosystem. He publishes models on Hugging Face Hub (`gpjt`), authors extensive tutorials on the smolagents library (a Hugging Face project), and uses Hugging Face infrastructure (fine-tuning, Transformers, datasets) throughout his LLM from scratch work. His smolagents vs. OpenAI Agents SDK comparison (April 2026) positions smolagents within the broader agent framework landscape.
- **smolagents** — Thomas is likely the most prolific independent blogger covering Hugging Face's smolagents library. His content spans the full lifecycle: beginner tutorials, custom tool building, multi-agent orchestration, framework comparisons, and debugging/monitoring with Argilla. His work effectively serves as unofficial third-party documentation for the project.
- **PythonAnywhere** — Thomas's foundational creation. The platform-as-a-service for Python developers shaped his engineering perspective and continues to influence his ML work (cloud GPU usage patterns, platform economics awareness).
- **Anaconda** — Acquired PythonAnywhere in 2022. Thomas worked at Anaconda as team lead through 2025, and his ML research uses Anaconda's Python distribution ecosystem.

### Chinchilla Scaling Law Check (August 2026)

Thomas published "[A quick(ish) Chinchilla check](https://www.gilesthomas.com/2026/08/chinchilla-check)" (August 2026) — an empirical test of the Chinchilla scaling law heuristic (~20 tokens per parameter) at small scale.

**Experimental setup:**
- Baseline: 163M parameter GPT-2 style model trained Chinchilla-optimal (~3.26B tokens)
- Overtrained: Same model trained on 2× tokens (~6.52B tokens) — achieving test loss 3.324953
- Chinchilla-scaled: ~230M parameter model trained on ~4.61B tokens (same total compute as overtrained, but split equally between parameters and tokens)

**Key results:**
- Chinchilla-scaled model achieved test loss **3.280028** — beating the overtrained model's 3.324953 by ~1.35%
- A second slightly smaller variant (226M params) achieved 3.292937 — still beating overtrained by ~0.96%
- The improvement was **statistically plausible but not definitive** — within 3 standard deviations of random initialization variance

**Practical learnings:**
- Scaling a model is harder than it sounds — even with just two dials (layers and embedding dimensions), getting the right parameter count required messy spreadsheet hacking
- Embedding dimensions change in coarse 64-unit increments, making fine-grained scaling difficult
- Thomas used the Chinchilla paper's Appendix F formulae to estimate training FLOPs, confirming compute equivalence

**Conclusion:** *"Chinchilla held: scaling up the model and the number of tokens evenly did give us a better model than just scaling up the number of tokens."* But the effect was small enough at this scale to potentially be noise — a tentative success.

Source: [[raw/articles/gilesthomas.com--2026-08-chinchilla-check--1041e22c.md]]

### Blog Cadence vs Yak-Shaving, and Weight-Tying Training Difficulty (November 2026)

Two weeks after his 20-year-anniversary post, Thomas published "[The Shaving of Yaks is a difficult matter](https://www.gilesthomas.com/2026/11/yak-shaving)" — a status/meta post explaining why the promised follow-up had not landed. Substantively it is the visible tip of three deferred technical posts, and records two first-hand training observations worth keeping:

- **Weight-tied models are harder to train than models with an independent output head.** He needed a weight-tied / non-weight-tied *twin pair* (identical but for the tying) to make his intended **logit lens** interpretability point, and had not trained a weight-tied model since March under a now-changed training setup. Rather than a nuisance, the difficulty itself became the reason to postpone the logit-lens post: "digging into that was interesting," and the write-up became a post about training weight-tied models. This is the empirical counterpart to the weight-tying interventions in his *LLM from scratch* series (32g).
- **A training run failed in a way he initially considered impossible**: all weights were updated to **non-finite values in a single step**, which he felt "should be hard" under **AMP (automatic mixed precision)** — which as he understood it filters out non-finite gradients. He reports having worked out the mechanism and plans to write it up. Until published, treat the claim (a single-step all-weights non-finite blowup surviving AMP's gradient filter) as an observation with an unpublished explanation, not an established AMP failure mode.

He closes with the obvious risk: "hopefully that will be the lowest level of this diversion and it won't turn out to be **yaks all the way down**." No metrics or method claims are present in the post itself — the payloads are promised, not delivered, so the durable content is the two observations above plus his framing of blog cadence: the announce-a-milestone-then-go-quiet pattern he is now living himself.

Source: [[raw/articles/gilesthomas.com--2026-11-yak-shaving--01b0ab96.md]]

### The GradScaler Implosion: Filtered NaN Gradients Becoming NaN Weights (December 2026)

The promised follow-up to the November yak-shaving post landed as "[The GradScaler implosion: how filtered-out NaN gradients became NaN weights](https://www.gilesthomas.com/2026/12/gradscaler-implosion-nans-from-filtered-nans)" — the published mechanism for the November observation that *all weights of an AMP-trained model became NaN in a single step* despite GradScaler supposedly filtering non-finite gradients. The November caveat ("treat as an observation with an unpublished explanation") is now retired: this is a documented, reproduced behavior.

**The finding.** PyTorch AMP's `GradScaler` does prevent non-finite gradients from reaching `optimizer.step()`, but Thomas argues that filtering is *"more a side-effect of its real purpose"* — the scaler's job is loss scaling to keep small gradients representable in fp16, with inf/NaN detection used to decide whether to skip a step and back off the scale factor. Once the scaler has backed off into a sufficiently degenerate state (scale collapsed to its floor), it can keep filtering the non-finite gradients while responding to the remaining *finite, good* gradients in a way that trashes all weights to NaN in one step. His diagnosis route: since finite updates to finite weights can only produce non-finite values via overflow, he added an optional `log_model_norms` training parameter that logs per-parameter norms to JSONL from rank 0 right after the optimizer/LR-scheduler step, and confirmed the weights were being driven upward step-after-step until they overflowed. The investigation was motivated by his weight-tied / logit-lens twin-pair work (see the November section).

**His own framing (important for how the wiki should cite this).** Thomas does **not** call it a bug: it only triggers when the model is already so broken that the run is "probably doomed anyway," and "a well-designed training run should have errored out before it kicks in." The durable lesson he draws is about tool understanding — the AMP recipe's claim that non-finite gradients are filtered invited a false sense of safety. Practical guidance to take from it: rely on loss/grad-norm monitoring and early-stopping, not on GradScaler as a correctness guarantee, and treat a collapsed scale factor as a terminal signal rather than something the scaler recovers from.

Source: [[raw/articles/gilesthomas.com--2026-12-gradscaler-implosion-nans-from-filtered-nans--aebd662f.md]]

## References

- gilesthomas.com--2025-12-beginners-guide-to-smolagents-2--493ac600
- gilesthomas.com--2025-12-turning-vision-transformers-into-smolagents--89a0f31f
- gilesthomas.com--2026-01-beginners-guide-smolagents-code-agent-tutorial--4174b88e
- gilesthomas.com--2026-01-build-smolagent-with-custom-tools--5db354d9
- gilesthomas.com--2026-01-how-smolagents-code-agent-works--3672c22e
- gilesthomas.com--2026-01-smolagents-deepdive-how-to-build-tools-and-agents--c65ce23a
- gilesthomas.com--2026-02-from-scratch-inference-only-smolagent--3b6137d6
- gilesthomas.com--2026-02-how-to-build-a-multi-agent-system-with-smolagents--00b211f6
- gilesthomas.com--2026-02-smolagents-vs-langgraph-comparison--7a2f7102
- gilesthomas.com--2026-03-building-tools-in-smolagents-v2-from-their-maker--6f2a6bbe
- gilesthomas.com--2026-04-smolagents-vs-openai-agents-sdk-feature-parity--4df391fa
- gilesthomas.com--2026-04-visualizing-smolagents-logs-and-traces-using-argilla--cc8f7863
- gilesthomas.com--2026-04-llm-from-scratch-33-what-i-learned-from-the-appendic--383f52a1
- gilesthomas-coherence-2026-04-17.md
- gilesthomas.com--2026-04-automating-starting-lambda-instances--e9d854e4.md
- gilesthomas.com--2026-04-10g-ethernet-what-i-did--89f5510c.md
- gilesthomas.com--2026-04-10g-ethernet-what-i-relearned--8afc5c80.md
- gilesthomas.com--2026-07-llm-parameter-counts--674e98c7.md
