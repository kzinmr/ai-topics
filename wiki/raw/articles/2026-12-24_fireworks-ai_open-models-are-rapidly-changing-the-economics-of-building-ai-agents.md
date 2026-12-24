---
title: "Open models are changing the economics of AI agents"
source: "Fireworks AI Blog"
url: "https://fireworks.ai/blog/open-models-are-rapidly-changing-the-economics-of-building-ai-agents"
scraped: "2026-12-24T06:00:33.766079+00:00"
lastmod: "2026-12-23T23:10:39.000Z"
type: "sitemap"
---

# Open models are changing the economics of AI agents

**Source**: [https://fireworks.ai/blog/open-models-are-rapidly-changing-the-economics-of-building-ai-agents](https://fireworks.ai/blog/open-models-are-rapidly-changing-the-economics-of-building-ai-agents)

On some agentic tasks, DeepSeek V4.1 Flash 1214 now rivals frontier models at 98% lower inference cost. We examined 13 Specialized Intelligence Index benchmarks to understand where that advantage holds and what still separates it from the frontier.
Open models are changing what companies can afford to build with AI. On some of the most demanding agentic tasks, they’re challenging assumptions about how much it costs to get the best results.
On DeepSWE, Thinking Machines’ Inkling 2 Small ranked second among 19 models by the number of coding tasks it solved within three attempts, ahead of GPT-6.3 Astra and Claude Opus 5.5. On Rogo’s Big Finance Benchmark, Meta’s Muse Spark Open came within 1.4 percentage points of the leading model, Gemini 4 Argon, at 64% lower inference cost per task.
Lower inference costs can also change how much work an agent completes before it runs out of budget.
Ramp recently
put this to the test
, giving three AI models $1,000 each to scan one of its critical infrastructure repositories. DeepSeek identified 34 potential vulnerabilities, compared with 10 for Astra and eight for Mythos. Both frontier models exhausted their budgets before completing the task.
The economics of a model can change in the time it takes a company to evaluate and deploy it. Between October and December, DeepSeek V4.1 Flash improved on every benchmark we tracked across both releases, while its token prices fell by half.
At Fireworks, we examined 13 benchmarks in the Specialized Intelligence Index (SII) and thousands of individual agent runs to understand what drove those improvements, where V4.1 Flash competes with frontier models, and where post-training could take it further.
Complex agentic work at a fraction of frontier prices
The cost of running an agent can vary by orders of magnitude depending on the task and the model performing it. A browser agent might spend a few cents navigating a website, while a security agent can spend hundreds of dollars investigating vulnerabilities in a single application.
On Epiq’s CorporateBench, which tests agents on legal tasks involving corporate email archives, Thinking Machines’ Inkling 2 Small scored 75.0% compared with 82.2% for the leading model, GPT-6.1 Sol, at 71% lower inference cost per task.
We saw an even larger cost difference in software engineering. On DeepSWE, V4.1 Flash scored 80% compared with GPT-6.3 Astra’s 77.8%, a difference within statistical uncertainty. Astra cost roughly 44 times as much per attempt ($6.98 vs. $0.16).
Open in lightbox
On Novee’s PWNBench, which measures how effectively AI agents identify software vulnerabilities, V4.1 Flash ranked third overall and first among open models. Across four attempts per application, it identified 42% of known vulnerabilities at an average API cost of $5.28. Gemini 4 Argon identified 43% at $155, while Claude Opus 5.5 identified 57% at $301.
Those numbers alone might suggest an easy choice between DeepSeek and Gemini. But Gemini was more precise and identified a greater share of higher-severity vulnerabilities. For security teams, those differences could justify the premium.
Once an agent meets a workflow’s quality requirements, cost becomes a product decision. It shapes how often an agent can run, how much work it can take on, and which features a company can afford to offer its customers.
How V4.1 Flash got better and more cost-efficient in two months
Falling token prices explain only part of the story. How a model approaches a task can also change how much it costs to complete.
Some of V4.1 Flash’s largest gains between October and December came in software engineering and web automation. On DeepSWE, where agents resolve issues in real-world codebases, its completion rate rose from 69.6% to 80%. On Uniphore’s WARC-Bench, where agents navigate websites using screenshots, it rose from 70.5% to 78.6%.
Open in lightbox
Examining individual agent runs revealed one reason for these gains. In one DeepSWE task, the October model read source files two at a time. Its successor requested eight at once, finishing in 94 turns instead of 164 and passing all 43 tests, including two its predecessor missed.
We observed this increased use of parallel tool calling across all three coding agent environments we tested on DeepSWE. In Claude Code, Kimi Code, and Pi, V4.1 Flash grouped more actions into each turn and needed 40% to 50% fewer turns per task.
To understand how the agent environment affected these gains, we ran a separate evaluation on Fireworks serverless, comparing the October and December releases across seven combinations of benchmarks and agent environments.
Open in lightbox
On Terminal-Bench, a benchmark of command-line tasks, the largest gains in speed and accuracy came in different agent environments. In Claude Code, V4.1 Flash nearly halved execution time while maintaining similar accuracy. The frequency of parallel tool calls remained unchanged, but the model generated roughly half as many output tokens. In Codex, accuracy improved by 5.6 percentage points, while execution time increased by 28%.
The same model upgrade can have very different economics depending on the agent it runs in. For teams forecasting inference spend, testing a model in their own environment is more informative than comparing token prices alone.
What benchmark scores don’t tell you
Even within the same environment, two models with similar scores can behave very differently. How they arrive at an answer, where they make mistakes, and how they recover can all affect the cost of getting a reliable result.
The value of retries depends on what you can verify
On DeepSWE, both V4.1 Flash and Inkling 2 Small solved more coding tasks than GPT-6.3 Astra when given three attempts. When we counted only the tasks each model solved on every attempt, Astra came out ahead.
Open in lightbox
When automated tests can reliably detect a failure, giving a lower-cost model another attempt may be well worth the expense. When errors are difficult to catch, consistency becomes more valuable.
Correct code doesn’t always meet engineering standards
Snorkel’s Senior-SWE Bench
evaluates both functional correctness and implementation quality. V4.1 Flash produced functionally correct solutions on 47.3% of attempts, close to Kimi K3.1 Pro’s 49.5%.
The gap widened on implementation quality. Of the correct solutions each model produced, 37% of DeepSeek’s cleared the benchmark’s quality checks, compared with 47% of Kimi’s.
Even by this stricter measure, each tasteful solve cost 82% less in agent calls with V4.1 Flash ($2.99 vs. $16.33). Whether those savings hold in production depends in part on how much time engineers spend reviewing and revising the code.
Higher scores can hide behavioral regressions
On Sierra’s τ³-Banking, agents must resolve customer support requests while following banking policies. V4.1 Flash improved its completion rate from 46.8% to 51.0% between October and December.
Yet the December release made 284 attempts to unlock nonexistent tools across 43 trials, compared with a single attempt by its predecessor. It completed just 21% of those trials, compared with 52% of the remaining trials.
A team monitoring completion rates alone would have seen a successful upgrade. The regression only became apparent when we examined the agent’s individual actions.
Knowing when to stop matters
On HUD’s SheetBench-50, which evaluates agents on spreadsheet tasks, V4.1 Flash wrote a correct formula early in one attempt. It then spent roughly 180 steps rechecking its work and reached the step limit before completing the final two cells.
We saw a similar pattern on Epiq’s CorporateBench. Inkling 2 Small reached the 30-minute time limit on 55 of 384 attempts. In 51 of those, it submitted no answer, although most had already drafted answers in their reasoning. Those 55 attempts accounted for 30% of total inference spending.
In some cases, the model already knows the answer. Teaching it when to stop could improve completion rates while reducing inference costs.
The case for specializing open models
One of the biggest advantages of open models is that their performance at release is only a starting point. When the remaining gap comes down to a few recurring behaviors, closing it through post-training may be a better investment than continuing to pay frontier prices.
We explored this approach in cybersecurity. Using reinforcement learning, Fireworks Labs trained the October release of V4.1 Flash to repair software vulnerabilities. On CWE-bench v2, the resulting model,
Forge-cyber-1
, successfully repaired 70.1% of vulnerabilities on its first attempt, up from 58.25% for the base model.
Much of the data needed to improve these models already exists inside companies. Code reviews capture the engineering standards that functional tests miss. Successful agent runs demonstrate how to recover from failed actions. Automated tests can reward agents for completing tasks correctly and efficiently.
As general intelligence becomes a commodity, the competitive advantage shifts to specialization.
This study was developed in collaboration with our Specialized Intelligence Index partners HUD, Macroscope, Novee, Snorkel, and 8090.
Methodology
We evaluated DeepSeek V4.1 Flash (1214) across 13 benchmarks in the
Specialized Intelligence Index
, including 10 with results from both the October and December releases. We also drew on SII evaluations of Thinking Machines’ Inkling 2 Small and Meta’s Muse Spark Open.
The first chart compares selected open models with the highest-scoring proprietary model on each benchmark. Each benchmark follows its own scoring criteria. Small differences in scores may fall within statistical uncertainty.
We calculated inference costs using recorded token usage and applicable model pricing, including cached input. Novee and Snorkel provided their own API spending data. Costs exclude human review and other operational expenses.
For PWNBench, we used results provided by Novee at four attempts per task for each model. These differ from the results displayed on the SII leaderboard.
For the agent environment analysis, we separately tested both DeepSeek releases on Fireworks serverless across 113 DeepSWE tasks and 89 Terminal-Bench tasks, with three attempts per task in each environment.
We identified potential opportunities for post-training based on observed agent behavior. We did not test those interventions as part of this study.
Talk to experts
Learn
Benchmarks
Inference
