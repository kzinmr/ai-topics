---
title: "Ask HN: How can one help improve open models? (in wake of Anthropic pretraining blocks)"
date: 2026-12-19
type: article
source: https://news.ycombinator.com/item?id=50960937
fetched: 2026-12-19
sha256: pending
---
Ask HN discussion, Dec 19 2026. Community answers cover: reproducible failure reports with exact prompts/sampler settings/hardware; small domain eval sets with clear licensing/provenance; data cleaning/dedup/documentation of narrow reusable corpora; post-training/fine-tuning small models on consumer GPUs (PEFT); Allen AI models with published datasets/methodology; NVIDIA Nemotron fully-open corpus. Practical ceiling cited: ~3B-parameter real training on consumer hardware without serious wizardry.


## HN discussion highlights (item 50960937, 280pts)

[qwertyforce] in the wake of anthropic&#x27;s restrictions on pretraining research, i am curious, how can one help improve open models?

[agentmarts] Pretraining is the part individuals are least able to move, but it is not where most open-model quality is lost in practice. The highest-leverage contributions I see are reproducible failure reports with the exact prompt, sampler settings and hardware, plus small evaluation sets for a domain you actually understand, with clear licensing and provenance. Data work matters for the same reason: cleaning, deduplicating and documenting a narrow corpus that a project can legally reuse is worth more tha

[deepsquirrelnet] Assuming you don’t have the resources to adequately pretrain an LLM, that mostly leaves some kind of post training. Fine tuning small models is usually possible on consumers GPUs with peft. I would probably work on an Allen ai model, because they publish their datasets and methodology. Find a useful behavior you would like to instill in a model and figure out how to augment their published post training process to accomplish it. If you’re successful, try to publicize what you did so it diffuses 

[geokon] Hadnt heard of the Allen models. Had no idea they were still doing stuff in this space. I wonder why Semantic Scholar is so behind the times in terms of features (compared to cool but closedsource stuff like consensus.app or connectedpapers) anyone have the inside scoop with whats going on there?

[jacquesm] There is an upper limit (about 3B, 30 bytes of overhead for every byte of weight) of the size model that you can do real training on on consumer hardware without serious wizardry. And even then it won&#x27;t be fast, but it can be done. That doesn&#x27;t sound like much but 3B models can be surprisingly good when applied to limited domains.

[cmrdporcupine] The Nemotron models are also fully open, publishing their entire corpus. And NVIDIA gives clear instructions and resources on how to fine tune them, etc.

[siven10969] Evals are probably the highest-leverage thing an individual can contribute. Open models don&#x27;t just need better weights; they need public, reproducible failure cases that show exactly where a model breaks. A useful contribution looks like: a small task set (even 50-100 cases) with a deterministic checker, the model&#x27;s raw outputs, and the prompts&#x2F;config pinned. Tool-use is a good example — models often look fine on chat benchmarks but fail at checking error flags in tool results, st

[causalmodels] For an individual, probably the highest leverage thing would be to distill some aspect of life you know very deeply into a high quality RL environment.

[rtrgrd] Strongly seconded. Open post-training science is severely lacking right now (afaik not that much has happened since GRPO?), and there&#x27;s not that many high quality, representative RL envs to train&#x2F;bench against.

[foohis] We probably need some kind of standard for reinforcement learning, with data like people recording how they use their local apps, recording their keyboard&#x2F;moue-clicks&#x2F;voices with chain-of-thoughs. Have people store this data on Huggingface, maybe with editors filtering them. At this point the only thing that will help the models improve is the data.

[daemonologist] In case you missed it, &quot;Expanding our safeguards on AI research&quot;: https:&#x2F;&#x2F;www.anthropic.com&#x2F;news&#x2F;expanding-safeguards-ai-resea... discussion: https:&#x2F;&#x2F;news.ycombinator.com&#x2F;item?id=50960304

[matheusmoreira] &gt; Our internal research models do not have these limits I suppose this is just the new normal now. Limited models for us, unlimited models for them.

[matheusmoreira] Apparently, it&#x27;s possible to submit JSONL Claude&#x2F;Codex session logs to DeepSeek&#x2F;GLM&#x2F;Kimi, as well as open datasets like: https:&#x2F;&#x2F;huggingface.co&#x2F;datasets My only question is... Will this cause frontier AI labs to ban me?

[zzleeper] I have a looot of data related to OCR and historical documents, including billions of Astra&#x2F;fable tokens worth of. But can&#x27;t find how to upload stuff to the open models :&#x2F;
