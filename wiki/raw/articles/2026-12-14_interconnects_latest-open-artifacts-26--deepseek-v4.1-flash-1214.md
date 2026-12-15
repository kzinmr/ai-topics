---
title: "Latest open artifacts (#26): New DeepSeek Today!, Thinking Machines on top, and finally getting Qwen 4 amid regulatory uncertainty"
author: "Nathan Lambert, Florian Brand (Interconnects / Robotic Futures)"
url: "https://www.interconnects.ai/p/latest-open-artifacts-26-new-deepseek"
date: 2026-12-14
published: 2026-12-14
source_label: "uid=999 (newsletter ingest)"
fetched: 2026-12-15
type: raw-article
tags: [raw, newsletter]
---

# Latest open artifacts (#26): New DeepSeek Today!, Thinking Machines on top, and finally getting Qwen 4 amid regulatory uncertainty

> Note: the "Our picks" model roundup section is behind the paid-subscriber wall; the
> free portion (regulatory essay + DeepSeek-V4.1-Flash-1214 news + section anchors) is
> captured below. Model descriptions recovered from the article's own anchor text.

266 Share

155 days after I (Nathan) wrote my warning for coming regulatory attacks on the prospects of an open model economy, called 6 months to live for open models, we're seeing the biggest wave of anti-open source AI regulation in the last few years. It's important to note that this isn't dramatically more egregious behavior, as there have been many seasons with proposals that would harm the open [model economy].

Two federal bills led the conversation last week and rallied open-source supporters to action. It's going to be a busy year in DC in 2027 if you care about maintaining a vibrant open model economy — and one where we need proactive action showing how open models can be made safely and create a safer ecosystem overall. New lawmakers feel an urgency to do something, so telling them to just carve out [open weights] [isn't enough].

**SAFE AI Act** (Safe and Accountable Federal Evaluations on Artificial Intelligence Act, an in-discussion draft, https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf): Pushes liability for finetunes and modifications to open-weight models back to the original model developer (for models above a certain training FLOPs threshold, again 10^26). Also includes a mandatory safety framework, which seems likely to become a licensing regime for models through a p[ermitting process].

**TRACE Act** (no backronym, a formally introduced bill in the House, https://www.congress.gov/bill/119th-congress/house-bill/11301): Among other things, requires know your customer for open-weight models downloaded from Hugging Face and GitHub. It would also signify models coming from China and other "countries of concern" as being automatically slotted into this KYC regime.

The SAFE AI Act would be a much more direct attack on the open model economy, as open model makers have far less established DC presences and/or the option of higher safety standards for open-weight models. Both are frankly bad, early attempts at regulating open models. They don't attempt to understand the trade-offs inherent to open models.

I take the most minuscule amount of solace in the fact that these bills are very unlikely to pass with the current administration. Still, controlling AI is a very bipartisan position, so federal action isn't impossible. Many states will likely follow in the footsteps of these federal proposals, making the open model regulatory debate much harder to follow (and faster, more time consuming, etc.).

Despite all this, I have been caught off guard by just how fast the opinion of prominent political observers has soured on open-weight models. It seems like many people with influence have rocketed right past the period of deliberation on the trade-offs, right to the assumption that they'll be banned (and subsequent joking about their null prospects).

Meanwhile, some expected actions are filtering their way through the administration, such as a ban on DeepSeek models in DoD contractors. The thing to watch carefully is if this a) expands to all Chinese models (it likely will) and b) to all Federal agencies (and then public sector). It's a slippery slope.

Speaking of DeepSeek, when preparing to send out this post, we got their latest model!

DeepSeek-V4.1-Flash-1214 dropped today (X thread https://x.com/deepseek_ai/status/2132452693746864478), with the usual open licensed (MIT) 550B parameter MoE architecture, improving moderately across the board of key benchmarks. It's likely to come in as the second or third smartest open model across benchmark indices, while being meaningfully smaller. Note that while MiniMax M4 was announced and available via API on December 3, 2026 with a promise [of open weights].

Astute observers of the benchmarks note that the gains relative to the top closed models on coding benchmarks are much more rapid, where the model lags on scientific tasks (highlighted on Terminal Bench Science; https://x.com/EpochAIResearch/status/2131525189716599070). This is very reasonable, as the frontier labs are investing incredible amounts on data and personnel to improve (and utilize) their models there.

DeepSeek also noted a steady improvement with their latest model on internal RSI tasks:

We expect this model to be beloved and quickly rocket in adoption across every open model platform. DeepSeek has been the most consistent open model builder in China this fall, with Kimi's large models seeing slower adoption and Zhipu's GLM 5.4 looped transformer (https://z.ai/blog/glm-5.4) being seen as a underwhelming release.

Onto the standard roundup! View all the models we cover, in this and previous issues, on this and previous issues, on the Artifacts Hub (https://artifactshub.ai/).

## Our picks (descriptions from article anchor text; body paywalled)

- **Ripple-65B-Preview** (ricursiveAI, https://huggingface.co/ricursiveAI/Ripple-65B-Preview): A dense, 65B model trained on 12T tokens by the startup Ricursive AI, newcomer to the open ecosystem. Got a lot of downloads, especially for a big dense model that is hard for tinkerers to run. Built on the Olmo 3 recipe (with lots of advancement and hard work by the team).
- **Inkling-2-Small** (thinkingmachines, https://huggingface.co/thinkingmachines/Inkling-2-Small): The second model from TML: multimodal and smaller (594B-A17B), strong across the board, coming close to DeepSeek V4.1-Flash 1017 on many benchmarks. Apache 2.0 — "the strongest American open model with a non-restrictive license".
- **Inkling-2-Mini** (thinkingmachines, https://huggingface.co/thinkingmachines/Inkling-2-Mini): a tiny (26.4B-A3.4B) model for running at home. It is a **looped transformer** — during inference the middle layers are run multiple times, giving more effective depth by spending additional compute. "This is the 'next' architecture change many labs are converging on." The **base model (pre-mid-training)** was also released (Inkling-2-Mini-Base), making it compelling for academia and Nathan's work at Trillium Labs (https://blog.trilliumlabs.org/p/introducing-trillium-labs). Comes with a free tier on Tinker.
- "All together, Thinking Machines has massive momentum today among open models and open research fans."
- **Iris-Cyber-Probe** (reflection, https://huggingface.co/reflection/Iris-Cyber-Probe): Safety artifacts are infrequent in open-ecosystem roundups despite many AI-safety orgs relying on open models. This probe is a small classifier for activations inside a model that **detects offensive cyber activations** for Reflection's Beam 1.0 model. Open-source probes are relatively rare — this is the **first probe released by a model creator itself**.
- **Qwen4-35B-A3B** (Qwen, https://huggingface.co/Qwen/Qwen4-35B-A3B): The long-awaited next-version Qwen release; adopts the architecture of Qwen3.8-Flash-Next, i.e. a MoE with big (20B) n-gram embeddings, making it relatively fast for VRAM-constrained environments. Its GGUF variant is **the fastest-growing model of all time** (per danielhanchen), showing the local-small-model trend.
- **Kimi-K3.1-Pro** (moonshotai, https://huggingface.co/moonshotai/Kimi-K3.1-Pro): update to K3 boosting performance across the board. They **explicitly excluded cyber-related tasks from post-training** to not advance the (open) frontier: "During development, we observed vulnerability research performance improving steadily as post-training scaled... cyber-related content was embedded within the general mid-training corpus, and cyber-related tasks were present in the RL environment mix... without data removal at either the mid-training or the RL stage, downstream cyber capability would increase substantially. These findings gave us a concrete lever for control. For the open-weight release of K3.1 Pro, we identified and removed cyber-related data from both training stages..." Still the top-scoring open-weight model on most benchmarks.
