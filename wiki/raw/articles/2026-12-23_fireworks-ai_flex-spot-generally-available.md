---
title: "Cost-efficient inference for background agents with Flex and Spot"
source: "Fireworks AI Blog"
url: "https://fireworks.ai/blog/flex-spot-generally-available"
scraped: "2026-12-23T06:01:01.135567+00:00"
lastmod: "2026-12-22T21:35:39.000Z"
type: "sitemap"
---

# Cost-efficient inference for background agents with Flex and Spot

**Source**: [https://fireworks.ai/blog/flex-spot-generally-available](https://fireworks.ai/blog/flex-spot-generally-available)

Introducing Flex and Spot, two new ways to run agents on Fireworks at up to 75% lower cost, with free cached input on DeepSeek V4.1 Flash 1214 Flex.
For much of the past few years, the demand for inference has been bounded by human attention. There are only so many questions a person can ask, lines of code they can review, and responses they can read in a day.
Agents are removing that constraint.
At Fireworks, we’re seeing inference demand shift toward a world in which agents work continuously on our behalf. Imagine a software company where every code change is independently reviewed by multiple agents, every customer interaction informs product development, and every new research paper is evaluated for its relevance to the business. All of this happens continuously, whether or not anyone thinks to ask.
We think this is where AI is headed, and as the amount of work we can delegate to agents grows, the primary constraint on how much intelligence we can put to work increasingly becomes an economic one.
Consider the difference between asking an agent to investigate a production incident and having agents continuously investigate every anomaly across your infrastructure. The underlying intelligence required may be similar but the economics are radically different.
If we want intelligence to be everywhere, inference needs to become extraordinarily efficient.
That requires rethinking what we optimize for. When a developer is working alongside a coding agent, every second of latency matters. When hundreds of agents are working overnight to improve a codebase, what matters most is how much useful work they can complete by morning within a given budget.
We believe the future of inference requires both ultra-fast and ultra-efficient infrastructure, and the ability to choose between them as the work demands.
Introducing Flex and Spot
Today, we’re making Flex and Spot generally available on Fireworks. Both take advantage of the flexibility inherent in background agent workloads to substantially reduce the cost of inference.
Flex
trades generation speed for lower cost, making it ideal for long-running agents that need to make steady progress.
Spot
takes advantage of spare inference capacity, making it ideal for work that can wait and retry.
On most supported models, Flex and Spot each cost 50% less than Standard and are available through the same Fireworks serverless API.
We’re also making cached input
completely free on DeepSeek V4.1 Flash 1214 Flex.
For long-running agents that repeatedly process large amounts of shared context, the savings compound over every turn. With these new inference options, a long-context agent turn can cost 84% less than DeepSeek’s peak pricing.
Open in lightbox
Between November 19 and December 10, excluding internal and test traffic, Flex and Spot on Fireworks processed
more than 110 trillion tokens, and more than 190 teams
crossed 100 million tokens in the same window.
Free cached input on DeepSeek V4.1 Flash 1214 Flex
On every turn, an agent re-reads its context. That’s the system prompt, its tools, the conversation so far and the files it has opened, and most of it is input the model has already seen. On Fireworks, 94% of DeepSeek tokens are cache hits.
On DeepSeek V4.1 Flash 1214 Flex, those cached tokens are free, and that’s the long-term price.
Per 1M tokens
Cached input
Uncached input
Output
Ultra-fast
$0.0075
$0.375
$1.50
Standard
$0.003
$0.15
$0.60
Flex
$0
$0.075
$0.60
Spot
$0.0015
$0.075
$0.30
Flex Spot
$0
$0.0375
$0.30
For long-context agent turns, Flex comes out 37% below DeepSeek’s off-peak price and 68% below its peak price. Flex Spot comes out 84% below the peak price.
1214 Flex runs at about 100 tokens per second with the same reliability as Standard, and a running request is never preempted. Use the model ID accounts/fireworks/routers/deepseek-v4p1-flash-1214-flex. If the job can retry, Flex Spot halves the Flex price, with the model ID accounts/fireworks/routers/deepseek-v4p1-flash-1214-flex-spot.
1214 also gets more done per token. It ranks #1 on DeepSWE in our
Specialized Intelligence Index
, scoring 80.0% at $0.16 per task, and finishes those tasks in about half the turns of 1017. Together with the lower price, that makes it 2.2 to 2.6 times less expensive per task.
Flex makes always-on agents economical
Background agents can use far more tokens than the interactive side of the same product, and they rarely need any of them at interactive speed. A research agent reads and compares sources, a coding agent writes tests or refactors a codebase, and a security agent keeps watching for new risks. That background work is often where an agent adds the most value for the least cost.
On most supported models, Flex is 50% off Standard. On 1214, cached input is free and uncached input is half price. It trades per-request generation speed for more efficient serving. Once a Flex request is running, Fireworks doesn’t preempt it.
Choose Flex when a job can take longer and you don’t want the platform to preempt a running request. That makes it a fit for deep research, long-horizon coding, continuous monitoring, and multi-agent work.
Moving a workload to Flex doesn’t require another integration. Select a Flex model ID and send the same request through the same Fireworks serverless API.
Spot is for work that can try again
Evaluations, synthetic-data generation, backfills, offline labeling, and cost-aware routers make a different trade. They care more about total cost than whether capacity is available at a particular moment.
Spot runs select models on spare Fireworks capacity at
50% off Standard
, so it’s best effort. When capacity is tight, new sessions may have to wait, but sessions already underway get priority, so agents in the middle of a task keep going.
Use Spot when your application can honor Retry-After, try again later, or fall back to Flex or Standard. It is currently available to
Tier 3+
and Enterprise accounts through service_tier: “spot” or a Spot model ID.
Reltio makes that choice in its own AI gateway, routing non-urgent traffic from employee AI tools and agents to Spot:
“Reltio runs open-model traffic for employee AI tools and agents through our own AI gateway, so moving to Fireworks’ low-cost inference was an easy change. For work that doesn’t need an immediate answer, we get the same models through the same API at half the price.” - Jordan Kologe, Director of Enterprise AI, Reltio
Reltio can route delay-tolerant work to Spot without changing its models or API.
Spot also stacks on top of Flex. Flex Spot is half the price of Flex and the lowest-cost way to run agents on Fireworks. Send work to Flex Spot first and fall back to Flex when capacity is tight.
Levenza builds personal agents for busy people at large enterprises, handling the admin work nobody wants to do, like complex scheduling, inboxes, expenses and travel. It moved all of its background traffic to Flex Spot.
“Our personal agents do most of their work in the background, keeping an eye on calendars, inboxes and to-dos for people who don’t have time to. That work uses far more tokens than our interactive agents, and the cost was starting to limit how proactive we could be. Moving it to Flex Spot cut that cost by about 75%. Now we can be a lot more ambitious about what our personal agents do for enterprise customers in 2027.” - Brandon Weng, Head of Engineering, Levenza
Pick the tradeoff your workload can make
Mode
Flex
Spot
Flex Spot
Price
50% off Standard
50% off Standard
Up to 75% off
Tradeoff
Speed
Availability
Both
Requests
Never preempted
Can wait, then retry
Can wait, then retry
Best for
Background agents
Evals and backfills
Retryable jobs
How to use
Flex model ID
Spot model ID
Flex Spot model ID
If a user is waiting, use Standard or an Ultra-fast model. If the job should keep running but can generate more slowly, use Flex. If the job can retry, use Spot, or Flex Spot for the lowest price.
Most agent products end up with two kinds of work, the interactive part someone is waiting on and the background part they never see. One application can use every mode. An agent might run its interactive step on an Ultra-fast model, move a long research step to Flex, and send retryable evaluations to Flex Spot. Every mode uses the same serverless API, so moving work between them is a routing choice in your application, with nothing new to run.
Open in lightbox
Compare
serverless inference modes
and
pricing
, or read the guides for
large, non-urgent workloads
and
Spot Serverless
.
If what you care about is how much work you get done for what you spend, start with Flex for background work that needs to finish, and add Spot where retry is already part of the workflow.
Talk to experts
Announcement
Inference
