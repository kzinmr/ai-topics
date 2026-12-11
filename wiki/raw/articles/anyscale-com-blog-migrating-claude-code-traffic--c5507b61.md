---
title: "Migrating our Claude Code traffic from Opus to self-hosted GLM"
url: https://anyscale.com/blog/migrating-claude-code-traffic
fetched_at: 2026-12-11T10:02:50Z
source: Anyscale Blog
tags: [blog, raw]
---

Migrating our Claude Code traffic from Opus to self-hosted GLM | Anyscale Early Access: We’re going full-stack Learn More Anyscale Product Use Cases Developers Customers Pricing Log in $500 in Credits for KubeRay Home Blog Blog Detail Migrating our Claude Code traffic from Opus to self-hosted GLM By Kunling Geng , Xing Fang , Seiji Eicher , Aydin Abiar , Jeffrey Wang , Kevin Hunt , Vinay Gopal , Curtis Howard , Kourosh Hakhamaneshi and Richard Liaw     |    December 10, 2026 At Anyscale, we’ve embraced AI coding tools across our engineering organization. Today, 90% of commits to the Ray repository are co-authored or assisted by Claude and Codex. However, the productivity gains have been significant, and so has the cost.

 Many of our customers are seeing the same thing: as adoption of tools like Claude Code and OpenAI Codex grows, so does the bill. Engineering teams increasingly want to know whether they can maintain the same productivity while reducing their AI coding spend.

 Open-weight models offer a promising alternative, but three questions consistently come up:

 Quality: Are open-weight models good enough to handle the coding tasks we’re currently running on Claude?

 Cost: Will the savings be significant enough to justify making the switch?

 Operation : Will managing and maintaining this setup require substantial operational overhead?

 We had these same questions, so we decided to put open-weight models to the test within our own engineering organization. As a result, we have seen:

 Up to 3.4x cost reduction in token spend by moving a significant portion of our coding workloads from Claude to open-weight models.

 GLM-5.3 handles much of our routine coding work with no additional fine-tuning required, despite trailing Opus 5.5 on public benchmarks and in our early internal evals. We cover the details in the quality section below.

 Manageable operational overhead: Anyscale Service handles rollouts, restarts and replica health, so most of our effort went into one-time tuning rather than day-to-day operations.

 To achieve this, we built an internal inference stack using Ray Serve and vLLM, serving GLM-5.3 behind a LiteLLM gateway that routes requests between our open-weight model and Claude Opus as a fallback. Note that despite focusing specifically on GLM in this blog, swapping GLM out for another model will not require much work.

 Below, we’ll talk about:

 Our stack from a high level

 Optimizations we needed to make

 Qualitative and quantitative tradeoffs from the resulting stack.

 Note: This post is a technical deep dive. Our previous post, " Cut coding agent costs by 90%: Secure LLM serving with Ray + vLLM on Anyscale " walks through the story and the step-by-step setup. Also, to replicate this deployment, use the Anyscale Agent Skill /anyscale -workload-llm-serving . Point it at this blog post: it writes the service config and uses /anyscale-platform-run to validate and deploy it as an Anyscale Service.

 Link Our stack in a nutshell Figure 1. The request path. GLM-5.3 serves text turns; Opus serves images, explicit requests and fallbacks. Architecture diagram showing Claude Code requests routed through LiteLLM to self-hosted GLM-5.3 on Anyscale or Claude Opus 5.5. To make the migration easy, engineers run Claude Code unmodified. A small launcher starts Claude Code against our LiteLLM gateway and adds a status line that shows which backend served each request. Our previous post walks through the setup, and the repo has a version of the launcher and gateway.

 The LiteLLM gateway routes to one of two models:

 A GLM-5.3-NVFP4 deployment that runs on Anyscale Services with Ray Serve LLM and vLLM 0.31.0

 Claude Opus 5.5, which runs on each user's own Claude login. Opus handles images and documents and acts as a fallback when GLM errors or a request exceeds GLM's window.

 We also ensure sticky sessions to improve cache hit rates. Stickiness works at two levels, which keeps hit rates high. The gateway picks a backend (based on the LiteLLM rule based router) on a session's first turn and pins it in Redis for 24 hours, renewed on every message. Inside the GLM deployment, Ray Serve LLM's KVAwareRouter prefers the replica that already holds the session's prefix (see Routing to improve cache hit rate).

 Link How good is GLM-5.3? On the benchmarks that Anthropic’s launch post shares with GLM-5.3’s published scores, the results are split. On the two independent rankings, the Artificial Analysis index and the Arena Agent Index, Opus 5.5 leads clearly.

 Benchmark 

 GLM-5.3 

 Opus 5.5 

 Humanity’s Last Exam, with tools

 62.5

 67.7

 AutomationBench*

 48.2

 40.0

 Artificial Analysis Intelligence Index v5.0.2

 32

 59

 Arena Agent Index, rank (score)

 #35 (1,098)

 #2 (1,342)

 Anyscale Internal eval: 50 real tasks, mean judge score 

 6.3/10

 8.5/10

 Table 1. Opus 5.5 scores are from Anthropic’s launch post , at max effort, and GLM-5.3 scores on the same benchmarks are from Z.ai’s model card . Artificial Analysis runs every model the same way, and both of its scores here are at max effort. Arena ranks are from the Agent Arena Index pages for GLM-5.3 and Opus 5.5 (69 models, November 22, 2026), both at max effort. Our internal eval used 50 tasks from our engineers’ real Claude Code sessions, and three judges graded each answer blind. The judges are Claude models, which may favor Opus.

 Our early internal results align with the independent numbers. We graded GLM-5.3 and Opus 5.5 blind on 50 real internal tasks, with judges scoring each answer out of 10. Opus 5.5 averaged 8.5, while GLM-5.3 averaged 6.3. On traditional software engineering work, GLM-5.3 performs well. Frontier work, such as hard LLM system design or difficult bugs spanning multiple systems, still benefits from Opus 5.5.

 We also found that Anyscale agent skills help narrow the gap between GLM and Opus. Many of us keep Opus as the main agent and use GLM for subagent workers, which preserves our Opus limits for the work that needs them. We're still expanding this evaluation, including against DeepSeek-V4.1-Flash, and will share the full results in a follow-up post.

 Link How we made it work There are four main areas of work needed to enable this migration:

 Making the KV cache big enough for agentic coding workloads

 Routing to improve cache hit rate

 Performance at scale

 Adapting GLM for Claude Code

 Link Making the KV cache big enough for agents Our initial setup in production ran a single 8xB200 replica: tensor parallel 8 with expert parallelism, FP8 KV cache, and a 1M-token context window. GLM-5.3 relies on multi-head latent attention (MLA), which replicates its KV cache across every GPU when using tensor parallelism. Consequently, an 8-GPU node stored only one GPU's worth of unique KV content (around 1.84M tokens). Because Claude Code sessions can routinely exceed 100K tokens, roughly a dozen active sessions filled the cache and began evicting one another within minutes.

 To address the cache eviction bottleneck, we enabled Decode Context Parallelism in vLLM . 

 Decode context parallelism shards the KV cache across GPUs along the sequence (token) dimension during the decode phase, enabling the deployment to handle longer contexts and higher batch concurrency.

 By setting decode_context_parallel_size=8 , each GPU stores one eighth of the KV data for every sequence. On the same hardware, the cache grew from 1.84M tokens to 15.5M per node (15.3M with max_num_seqs at 96). Part of that came with a vLLM upgrade. On a single image, DCP=8 alone took the cache from 2.02M to 15.4M tokens (7.6x), a little under 8x because DCP's buffers leave about 4 GiB less per GPU for KV.

 DCP=1 

 DCP=8 

 Prompt tokens served from cache

 31–73%

 91–96%

 TTFT p50

 53–135 s

 1.0–3.8 s

 Requests completed

 baseline

 2.2x

 Table 2. 40 warm sessions for 90 minutes on one 8xB200 node, same vLLM 0.31.0 image and seed, single runs; ranges span each run's three 30-minute windows. Both arms kept CPU KV cache offloading (1.3 TiB); max_num_seqs was 24 at DCP=1 and 48 at DCP=8, so the gains are not from DCP alone. With DCP=8 there were no preemptions (8 at DCP=1), and a needle planted at 700K tokens was retrieved.

 Figure 2. Under tensor parallelism alone, MLA's KV cache is the same on every GPU, so GPUs 1–7 hold copies. With DCP=8, each GPU holds a different eighth of every session, and the memory the copies used holds more sessions. The price is communication at each decode step: the GPUs all-gather the query, each computes attention over its own eighth of the cache, and the partial results are combined into the full output. Diagram comparing tensor parallelism and decode context parallelism, increasing KV-cache capacity from 1.84M to 15.5M tokens per node. We also enabled CPU KV cache offloading: vLLM keeps up to 1.3 TiB of KV cache per replica in host memory. With DCP=8, the offloaded cache was mostly idle (an 11–12% hit rate), so it mainly gives longer sessions headroom.

 Link Routing to improve cache hit rate With multiple replicas, each new turn should reach the replica that already caches the session's earlier context. If it lands on the wrong one, both replicas rebuild the same context, which lowers the cache-hit rate.

 To ensure a high cache-hit rate, we enabled Ray Serve LLM's KVAwareRouter . This component indexes KV-cache events from every engine and scores each replica by counting how many prefix blocks of a request it already holds, balanced against its current load.

 In the process of enabling this, we addressed two issues:

 Link DCP-router mismatch Although vLLM emits KV events in 512-token blocks (64 x DCP), the router expects 64-token blocks, causing it to discard every event. Consequently, the router logged tens of thousands of ParentBlockNotFound errors. Every routing decision still reported router_mode=kv, so routing quietly relied on load metrics alone.

 By applying the correct effective block size for DCP, we improved processed requests by 26%, boosted output tokens/s by 35% and reduced dropped events from 25,101 to 0 in an A/B benchmark with 120 sessions.

 Link KVAwareRouter tuning Two settings needed tuning for GLM-5.3: how the router weighs a replica's cached prefix against its queued work, and how many sessions each replica runs at once. Together they kept TTFT p90 under our 10 s target.

 Router balance ( DYN_ROUTER_PREFILL_LOAD_SCALE ): GLM-5.3's heavier prefill favored a higher value (16), cutting TTFT p90 from 13.1 s to 7.2 s.

 Concurrency ( max_num_seqs ): Raising it from 48 to 96 cut TTFT p90 from 29.9 s to 7.8 s at 96 sessions, while median inter-token latency rose only 3.4 ms.

 Link Performance at scale Next, we needed to validate the performance of the full stack: VPN, gateway, tracing and GLM. Our experiment setup was:

 A closed-loop load generator that mimics Claude Code: quota probes, an MCP handshake, status-line polls and agent loops with tool results and human-like pauses, plus 29 edge-case scenarios. 

 Scaling from 5 to 200 concurrent sessions.

 Running two replicas with 96 slots on two 8xB200 nodes. 

 In these experiments:

 To verify that the deployment could serve our entire company, we checked the limits: at 200 concurrent sessions, both replicas ran at their maximum capacity of 96 active sessions with 4–7 queued, and time to first token (TTFT) rose sharply around 190 sessions.

 We also tuned multi-token prediction (MTP) to propose three draft tokens per step instead of five, which raised output throughput by 10.9% and cut median inter-token latency by 14%.

 Inter-token latency grew with load. Our load generator measures the gap between streamed chunks at the client, and with MTP each chunk carried about 2.3 tokens on average. As shown in Figure 3, the gap rose from 25 ms at 5 sessions to 68 ms at 200, roughly 11 ms to 30 ms per token, still under our 50 ms ITL target.

 Figure 3. Latency against concurrent sessions in the stress test. TTFT is flat until the 192 scheduler slots fill. The right panel is inter-chunk latency, the gap between streamed chunks, which grows with batch size throughout. With MTP a chunk carried about 2.3 tokens on average. Gateway overhead was 3 ms p50. Graphs showing GLM-5.3 first-token and inter-chunk latency increasing with concurrent sessions. Link Adapting GLM for Claude Code Finally, to make the deployment usable for our internal end users, we had to make some changes in the gateway to adapt GLM for Claude Code. Three of the changes were most significant:

 Supporting auto mode's permission checks

 Supporting Claude’s effort levels

 Supporting images and documents.

 Figure 4. The control flow for a Claude Code request before it reaches a model. Flowchart showing Claude Code requests routed between self-hosted GLM-5.3 and Claude models based on request type and session settings. Link Auto mode permission checks In auto mode, Claude Code runs two-stage permission checks on each shell or network action (stage 1 ~2K tokens, stage 2 ~10K tokens). Vanilla GLM spent its stage-1 budget entirely on reasoning without returning a verdict, causing frequent timeouts. Stage-2 reviews were also slow. By configuring low reasoning effort at the gateway for both stages, checks completed in 1–2 seconds while reliably flagging dangerous actions.

 Link Effort level mapping Claude Code's /effort has five levels: low, medium, high, xhigh and max. GLM-5.3 has three: Low, High and Max. Claude Code sends its level as output_config.effort .

 Out of the box, LiteLLM 1.96 didn’t support this configuration field for GLM: its model map listed no adaptive thinking for GLM, and GLM-5.3's chat template defaults to Max when no effort is provided.

 The gateway now maps the five levels onto three and sends the result as reasoning_effort :

 1 # left: Claude Code /effort, right: GLM reasoning_effort 
 2 GLM_LLM_EFFORT_MAP: '{
 3 "low": "low",
 4 "medium": "high",
 5 "high": "high",
 6 "xhigh": "max",
 7 "max": "max"
 8 }' Link Images and documents on a text-only model GLM-5.3 is text-only, but Claude Code sends images all the time: pasted screenshots, PDFs and screenshots returned by MCP tools. To support this, we adapted the gateway with two rules:

 Route to Opus when necessary: The gateway detects image and document blocks anywhere in the request, including inside tool results, and routes that loop to Opus.

 Old images become text. After the user's next prompt, earlier images are replaced with [image omitted: text-only backend] , so one screenshot doesn't pin a session to Opus for the rest of its life.

 Link What it costs By introducing this open model, we achieve up to a 3.4x cost reduction on our blended token price for our internal workloads.

 API billing typically has four categories: Cache read, Cache write (with a 5-minute TTL), Uncached input and Output.

 Per million tokens 

 Claude Opus 5.5 

 GLM-5.3 API (list price) 

 Self-hosted GLM-5.3 (B200) 

 Cache read

 $0.20

 $0.26

 Billed per GPU-hour, not per token, 1-year reserved, $5.50/GPU-hour

 Cache write (5-minute)

 $5.00

 None (w = 0)

 Uncached input

 $4.00

 $1.40

 Output

 $20.00

 $4.40

 Effective cost  

 (h = 0.95, r = 142) 

 $0.58 

 $0.35 

 $0.17
(see detailed calculations below) 

 Table 3. Price per million tokens for each option. Effective cost blends the prices at a 95% cache-hit fraction (h) and 142 prompt tokens per output token (r). The self-hosted cost assumes the fleet runs at its measured capacity.

 Compared with standard chat sessions, coding sessions are very prefill-heavy, and many prompts hit the KV cache. Public Claude Code traces show input-to-output ratios between 117:1 (WekaTrace, 256K-context set) and 269:1 ( SyFI TraceLab ), with about 95% of prompt tokens hitting the cache. Assuming our cache does not time out, the cache rates (cache reads, plus cache writes for Claude) will be the dominant factor in the pricing. 

 Given a cache-hit fraction h and input-to-output ratio r , we calculate the effective (blended) price per million tokens using the equation below:

 [r × (h × cache_read + (1 − h) × [w × cache_write + (1 − w) × input_price]) + output_price] / (r + 1) Here, we use h = 0.95 and r = 142. The parameter w represents the share of cache misses billed as cache writes: w ≈ 1 for Claude Code (which caches every new turn) and w = 0 for providers charging no write fee. Plugging in Anthropic’s list pricing yields roughly $0.58 per million tokens on this agentic workload (as detailed in Table 3).

 On the other hand, self-hosting bills per GPU-hour, and a cached prefix costs memory, not compute. While a session's KV blocks stay resident, its next turn prefills only the new tokens. Cost per token equals the fleet's hourly cost divided by the tokens served per hour. There are two main factors that determine your self-hosting price:

 how many sessions fit in the KV cache simultaneously, and 

 how long each turn occupies a scheduler slot.

 We measured capacity by replaying WekaTrace's 1M-context sessions with AgentX against both replicas through the KV-aware router.

 Within our target latency limits (TTFT p90 ≤ 10 s, ITL p50 ≤ 50 ms), the fleet supported 96 concurrent sessions at 64.3 output tokens/s per GPU. At $5.50 per GPU-hour, that is about $0.17 per million tokens. This $0.17 rate assumes 100% fleet utilization. As shown in Figure 5, self-hosting breaks even against Opus 5.5 list pricing at 29% capacity and GLM-5.3 API list pricing at 48% capacity. Consider filling off-peak hours with autonomous agents or enabling autoscaling with Ray Serve LLM. 

 Link Get started Self-hosting a coding model is practical today. On our workload it costs up to 71% less than Claude Opus 5.5, and Ray Serve LLM and vLLM provide the pieces that keep long agent sessions fast: KV-cache sharding, KV-aware routing and autoscaling. To try it:

 Deploy with Ray Serve LLM. Start with the Ray Serve LLM docs and the KV-aware routing guide . Our previous post walks through serving a coding model step by step.

 Run it on Anyscale. Anyscale Services host Ray Serve LLM deployments for you, so your team doesn't manage Ray clusters. The Anyscale LLM docs show how to get started.

 Talk to us. If you're planning to self-host LLMs for your team, contact us . We can help you size the deployment and tune it for your workload.

 Join the Ray community. Ask questions in the #llm channel on Ray Slack or on the Ray forum , and contribute on GitHub . The Ray fix in this post came from running this deployment.

 Link Appendix Link The hours nobody is coding Those self-hosted numbers assume a busy fleet. At a fraction u of measured capacity, the cost per token scales with 1/ u . At $5.50 per GPU-hour, self-hosting is cheaper than Opus list pricing once the fleet runs above about 29% of measured capacity, and is cheaper than the GLM-5.3 API at list price above about 48%.

 Figure 5. Where self-hosting breaks even. The curve is effective cost per million tokens at the $5.50 GPU rate; it crosses an API line at that API's break-even utilization. Dots mark the break-even points. Graph showing self-hosted GLM-5.3 breaking even with Opus 5.5 API at 29% utilization and GLM-5.3 API at 48%. A fleet that serves people isn't busy all week. Suppose people keep it at full capacity for the equivalent of 5 to 10 hours each weekday. That is 15% to 30% of the week, which straddles the 29% break-even point against Opus for a fleet that runs around the clock. Two changes raise utilization:

 Pay for fewer idle hours. Run two replicas for 12 hours each weekday and one the rest of the time, which uses fewer GPU-hours than two around the clock. Ray Serve LLM can already autoscale a deployment between a minimum and a maximum replica count . A GLM replica took minutes to load in our deployments, though, so we'd raise the minimum on a schedule each morning rather than wait for load to trigger it. Scaling to zero at night and on weekends cuts GPU-hours by two-thirds. It only works if the B200s can be had again each morning, and it leaves nothing for night work. On reserved GPUs, scaling down doesn't shrink the bill; the gain comes from running training and other jobs on the freed GPUs overnight instead of buying capacity for them, which lowers the cost charged to coding.

 Fill off-peak hours with autonomous agents. Our internal autonomous agents run on the same GLM-5.3 service, and we run them during less busy hours: proactive agents that pick up tickets and open pull requests, along with eval suites. Unattended work doesn't need interactive latency, so it can run the fleet closer to its scheduler limit.

 Table of contents Our stack in a nutshell How good is GLM-5.3? How we made it work Making the KV cache big enough for agents Routing to improve cache hit rate Performance at scale Adapting GLM for Claude Code What it costs Get started Appendix The hours nobody is coding Sharing Tags Sign up for product updates Recommended content We’re staying independent to build a full-stack AI cloud Read more Enabling Mid-Epoch Training Resumption with Ray Train Read more Ray Train: Diagnosing GPU Starvation in Model Training with Data Ingest Observability Read more Explore Anyscale today 
 Build, run, and scale any AI workload on Ray with a multi-cloud platform built for production AI.

 Start for Free Talk to an expert Follow Anyscale

 Follow Ray

 Company About Us News Careers Contact Sales Learn Resources Case Studies Blog Events Ray Training Ray Docs Anyscale Docs Products Anyscale Platform Anyscale on Azure Anyscale Support Ray Open Source Integrations © Anyscale, Inc 2026

 Privacy • Terms • Cookies
