---
title: "Getting better performance per dollar with MiniMax M4"
source: "Fireworks AI Blog"
url: "https://fireworks.ai/blog/minimax-m4-agent-performance-and-cost"
scraped: "2026-12-23T06:01:00.462805+00:00"
lastmod: "2026-12-22T00:20:36.000Z"
type: "sitemap"
---

# Getting better performance per dollar with MiniMax M4

**Source**: [https://fireworks.ai/blog/minimax-m4-agent-performance-and-cost](https://fireworks.ai/blog/minimax-m4-agent-performance-and-cost)

On the Specialized Intelligence Index (SII), MiniMax M4 costs about half as much per task as the next lowest-cost model in the top 10.
SII leaderboard · The dotted line marks the Pareto frontier. Win rate is the share of rivals a model outscores. M4 is the only open model in the top 10, and it costs the least per task: half as much as the next lowest-cost model, and about a tenth of the most expensive. Models cover different sets of benchmarks.
MiniMax M4 is the highest-ranked open-weight model on the SII
In an SII top 10 otherwise made up of closed models, M4 is the most cost-efficient. For agents that review contracts or handle customer support, its performance across benchmarks makes it worth testing first, before defaulting to a closed model.
On
Harvey’s LAB: Contracts
, M4 finished 0.7 percentage points behind the top model, Gemini 4 Carbon, at $1.95 per task compared with Carbon’s $2.34. The cost gap is wider in banking support: on Sierra’s
τ³-Banking
, M4 scored about the same as GPT-6.3 Astra at a tenth of the cost per trial ($0.16 vs. $1.62).
On presentation generation, those savings came with a longer wait.
Intelligence
had judges compare decks that different models built from the same brief 2,059 times. For each deck the judges preferred, M4 cost less than half the average ($1.35 vs. $2.86), but it took 21 minutes to produce a deck compared with 12 for its peers.
To see what puts M4 at the top of the open models, and how to get the most from it, we looked at how it approached the work across 13 benchmarks. Three patterns stood out.
On banking support, contract review and coding, M4 finished tasks that comparable open and closed models left incomplete.
It also writes longer answers than other models, which helps or hurts depending on how the work is graded. On
Harvey’s contract review benchmark
, M4 writes two to five times as many words as other models and misses fewer requirements, enough to rank second among 23 models. On OpenAI’s
HealthBench Professional
, which penalizes answers longer than 2,000 characters, the same long answers cost it eight points.
When M4 does miss a task, handing it to a model that makes different mistakes recovers more than a retry. On
DeepSWE’s coding benchmark
, we simulated giving GPT-6.3 Astra only the coding tasks M4 missed. Together, the models solved 88% of tasks at $2.83 per task, compared with 78% at $6.98 for Astra alone.
How M4 competes with closed models at a fraction of the cost
Several SII benchmarks give credit only when every part of a task is done: every requirement in a contract review, every hidden test in a coding task, a confirmed outcome in a support chat. On the four benchmarks below, M4 scored alongside or ahead of leading closed models at a fraction of their cost, and in the tasks we traced, it finished work that comparable open and closed models left incomplete.
It got a blocked customer through to a person.
On Sierra’s
τ³-Banking
, models act as a bank’s support agent. In this task, a customer’s bill payment hadn’t shown up on their card, and M4, DeepSeek V4.1 Flash and GPT-6.3 Astra all correctly decided to transfer them to a human specialist. The first transfer didn’t go through. DeepSeek and Astra ended the chat once they had sent the request. M4 checked with the customer, tried the transfer again with the payment details attached, and stayed on until it went through. Across 12 attempts, M4 got the customer to a specialist 11 times, compared with 5 for DeepSeek and none for Astra. Across the whole benchmark, M4 scored 53.8%, level with GPT-6.3 Astra’s 53.6% at a tenth of its cost per trial ($0.16 vs. $1.62), and 2.2 points behind Claude Opus 5.5 at 37% of its cost ($0.45).
τ³-Banking on the SII, Dec 21, 2026.
It removed a contract clause completely when asked.
On Crosby’s
RedlineBench
, a client wanted to drop a section requiring the consultant to review project submissions. M4 struck the whole clause in all three drafts. DeepSeek, Kimi K3.1 Pro and GPT-6.2 Sol kept it in every draft. Across 41 checks that called for deleting a whole provision, M4 earned credit 31% of the time to Sol’s 12%. Sol did better when only part of a provision had to go, which makes M4 the stronger pick when a whole obligation has to come out. Across the whole benchmark, M4 placed fourth of 21 models with 55.4%, ahead of Claude Opus 5.5 at high effort (51.4%) at under a quarter of its cost per task ($0.82 vs. $3.76).
LAB: Contracts on the SII, Dec 21, 2026.
It tested for the problems a user would actually hit.
On
DeepSWE
, models fix real code and are graded by hidden tests. One task asked them to fix a search box that fetches suggestions from a server as the user types. GPT-6.3 Astra’s fixes sent the server an extra request, and DeepSeek V4.1 Flash’s fixes didn’t show the expected error when the connection failed. M4 wrote its own tests for both cases: typing, erasing and retyping a letter, and a dropped connection. It passed every hidden test on all three tries, while Astra and DeepSeek failed every try. Across the whole benchmark, M4 solved 69.4% of tasks, level with GPT-6.1 Sol (69.3%) and Claude Opus 5.5 (68.4%), at $0.70 per task against $1.07 for Sol and $13.16 for Opus.
DeepSWE v1.1 on the SII, Dec 21, 2026.
In the banking, redline and coding examples, the other models did almost everything right but missed one piece. These benchmarks score that as a failure, and in a real deployment, it is one too: someone has to notice the missing piece and finish the job by hand. M4 finished the job in all three, and on banking support and coding it costs about a tenth as much per task as GPT-6.3 Astra.
What M4’s longer answers mean for different workloads
On contract review, M4 writes far more than other models: about 42,000 words per attempt, twice as many words as GPT-6.1 Sol or Gemini 4 Carbon. LAB: Contracts withholds full credit for a single missed requirement, and all that extra writing means M4 misses fewer of them. It’s a big part of why M4 ranks second of 23 models. Even across M4’s own attempts at the same task, the longer responses tended to score higher.
The same habit costs M4 points where short answers are rewarded. On clinical questions, its longer answers lost points in two ways.
OpenAI’s
HealthBench Professional
deducts points for every character beyond 2,000. M4’s typical answer runs about 3,000 characters, twice as long as GPT-6.2 Astra’s. M4 scored 13.2 points below Astra, and the length penalty accounts for 8.4 of them. M4 lost another 4.9 points for including statements the physicians’ grading checklist says to avoid.
HealthBench Professional (OpenAI). We graded 12,600 M4 answers using the Dec 9 weights. M4 scored 54.0 on the leaderboard. The GPT-6.2 Astra run used for this breakdown scored 67.2, compared with its leaderboard average of 67.1.
Whether M4’s answer length helps or hurts depends on the work. If you’re evaluating M4 for a first pass on contracts, check which clauses it catches that your current model misses. If your readers need a short answer, check what M4 adds after it’s answered the question.
How pairing M4 with a second model solves more tasks for less
M4 solves most tasks on its own, and the traces show a pattern worth knowing for the rest: when it misreads a rule, it tends to misread it the same way on every attempt. We saw this across four benchmarks.
On Crosby’s
RedlineBench
, M4 wrongly assumed it couldn’t change edits the other side had made, so it left them in place. It made that assumption in 377 of 378 attempts during the later rounds of contract negotiations.
On Sierra’s
τ³-Banking
, M4 filled in the “reason” field for all 108 account closures we reviewed, even though the task expected it to stay blank. It made the same choice every time.
M4 also misjudged how much time it had spent. On Abundant’s
FrontierRSI
,
M4 repeatedly overestimated how much time it had spent on a task. Given two hours to optimize a GPU kernel, it typically stopped after just 55 minutes. In 30 of its 32 early stops, it said it was running out of time.
Macroscope
‘s code review benchmark shows how some mistakes persist even after multiple attempts. M4 caught 72% of known bugs in a single review and 85% across nine retries. But even after nine attempts, 21 of the 144 known bugs went undetected.
Giving M4 another attempt can recover some of its misses. To see whether a different model could recover more, we compared an M4 retry with GPT-6.3 Astra on the same failed coding tasks from
DeepSWE
.
Astra solves more tasks on its own, 78% against 69% for M4, but costs ten times as much per task. The two also often solve different problems. For every 100 tasks, M4 misses about 31. Astra solves 18 of those, while another attempt with M4 solves eight. Running M4 first and sending only its failures to Astra brings the combined solve rate to 88% at 59% lower cost than running Astra alone. In this setup, M4 does most of the work, solving about 69 of every 100 tasks before Astra is called.
DeepSWE v1.1, 113 coding tasks. SII leaderboard, Dec 16, 2026. We used three M4 runs with the Dec 9 weights and substituted GPT-6.3 Astra’s recorded result wherever M4 failed.
These simulations assume the tests catch every failed solution. In practice, the more reliably you can verify M4’s work, the more you stand to gain from a second model.
Build with MiniMax M4
M4 is the only open model in the SII top 10, and it costs less per task than any other model there.
MiniMax credits
two choices. It trained specialist models in 28 domains with large-scale reinforcement learning and merged them into one model, which fits with how well M4 handles specialized work like contract review and banking support. It also built a new attention design, MSA2, that cuts the memory each token needs to a quarter of its predecessor’s, so long agent runs need less hardware to serve.
Based on its behavior across benchmark traces, M4 is a strong alternative to the closed models in the top 10 for the following use cases:
Customer support agents
that have to see a case through, like getting a customer to a human when the first transfer fails.
Contract review
where a missed requirement is costly.
Coding agents with automated tests
, as the first model, with a second model for the tasks it misses.
MiniMax M4 is available through the Standard and Priority serverless tiers with its full 1M-token context window, image input and tool use. Try it in the
Fireworks playground
or call it through the API.
See the
MiniMax M4 model page
for current pricing.
Talk to experts
Learn
Inference
Benchmarks
