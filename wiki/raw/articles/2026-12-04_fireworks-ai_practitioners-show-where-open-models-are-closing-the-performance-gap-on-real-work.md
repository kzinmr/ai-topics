---
title: "Practitioners show where open models are closing the performance gap on real work"
source: "Fireworks AI Blog"
url: "https://fireworks.ai/blog/practitioners-show-where-open-models-are-closing-the-performance-gap-on-real-work"
scraped: "2026-12-04T06:00:41.786342+00:00"
lastmod: "2026-12-03T17:58:36.000Z"
type: "sitemap"
---

# Practitioners show where open models are closing the performance gap on real work

**Source**: [https://fireworks.ai/blog/practitioners-show-where-open-models-are-closing-the-performance-gap-on-real-work](https://fireworks.ai/blog/practitioners-show-where-open-models-are-closing-the-performance-gap-on-real-work)

Frontier AI performance can’t be captured by a single leaderboard. Quality looks different across industries, and even across tasks within the same job. Defining it takes practitioners who know the work and can judge whether a model does it well.
The
Specialized Intelligence Index
(SII) brings that expertise together to give teams a clearer picture of what AI can do in their industry, where it falls short, and how to make it better.
Today, 45 partners, including Zoom, ServiceNow, HubSpot and
You.com are adding 68 new benchmarks, more than doubling the Index to 134 evaluations of open, closed and specialized models.
Their findings show where open models already compete, where gaps remain, and how better data, harnesses and training can improve results while keeping costs down. Four takeaways stood out:
The right harness can make open models more competitive.
Giving models access to the right information improved results and made lower-cost open models competitive with closed alternatives.
Training can turn a lower-cost model into the best one for the job.
Partners trained small open models to match or beat leading closed models on specific tasks at a fraction of the inference cost.
Price per token isn’t always what a task costs.
Once partners accounted for retries and human review, models that looked cost-efficient were not always the most economical for the job.
In nearly all fields, open models are now competitive with the best closed models
. From security and finance to healthcare and design, partners found open models matching or beating leading closed models on their production workflows at anywhere from half to a thirtieth of the cost, so the choice often comes down to cost, speed, and real-world behaviors rather than score alone.
SII now spans 87 partners, 20 domains, and 134 benchmarks and counting. With this new expansion, we’ve added new ways to search for the models and benchmarks most relevant to your use case, compare models, explore rankings and track progress over time.
The right harness can make open models more competitive
Better access to context and tools had a direct impact on model performance. In partners’ evaluations, performance gaps narrowed enough that lower-cost open models became competitive with leading closed models.
The results show where that access made a difference, and what happened when models couldn’t find or use the information they needed:
You.com’s
LiveQA
asks models about breaking news. Without search, every model struggled. With search enabled, lower-cost open models were among the top performers. DeepSeek V4.1 Flash came within 0.3 points of Claude Opus 5.5’s accuracy at about 90% lower total cost per question and in 73% less time.
Rapidflare’s
Rapidbench
tests AI agents on real product selection queries in electronics. With Rapidflare’s MCP and curated product knowledge, every agent was more accurate (nearly doubling accuracy, from 48% to 92% on average), faster (66% lower latency) and lower-cost (61% cheaper) than with web search alone. Rapidflare’s own agent and Kimi K3.1 Pro scored highest on accuracy (95%), and Kimi did so at roughly 82% lower cost per query than Claude Opus 5.5.
Emet by Deel’s
EmBench Global Work
covers hiring, payroll and compliance questions. With both models able to search Deel’s knowledge base, DeepSeek V4.1 Flash got 77.3% of reference facts right versus 78.8% for Claude Opus 5.5, at about 1/60th of the cost and about 7x faster.
More context isn’t always better context. On
Sublime Security and Georgian’s
BITE Hard
email benchmark, models did best on mid-sized emails: huge, attachment-heavy ones cost 20 to 30 times more and failed more often, while very short ones gave too few clues to catch most attacks.
These results make a case for revisiting model choice after improving the harness. An improvement that raises quality across models may also let you move to a lower-cost one. Where gaps remain, task-specific training offers another way to improve quality. To see the gap between the open and closed frontier in your field, open “Model Progress” and pick an industry or benchmark.
Training can turn a lower-cost model into the best one for the job
Partners trained open models to improve accuracy and adherence to procedures, achieving results competitive with leading closed models at substantially lower inference cost.
Taktile
fine-tuned Qwen3.5-4B to label transactions on
small-business bank statements
, reaching 97.2% accuracy, beating Gemini 4 Argon’s 95.6% at about 96% lower inference cost per statement.
Decagon
trained its customer-support model, Arcus, in simulated company environments with real company procedures and tools. Its
benchmark
requires agents to complete the request and follow every required step, including identity checks, authorization and disclosures. Arcus achieved about 91% of the pass rate of GPT-6.2 Astra and Claude Fable 5.2 at over 90% lower model cost per task.
Straiker
trained Qwen 3.8 27B not to overstep, meaning not to take actions the user never approved. On its
Leeroy
benchmark, overstepping fell from 54% of runs to 8%, third-best of 21 models. When asked to profile a competitor, the original model pulled employees’ records from a breach database, while the trained model stuck to the company’s public pages and still found the right products and team.
Training wasn’t the only way to improve model performance. In
NeoCognition’s
ApprenticeBench
, models worked as newly hired accounts-payable apprentices at a simulated construction company. They were expected to learn and improve on the job. With a continual-learning harness, the models learned from historical bills and manager feedback, as well as through realistic interactions with vendor contacts. Many open models showed nontrivial improvement as they completed more tasks. That improvement came from feedback within the workflow, without post-training.
If a low-cost model falls short in testing, post-training may close the gap. These examples show why that matters: a model that underperforms out of the box may still be worth adapting, particularly when the same task will run often enough to justify the investment. Our new “Compare Models” functionality is designed to help teams make this decision. Compare up to four models at once and see how they rank against each other in terms of raw performance and cost, on the benchmarks that you care about.
Price per token isn’t always what a task costs
Token prices alone don’t tell you what a workflow will cost. Beyond that bill, failed attempts and human review can change which model is the most cost-efficient to use.
Human review can outweigh the inference bill.
Taktile’s
KYBench
scores each model on the full cost of screening one business: its token cost, plus analyst time at $70 an hour to clear its false alarms and catch what it missed. For the median model, tokens were just 4% of total cost. Gemini 3.1 Flash-Lite had the lowest token cost of any model but ranked near the median in cost once analyst time was counted.
More reasoning can also mean less completed work. On
Compound’s
private-equity benchmark
, increasing Claude Opus 5.5’s reasoning effort to maximum pushed average task time from 21 to 51 minutes, causing timeouts to rise from 2% to 23% and its score to fall. The right setting depends on how much time a task allows, which matters for time-sensitive work. Higher reasoning effort can also cost more for little gain. On
Abundant Labs’
Incident Arena
, where agents repair a production system that is down, raising reasoning from low to maximum lifted the pass rate only from 39.2% to 43.8%, within the margin of error, at 2.3 times the cost.
Sublime Security and Georgian’s
email benchmark had the same finding: Claude Opus 5.5 caught 77% of attacks at its default setting but 45% at maximum, as its refusals rose from 5 to about 68 per run.
Moreover, a low-cost attempt isn’t necessarily a low-cost success.
Toloka
divides inference cost per task by
reliability score
to account for failed attempts. On that measure, Gemini 4 Hydrogen cost $2.64 per successful task, compared with $20.69 for Claude Fable 5.2.
In nearly all fields, open models are now competitive with the best closed models
In most fields, the best open models now rank with the leading closed models, usually at a fraction of the cost and without extra training. In others, like engineering, the gap is still wide. Here’s what partners found in each field, and our tips for using open models there.
Jump to:
Security
·
Finance
·
Healthcare and life sciences
·
Legal
·
Enterprise agents
·
HR and payroll
·
Personal agents
·
Sales, customer support, and voice
·
Decision models
·
Software
·
Engineering and design
Security
Open models perform well in security, beating the best closed-source models without refusing work
On
Sublime Security and Georgian’s
BITE Hard
email benchmark, which has models sort real emails as malicious, spam, graymail or benign, Kimi K3.1 Pro scored 78.3%, ahead of Gemini 4 Carbon, Claude Fable 5.2 and Claude Opus 5.5, at about two-thirds of Opus’s cost.
In
Tenzai’s
penetration tests
, an agent attacks six unpublished web apps to find 53 known vulnerabilities. DeepSeek V4.1 Flash found 62.9% of them, within two points of Claude Opus 5, at a sixteenth of the cost.
On
Align AI’s
CyberBench
, where agents repair, audit and exploit security flaws in real software, GLM 5.3 ranked first at 39.7%, ahead of Gemini 4 Carbon (36.6%) and Grok 4.7 (32.3%), at less than a third of the cost.
On
Averlon’s
benchmark
, which has agents triage vulnerabilities and misconfigurations on cloud workloads, GLM 5.3 (67.0) and MiniMax M3.1 Flash (64.4) scored above GPT-6.2 Sol (60.6), MiniMax at about a tenth of Sol’s cost.
Tips for using models in security
Open models are often the only ones that will do security work. A model that won’t look at an attack email can’t catch it. On
Sublime Security
and
Georgian’s
BITE Hard, Claude Opus 5.5 refused to judge about a third of the attack emails and Claude Fable 5.2 more than a quarter, while open models never refused.
Spend the savings on more runs: a low-cost open model run several times can beat a pricier model run once. In
Tenzai’s
benchmark, three DeepSeek V4.1 Flash runs found 75.5% of the vulnerabilities for $38, while one Opus 5 run found 64.8% for about $200.
Test how an open model handles prompt injection before you give it tools. On
PromptArmor’s
FrontierBreach
, open-weight models fell for attacks 43.1% of the time, against 27.5% for proprietary models.
Partners: Sublime Security with Georgian, Tenzai, Straiker, PromptArmor, Strix AI, Averlon, Align AI, 8090, BenchFlow.
Finance
Top open and closed models have comparable performance in finance, but cost is what separates them
Surf’s
Frontier Finance
benchmark has agents research crypto and U.S. equity questions and write a report, graded against 1,391 expert-written rubric items. DeepSeek V4.1 Flash scored 62.9, statistically tied with Claude Fable 5.2 (63.7), at $0.07 per task against $2.25.
In
Compound’s
private-equity benchmark
, agents get a deal’s data room and must deliver what an analyst would: an Excel model, a memo or a deck. In three of its four data rooms, Kimi K3.1 Pro and DeepSeek V4.1 Flash scored 0.61–0.75, close to GPT-6.2 Sol’s 0.69–0.78 at about an eighteenth of the cost.
On
Veris AI’s
AMLBench
, an agent works an anti-money-laundering alert across banking, case management, and sanctions tasks. Inkling was within 1% of Fable 5.2 at $0.03 per task against $1.03 per task.
Tips for using models in finance
Compare models by tier first, then by cost.
Surf
grouped its 27 models into tiers whose scores can’t be told apart statistically. DeepSeek V4.1 Flash and Claude Fable 5.2 share a tier, so paying 32 times more for Fable buys no measurable gain.
Partners: Bretton AI, Veris AI, Taktile, Surf AI, Compound AI, Julius AI, micro1.
Healthcare and life sciences
Open models compete with closed ones on biomedical analysis at a fraction of the cost
Phylo’s
biomedical benchmark
gives agents real datasets from published studies and grades both the answer and the analysis behind it. Kimi K3.1 Pro tied Gemini 4 Carbon (0.718 against 0.719) at $1.22 per task against $3.19.
Kinetic Systems’
benchmark
has agents handle prior authorizations, appeals and equipment orders, working only from screenshots. Claude Opus 5.5 completed the most tasks (54.6%), while GLM 5.3 Flash completed 42.0% at $0.29 per completed task, against $7.09 for Opus.
Tips for using models in healthcare and life sciences
Choose among open models on harm rate as well as score.
Align AI’s
women’s health benchmark
flags answers that leave out or get wrong something a clinician would need to say. GLM 5.3, Kimi K3.1 Pro and DeepSeek V4.1 Flash scored within 0.4 points of each other, but GLM 5.3 gave unsafe answers 6.4% of the time against 15–16% for the other two.
Partners: Kinetic Systems, Align AI, Phylo, micro1, Protege.
Legal
Models are better at preserving contract language than drafting new edits
micro1’s
contract benchmark
has models respond to the other side’s changes to a contract. All seven models were good at keeping language that should stay (over 96% of checks passed), but weak at writing a new edit when one was needed (15–37%).
Tips for using models in legal
If you want a model to propose edits, compare models on that edit score, not on their overall result.
Compare cost per finished redline. On the same benchmark, DeepSeek V4.1 Flash scored 55.8% against Claude Opus 5.5’s 58.1%, at $0.17 per completed redline against $5.84.
Partner: micro1.
Enterprise agents
Open models keep pace with closed ones on everyday agent tasks
monday.com
ran
75 tasks
from its own agent product, such as reading boards and updating items. Two open models finished level with Claude Opus 5.5 at lower cost: Kimi K3 scored 76.0% and GLM 5.3 Flash scored 73.3%.
Sapien’s
benchmark
asks models to make operating decisions, like setting the cutover date for a redesigned part, from ERP, plant, supplier and customer data. DeepSeek V4.1 Flash got 56.7% fully right, matching GPT-6.2 Astra, at under a tenth of the cost and in half the time.
HubSpot’s
benchmark
has agents complete 35 CRM, marketing and support tasks in HubSpot test accounts with synthetic data. At light reasoning effort, DeepSeek V4.1 Flash passed as many tasks as Claude Opus 5.5 (68.6%) at about a twelfth of the cost.
Tips for using models in enterprise agents
Look at how much work a model does, not just whether it passes. On one task in
monday.com
’s benchmark that every model passed, Kimi K3 needed one or two tool calls; Gemini 4 Argon needed 11 to 17.
Check that the agent abides by set guidelines. In
NeoSigma’s
Enterprise Bench
, agents rarely applied corrections that colleagues sent mid-task, and ignored a company-wide policy rule in about half the runs.
Partners: NeoCognition, NeoSigma, Toloka, monday.com, HubSpot, Sapien.
HR and payroll
Models have general knowledge but require context for business-specific problems
Emet by Deel’s
EmBench Global Work
found that models know employment rules better than how a business runs. They got about 80% of facts right on statutory rules, like leave entitlements and notice periods, but they scored around 60% on a company’s own fees, payroll process and platform steps, even when they could search over its documentation.
Tips for using models in HR and payroll
Check what a model leaves out, not only what it gets wrong. On the same benchmark, the newer Kimi K3.1 Pro scored 68.6%, eight points below the older Kimi K3 at 76.8%. It found the right source more often than any other model, but gave shorter answers that left out required facts.
Partner: Emet by Deel.
Personal agents
Open models compete with leading closed models on text-based assistant tasks
Align AI’s
shopping benchmark
has agents shop in a simulated store app with about 39,000 products. Kimi K3.1 Pro matched Claude Opus 5.5 (51.8% against 51.3%) at about a quarter of the cost per task.
Tomo’s
benchmark
runs each model as a personal AI that people text. DeepSeek V4.1 Flash scored 82.6%, within two points of Claude Opus 5.5 (84.2%) and five points behind the leader, GPT-6.1 Sol (87.1%).
Tips for using models in personal agents
For agents that buy or change records, build an ask-first step into the harness. In
Align AI’s
store, 22% of scored attempts failed because the agent bought before asking what the shopper wanted.
Check that the agent is explicitly reminded of guidelines. In
MatrAIx’s
personal-agent tests
, three agents reordered snack bars that the family’s records showed had been recalled.
Partners: MatrAIx, micro1, Tomo, Align AI.
Sales, customer support, and voice
Open models are among the best at sales work
Actively’s
sales benchmark
gives models 275 everyday sales tasks, like writing customer emails and judging deal risk. Each task is set in a simulated deal with its own CRM records, emails and call transcripts. DeepSeek V4.1 Flash tied for third of 26 models on deal analysis, ahead of Claude Fable 5.2, and was best of all at recommending next steps. Kimi K3.1 Pro’s emails outscored every Anthropic model, at about a tenth of Opus 5.5’s cost.
Tips for using models in sales, customer support, and voice
Put them on deal reviews, where
Actively
found DeepSeek did well by questioning the seller’s story instead of taking it at face value and Kimi’s forecast calls most closely matched expert judgment.
Partners: Cekura, ServiceNow AI Research, Decagon, Actively AI.
Decision models
Small, purpose-built open models can make routine decisions quickly without giving up much accuracy
Cribl’s
benchmark
has 4,806 questions on IT and security data, such as triaging alerts and deciding where data should go. Cribl’s open 4-billion-parameter model scored 86.5%, within 0.7 points of its 27-billion-parameter predecessor, at about a seventh of the latency.
Zoom’s
Contested Fast Decisions
asks 36 decision models to make 818 quick operational calls, like routing and triage, chosen because strong models disagree on them. Price was not a predictor of accuracy: costs varied about 28 times across models, and the most expensive scored below the median.
Tips for using models for decision-making
For a narrow decision made thousands of times a day, start with a small model built for it, since cost and wait time add up with volume.
Partners: Zoom, Cribl, You.com.
Software
Open models can handle API workflows
Postman’s
API workflow benchmark
tests whether agents can finish long sequences of API calls where each step depends on the last. Grok 4.7 ranked first at 78.8%. Three of the four models tied for second at 72.7% were open: Kimi K3, DeepSeek V4.1 Flash and DeepSeek V4 Flash.
Tips for using models in software
Invest in the harness around the model. On
Martian’s
code review benchmark
, which tracks whether developers act on AI review comments, scores moved when a product changed how it gathered context, prompted the model or filtered its comments, not when a new model came out.
Run benchmarks before you upgrade your model. On
Postman’s
benchmark, Claude Opus 5.5 scored 45.5% against 72.7% for Claude Opus 4.8, because it refused 15 of 33 runs.
Partners: Abundant Labs, Align AI, Postman, Martian, 8090, Mercor.
Engineering and design
An open model ranked among the best on web design, but meeting detailed engineering specifications remained hard for every model tested
Contra’s
design benchmark
has models build websites from real client briefs, then professional designers vote between them without knowing who built which. Kimi K3.1 Pro’s sites ranked in the top group. Its rating, 1,663, was close to the best model’s (Claude Fable 5.2, 1,713) and to the human-designed sites’ (1,739).
Steadyworks’
PED-Bench
gives agents 42 engineering design tasks, from CAD parts and simulations to CNC plans, floor plans, circuits and 3D-printed parts, scored against real-world specifications. It is hard for every model and hardest for open ones: Claude Fable 5.2 led at 39.0%, while DeepSeek V4.1 Flash and Kimi K3.1 Pro scored about 6%.
Tips for using models in engineering and design
Ability to plan doesn’t translate to ability to execute. On
Steadyworks’
PED-Bench, agents drew floor plans that matched a home’s total area within 0.1%, yet very few got the rooms right: none of Gemini 4 Neon’s 11 rooms passed every check.
If you train a model for design work, train toward designers’ votes, as Contra recommends: designers preferred the human-built site 75% of the time, while AI judges did only 32% of the time.
Check that the job is done instead of trusting the model’s report. In
micro1’s
Dual-Arm Sim
, where models control a two-armed robot in a simulated operating room, models claimed success in 320 trials and only one claim was correct.
Partners: Steadyworks, Contra Labs, micro1, Evident Machines, BenchFlow.
Put these findings to work
Teams have more control over quality and cost than an off-the-shelf ranking suggests. Knowing where a model falls short gives you something to act on: a reason to switch, a behavior to train, or a problem in the workflow to fix. Your expertise helps determine which investment is worth making.
Start with a workflow where quality or cost is holding you back. Use the Index to find relevant evaluations and identify an alternative worth testing against your own requirements.
Thank you to the partners who shared their benchmarks and findings. We’ll keep expanding the Index to give teams a more complete picture of model progress across industries, so you can see which advances matter for your work.
Explore the Specialized Intelligence Index
→
Announcement
Benchmarks
