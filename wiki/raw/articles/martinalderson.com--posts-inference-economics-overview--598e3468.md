---
title: "An overview of inference economics"
url: "https://martinalderson.com/posts/inference-economics-overview/?utm_source=rss&utm_medium=rss&utm_campaign=feed"
fetched_at: 2026-12-24T10:01:09.057121+00:00
source: "martinalderson.com"
tags: [blog, raw]
---

# An overview of inference economics

Source: https://martinalderson.com/posts/inference-economics-overview/?utm_source=rss&utm_medium=rss&utm_campaign=feed

I've written a lot about inference costs over the last year, and the same questions keep coming up: what does it actually cost to serve a token, and why do the estimates vary so wildly? Most of the answer comes down to a handful of things: the hardware, how much memory bandwidth you have, and how well you can keep it all busy. This is my attempt at a single overview.
Hardware
Hardware is obviously the starting point to any inference setup. Doing a deep dive into this could easily be a very long book, so I'm skipping over a lot of the detail here.
Effectively, there are four mainstream hardware providers for inference.
Nvidia is clearly the market leader, with AMD, Google and Amazon also providing hardware. There are also the Chinese providers, but they are extremely far behind in efficiency - which I
covered previously
- so we'll discount these for now.
Each hardware provider has multiple generations of products. As I write this, the Blackwell generation gets the most attention, though there is an enormous build-out of "next generation" Vera Rubin chips. A brief comparison of top-level stats for the three Nvidia generations is below.
Per GPU
Hopper
(H100)
Blackwell
(B200)
Vera Rubin
(VR200)
Memory
80GB
180GB
288GB
Bandwidth
3.35TB/s
8TB/s
19.2TB/s
FP8 PFLOP/s
2
4.5
17.5
FP4 PFLOP/s
n/a
9
35
Power
700W
1,000W
~2,000W (est)
Price (est)
~$36k
~$56k
~$108k
Specs from
Nvidia
and
InferenceX
, Rubin power from
Ming-Chi Kuo
. Prices are for the whole system, divided by the number of GPUs: typical reseller prices for the
H100
and
B200
, and
Morgan Stanley's estimate
of what big cloud providers pay for Rubin, so they're not quite like for like.
You'll notice some interesting things from this table. Firstly, the rate of growth in the amount of memory has slowed significantly from Blackwell to Vera Rubin, no doubt because of serious memory shortages and cost pressure.
Secondly, compute is growing much faster than memory. Vera Rubin has nearly 4x the FP8 compute of a B200, for about double the price. You'd think that would make older hardware worthless, but the rental market says otherwise: H100s rent for around half the price of a B200, and have just under half the FP8 compute. So a four year old chip still earns nearly as much for the compute it provides. I'd be wary of the depreciation warnings a lot of the financial press and commentators keep hammering.
Inference providers either build their own datacentres, or more commonly for smaller providers, rent capacity off someone else. In
general
B200s cost
around $7-8/hr
to rent on demand currently, or closer to $4 on a three-year deal, with H100s being around half that.
Models
So you've got your hardware. You now need to decide which model(s) to run and how to price them. I'll focus on open weight models here - there is very little public technical detail on the frontier labs' proprietary models, but the same principles apply.
The most important number for large-scale inference is the A16B - how many parameters are activated per token. Effectively, the maximum throughput you can get is (roughly) defined by these three formulae:
The 2 is there because each parameter needs a multiply and an add. At FP4 each parameter takes up half a byte. So for DeepSeek V4.1 Flash on a B200, that's 9 PFLOP/s / (2 x 16B) for input, and 8TB/s / (16B x 0.5 bytes) for output. Processing your input is mostly limited by compute, and generating output is mostly limited by how quickly you can read the weights out of memory.
With multiple users, the weights can be read once and shared between them, so your total output goes up as you add users - until you run out of compute or memory.
You can see the effect of active params in OpenRouter price data, comparing the number of active params in each model with the cost per output token:
Median provider's output price for open weight models added to
OpenRouter
in 2026 with at least 3 providers, 23 December 2026. Both axes are logarithmic.
So now we know that the number of active parameters in a model is really the key driver of inference efficiency. Models that can drive that down are much cheaper to serve, and the Chinese labs have done an awful lot of work optimising that.
Batch sizes and concurrency
LLMs are
far
more efficient to serve with multiple concurrent users. This gets very interesting.
Imagine you have a GPU, and you only have one user. You leave an
enormous
amount of compute on the table.
To generate each token, the GPU has to read the active weights out of memory. With one user, it does all that reading to produce a single token, then does it all again for the next one. Going back to the formulae above, a B200's memory can feed that one user about 1,000 tokens/sec, but its compute could handle around 281,000. Well over 99% of the compute is sat idle, waiting on memory.
If you serve 64 users
simultaneously
, the GPU can read a set of weights once and use it for every user who needs it. The reading takes about the same time, but you get far more tokens out of it.
It's messier for MoE models, as each user's token activates different experts, so you need bigger batches before the sharing really kicks in. Each user also needs their own KV cache (the model's working memory of the conversation so far), which takes up memory and eventually limits how many you can fit.
DeepSeek V4.1 Flash (FP4) running agentic coding sessions on 4 B200s with SGLang and speculative decoding, from
InferenceX
, 20 December 2026. The serving setup is tuned at each point.
So your sweet spot is to serve as many users as you can, while still keeping reasonable speed. In this example, 256 sessions across 4 GPUs (64 per GPU) still gives each user around 119 tokens/sec, which is plenty fast for most uses. (If you're doing the maths, 64 x 119 is a lot more than the ~2,500 per GPU on the chart. Only about a third of the sessions are generating output at any one moment - the rest are mostly waiting on the agent's next step.)
Some providers though
intentionally
let users request a "fast" tier, giving their requests
far
more speed. This is, of course, less efficient, so the providers charge an often significant premium of 2-3x.
Equally, if you are
short
of compute, you can push more users on per GPU. Each user gets increasingly slower speeds, but you tend to process more tokens overall. This is a real trade-off. If you've ever seen your LLM output crawl like a dialup modem, it's likely the provider is oversubscribed and is doing very large batch sizes.
Utilisation
Probably the most important factor in all of this is utilisation. You (generally) pay a flat hourly committed rate for GPUs, regardless of how many users you have.
The issue, of course, is that your users tend to be online at similar times. While there is scant data available on this, most Western providers tend to have a real peak around 3pm UTC, when the West Coast wakes up and the East Coast and Europe are also online. Overnight, it's dramatically less.
Equally, if you have
too
many users at any specific point, your customers get unhappy as their requests slow down or fail. So ideally you want pretty predictable traffic loads throughout the day, but the world doesn't work like that.
GPT-4 response tokens by hour of the day (local time), cropped from
BurstGPT
(
CC BY 4.0
). This data is ancient - the paper came out in January 2024 - but it's one of the few public traces of real usage, and the shape is what matters.
My guess is that most providers are doing well to get to 50% utilisation. Some providers offer cheaper tokens either "off peak" or for "batch" requests - where you send your request to the provider and they aim to return the result in, say, 24 hours, allowing them to schedule it off peak.
I think we'll see an awful lot more around this, with dynamically adjusting prices based on load, much like how electricity markets operate.
So what does a token actually cost?
Let's put this all together, using the 256 session example from earlier. Each B200 generates about 2,500 output tokens/sec, or 9 million an hour. What each token costs depends hugely on how you're paying for the GPU, and how many concurrent users you serve - with 64 sessions instead of 256, each token would cost about 3x as much.
On demand
$7/hr
3-year deal
$3.70/hr
Owned
$1.73/hr
Cost per 1M output tokens
$0.77
$0.41
$0.19
Break-even, DeepSeek's prices
41%
22%
10%
Break-even, half those prices
81%
43%
20%
Cost per 1M tokens assumes the GPU is full. Break-even is the utilisation you need to cover the cost of the GPU. Three-year and owned (at hyperscaler scale) costs are
SemiAnalysis estimates
. DeepSeek
charges
$0.15 per million input tokens, $0.003 cached and $0.60 output, which works out at around $17/hr of revenue from a full B200. Several providers charge half that.
The revenue here isn't just output. Agents send
enormous
amounts of input - in this benchmark around 142,000 tokens in for every 1,000 out, with about 96% of it cached - and that makes up most of the money.
So a big lab or hyperscaler with its own GPUs can make money while they're mostly sat idle. A startup renting on demand and charging the lowest prices has to keep them over 80% full just to break even. It's the same chip and the same model, but a completely different business.
This is back of the envelope, and close to a best case. It's a highly tuned benchmark, it doesn't include staff or spare capacity, and chat traffic would look very different.
Conclusion
The more I look at this, the more inference looks like the electricity industry. You have very expensive kit, demand that peaks at the same time every day, and a product you can't really store. And because customers won't put up with their workloads failing at the busiest time of day, you have to build for the peak and accept that some of it will sit idle the rest of the time.
Hardware will keep getting faster, and the labs will keep finding ways to serve models more efficiently. But neither of those fixes the 3am problem, where a lot of very expensive GPUs are sat there doing not very much.
Honestly I don't know who solves that first, but I think whoever does will have a serious cost advantage over everyone else.
Further reading
These are some topics I didn't have space to cover properly here, but are well worth a read:
