---
title: Local models are good enough now
type: article
source: https://www.potluria.com/blog/local-models-are-good-enough-now
publisher: Alec Potluri (potluria.com)
date: 2026-12-06
collected: 2026-12-07
hn_item: https://news.ycombinator.com/item?id=50783316
sha256: 9d178a33b536c8dbe094f131491b4c6e8914fd17fb73203846a7f280488c253b
---

Local models are good enough now — alec potluri 

 2026-12-06 

 Local models are good enough now

And they will only get better

 ai local inference qwen inkling rant 

I shirked my Claude subscription usage a few months ago when Qwen3.8-27B released. I felt confident to say this because Qwen3.8-27B is the first open weight model that, anecdotally, solves nearly every task I encounter in my problem space.

I'm not writing this piece to convince users who refuse to use LLMs for myriad reasons (best click out of this one), but rather for those who use LLMs extensively without regard for who provides their compute.

Consider any models that bench better than Qwen3.8-27B. If we are to trust benchmarks as a general measurement of competency (disregard "benchmaxxing"...), there are so many more models better than Qwen3.8-27B, and offered at cheaper rates per task.

Recently, Inkling 2 Mini released. This one is exciting for me because against my private benchmarks (that I baselined against Qwen3.8), it is a "good enough" American model. And since I started this draft, Alibaba released another small MoE model . However, I'm excluding that release as I have not rigorously tested it as of this writing, and based on preliminary benchmarks it well exceeds the "good enough" threshold over both Inkling 2 Mini and Qwen3.8-27B.

 Desirable traits of small "good enough" models

What do models Inkling 2 Mini and Qwen3.8-27B share in common? Quantized version of them both run on a 24GB graphics card, support image/vision input, and can fit a 8-bit quantized kv-cache (I wouldn't go lower than 8-bit...) which is enough for >200K tokens. Let's underscore the importance of all these properties:

 Contending with quantization

First, quantized versions of these models, and of models in general, experience very little intelligence loss versus their original size. There is a lot of literature on this matter , but generally speaking, dropping below 4-bit is where intelligence starts to fall off. But even the new Inkling 2 Mini model card claims minimal intelligence loss at 3-bit quantization, and I'm weary to state that the 4-bit rule will hold forever.

 Affordable(*) compute

Secondly, a 24GB graphics card is affordable(*). Now, even with hardware prices as they are now, I am not as delusional to say that the everyperson has the capital to purchase a 24GB card. However, if you forgo speed, you can purchase a card in the $1000 range (at time of purchase, my RX 7900 XTX scored well in terms of dollars per gigabyte per watt). You are not going to get an Nvidia card at $1000, but you can get an AMD or Intel card. If you have a gaming rig, and you're willing to forgo gaming, this may be the only purchase you need to get started. You do not need a workstation card, or a rack of cards, to start doing useful work with "good enough" local agents.

My primary reason for recommending a 24GB graphics card is simply because there is a community of enthusiasts—more like you and I, and not Jeff Geerling —that try to make do with consumer parts. I feel that most serious labs training "good enough" local models target 24GB. And even if there are more models that release that could fit on 16GB or even 8GB cards that are "good enough" (Inkling 2 Mini could technically qualify, if you offload to RAM to take advantage of its MoE architecture), there is simply a lot of momentum behind a community of people who have 24GB cards, and I will wager that it will not wither for a long time. Also, to save a LOT of pain, loading weights plus context all within the card's VRAM is a lot easier to jumble in your head when you first get started.

 Useful context window size

Thirdly, a 200,000 token context window is enough to solve many tasks, without risk of compaction. Depending on your configuration, you can have a 250k window and trigger compacting at just over 200k if you want to risk sessions compacting multiple times, for longer horizon tasks. Generally speaking, you (or an orchestrator of your design) should be able to split up complex tasks into atomic tasks. Exceeding 200k tokens is also about when model output degrades, anyway.

 Tempering expectations

Do not expect real time inference requests like you would get from a hosted model provider. Do not expect the speeds that a hosted model provider would offer. Do not expect to run dozens of sessions in parallel, which racks of GPUs owned by a hosted model provider could easily accommodate. You are a small fry and thus have to deal with your small fry capabilities.

The third point is a notorious, daresay evil reality to contend with. It is to the benefit of hosted models providers to hawk workflows where dozens of agents must be running simultaneously. It is a capability only hosted models can provide and thus it is their incentive to push such paradigms on its users. Getting used to such workflows that only hosted model providers enable means your wallet (and your brain) must answer to the hosted model providers' siren call.

Think about a scenario where the tokenpocalypse arrives. As a personal user, I surmise you pay for a subscription which the flat face value redeems for twentyfold tokens worth at API rates. If that goes away, and raw API rates become untenable, would you eat a penalty on a retirement withdrawal for a down payment ?

 But my speed?

A single GPU is not enough to run multiple "good enough" model sessions in parallel. Perhaps with Inkling 2 Mini, you can get away with some MoE offloading but I will assume that, as a reader, you are RAM poor. Coping with this limitation is one of the hardest transitions to make from hosted models. It will require upending your development workflow if you were previously hooked on hosted model provider opiates that would happily dole you out tokens for multiple parallel sessions. 

What is then mandatory is a scheduler for agents. I have vibe coded my own to suit my specific needs, but there seems to be myriad options out there which may serve an inspiration for your own system (I will not vouch for any of them as I have not used them). The principle of a scheduler is that agents queue up politely to wait to use your GPU. My fingers are crossed; I speculate that in the future, "good enough" will get small enough that you can run multiple agents on the same relatively-affordable GPU.

To put it simply: taking time to figure out how local inference fits in your LLM usage is a hedge against a point-in-time where using a hosted model is not feasible. It is paradoxical to hold the opinion that LLMs will eat the world while not evaluating how you will control your own compute in a near-doomsday scenario.

Addendum: As some users pointed out, I did not actually elaborate what my problem space is. The crux of this article lies on my results at home concerning <a href= https://news.ycombinator.com/item?id=50785675>the deployment and configuration of infrastructure , which makes the bulk of it. Problem spaces differ greatly from person to person, YMMV, with a grain of salt, etc.
