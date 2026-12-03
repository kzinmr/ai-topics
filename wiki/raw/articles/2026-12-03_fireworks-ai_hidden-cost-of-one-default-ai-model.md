---
title: "When to mix open and closed AI models: Data from 1,259 tasks"
source: "Fireworks AI Blog"
url: "https://fireworks.ai/blog/hidden-cost-of-one-default-ai-model"
scraped: "2026-12-03T06:00:10.055683+00:00"
lastmod: "2026-11-30T19:08:08.000Z"
type: "sitemap"
---

# When to mix open and closed AI models: Data from 1,259 tasks

**Source**: [https://fireworks.ai/blog/hidden-cost-of-one-default-ai-model](https://fireworks.ai/blog/hidden-cost-of-one-default-ai-model)

A strong default model is an appealing choice for an AI application: one model that can handle a wide range of work. But could other models complete tasks it misses, or handle the same work at lower cost?
We analyzed 1,259 tasks across eight practitioner-built benchmarks in the
Specialized Intelligence Index
(SII). GPT-6 Astra completed 52%, more than any other model. Yet other models completed 255 tasks Astra missed. Open models completed about four in five of those.
Even when leading models completed a task, other models often completed it at a lower average inference cost per attempt. That was true for 93% of the tasks Astra completed and 99% of those Claude Opus 5.5 completed across the six benchmarks where we tested it.
These results show the opportunity, but teams still need a way to act on it. We tested whether choosing models by task type could reduce costs or improve completion.
When does a higher-cost model earn its price?
A successful result doesn’t tell you whether the model’s cost was necessary. On 421 of the 653 tasks Astra completed, nearly two-thirds, at least one other model completed the same task at an average inference cost per attempt at least 90% lower than Astra’s.
That overlap accounted for a substantial share of Astra’s spending. Running Astra across all evaluated tasks cost $3,920 in inference. Of that total, 44% went to tasks a lower-cost model also completed, and 53% went to tasks Astra did not complete. Just 2.5% went to tasks Astra completed that no lower-cost model did.
Claude Opus 5 and Claude Opus 5.5 showed a similar pattern: for each model, about 1% or less of inference spending went to tasks it completed that no lower-cost model did. That doesn’t make the rest of the bill avoidable. But it shows why a cost review should examine successful work as well as failures.
Across the 901 tasks with a recorded completion and cost, 846 (94%) had a model that completed them for under $1 per attempt on average. On 434 of those tasks, an open model had the lowest cost among the models that completed the task.
The largest cost gaps appeared on tasks many models could handle. Where more than 60% of tested models completed a task, Astra was never the lowest-cost model to do so. Its cost per attempt was a median of about 24 times that of the lowest-cost model that completed the same task.
On harder tasks, Astra’s higher cost could be justified. On 47 tasks, Astra had the lowest cost per attempt among the models that completed them, 44 of which were completed by no more than 20% of tested models. On about half of those 44 tasks, Astra was the only model to succeed.
A difficult task can justify using a higher-cost model. It doesn’t justify using that model for every task around it. The economics depend on your workload mix: how often it completes tasks that alternatives miss, and how often lower-cost models complete the same work.
Rankings can hide capabilities available beyond the leading model
When your strongest model fails a task, it’s tempting to assume other models will struggle too. But a model that completes less work overall can still succeed where the leader fails.
GPT-6 Astra completed 52% of the 1,259 tasks, more than any other model in our analysis. Across all tested models, 72% of tasks were completed by at least one model. Other models completed 255 tasks Astra didn’t.
Open models supplied much of that additional capability, completing about four in five of those 255 tasks. That makes them worth testing on tasks your default model misses, even when their overall scores are lower. Their value here is additional capability, not just potential cost savings.
A model’s standing can also change across workloads. Gemini 4 Argon leads
Rogo’s financial-research benchmark
but finishes last of 14 models on Factory’s legacy-code benchmark. Strength on one workload is a poor reason to dismiss alternatives on another.
This is where
combining models in an ensemble
can expand what an application handles. An additional model doesn’t need to outperform the default overall; it needs to succeed on work the default misses. Evaluating models only as replacements can overlook that contribution.
A strong domain score can hide weaknesses within your workload
Choosing a model for your domain narrows the search, but it doesn’t tell you how well that model handles each part of your workload.
Epiq CorporateBench
asks the same 48 questions about a company in two settings: querying its records database or finding answers across its emails and documents. With database access, at least one tested model completed 98% of questions. With the email and document archive, that fell to 29%.
Model performance can also change as a workflow progresses. In
Crosby’s Redline Bench
, an agent negotiates a contract over four rounds. At least one tested model completed just 7% of tasks involving the first proposed edits, compared with 40% of tasks involving responses to later drafts.
The codebase affects both completion and cost. On
Factory’s Legacy-Bench
, at least one tested model completed 91% of Java 7 tasks, compared with 72% of COBOL tasks. Among completed tasks, the median cost per attempt for the lowest-cost model to complete each task was nearly three times higher for COBOL: 17 cents versus 6 cents for Java 7.
A benchmark score reflects its mix of tasks, which may differ from yours. Evaluate the tasks and conditions your application depends on separately: a strong average can hide a weakness in the part of the workflow that matters most.
When to keep, switch, or combine models
The earlier comparisons identify lower-cost alternatives after seeing which models completed each task. In practice, teams need to choose a model before knowing how it will perform. We tested whether results from a sample of the work could guide that choice.
We built four illustrative workloads from the benchmark tasks, representing clinical, financial, legal and software work. For each, we compared three approaches: use Astra throughout, select one model for the whole workload, or select a model separately for each type of task within a workload. A legal workload, for example, could use one model for questions about company records and another for contract negotiation.
For each task type, we randomly split the benchmark tasks into two halves. Using recorded results from the first half, we selected the model with the lowest inference cost among those that completed at least 95% as many tasks as the best performer. We then measured how that model performed on the remaining half. We repeated this process 400 times with different random splits and averaged the results.
Clinical workload: limited reason to change from Astra.
Lower-cost models completed too few tasks to qualify under the selection rule on clinical consultations and clinical writing, so it retained Astra almost every time. Selecting models separately by task type offered modest savings, with a slightly smaller share of tasks completed.
Finance workload: switching saved more; combining completed more.
Selecting one model for the whole workload, usually
Kimi K3.1 Pro
, delivered the largest cost reduction. Selecting models by task type completed more work, but cost more than the single-model alternative. Customer support in banking drove the gains: K3.1 Pro completed 68% of those tasks, compared with Astra’s 49%, at half the inference cost. Lower-cost choices for financial research did not preserve Astra’s completion rate on held-out tasks, supporting evaluation of Kimi for customer support alongside Astra for research.
Legal workload: retain Astra for negotiation and use lower-cost models elsewhere.
No other model completed as many contract-negotiation tasks as Astra. But GPT-6 Luna completed 86% of records-database questions, compared with Astra’s 85%, at 97% lower cost. GPT-6.1 Sol matched Astra on knowledge-base and classification tasks at 84% lower cost. Combining models offered savings on those tasks while retaining Astra where alternatives fell short.
Software workload: combining models delivered larger gains than a single replacement.
Selecting one model for all software tasks matched Astra’s overall completion rate at lower cost. Selecting models separately for code fixes, app building and legacy-code maintenance reduced cost further and increased the share of tasks completed.
You don’t have to replace your strongest model to reduce your dependence on it. It can remain the right choice for part of the workload while other models reduce costs or complete more tasks elsewhere.
Fireworks Nexus
helps teams put this approach into practice with an ensemble of open and closed models.
Model choice should evolve with the work
Every new model release can change which work is worth assigning to it. A model may offer lower costs on familiar tasks, handle failures your default leaves unresolved, or improve one critical step without being a better choice for the whole application.
Start with one task type your app handles often. Use the
Specialized Intelligence Index
to shortlist an open model, then test it against your current model on the same examples. Compare how often each meets your quality bar, what each attempt costs, and which tasks each misses.
Methodology
Benchmarks and tasks.
We analyzed 1,259 tasks from eight SII benchmarks: Rogo’s Big Finance Benchmark (financial research),
Sierra’s τ³-Banking
(customer support in banking with database tools and a simulated user), Epiq’s CorporateBench and Crosby’s Redline Bench (legal), OpenAI’s
HealthBench Professional
(clinical consultations, clinical writing and medical research questions), and
DeepSWE v1.1
, Factory’s Legacy-Bench and
Replit’s ViBench 2.0
(software engineering). Between 9 and 21 models were evaluated per benchmark, with 25 models in total. Within each benchmark, we included only tasks attempted by every model evaluated on it. Model coverage differs across benchmarks, so individual models’ totals do not cover identical task sets.
Trials and completion.
Most models were evaluated three or more times on each task. We count a model as completing a task if its average score across attempts reaches 0.5 on pass/fail benchmarks or 0.8 on rubric-graded benchmarks (CorporateBench, Redline Bench and HealthBench Professional). Errored attempts count as zero. On pass/fail benchmarks, this means at least half the attempts passed; completion does not mean every attempt succeeded. By this definition, at least one model completed 908 tasks (72.1%), and no model completed 351 (27.9%).
Cost.
We measure each model’s inference cost per attempt using
Fireworks list prices
for models served on Fireworks and the provider’s API prices otherwise. Judge and user-simulator tokens are excluded. HealthBench Professional did not record per-attempt token counts for most models, so each model’s total run cost is divided evenly across its attempts. For each task, the lowest-cost model is the model that completed it with the lowest mean inference cost per attempt. Seven tasks were completed only by models without recorded cost, so these comparisons cover 901 tasks. Latency was not measured.
Spending breakdown.
We sum each model’s recorded inference costs and group spending into three categories: tasks where the model’s average score fell below the completion threshold; tasks it completed that a lower-cost model also completed; and tasks it completed that no lower-cost model completed. We also identify tasks where another model completed the task at no more than one-tenth of its mean cost per attempt. These comparisons identify alternatives after observing all results; they do not represent savings achieved by a deployed model-selection system.
Task difficulty.
We measure difficulty by the share of models evaluated on a benchmark that completed each task. Tasks completed by fewer models are treated as harder. The hardest group comprises tasks completed by at least one model but no more than 20% of evaluated models. Tasks that no model completed are reported separately. The cost comparison groups tasks by this completion share and reports Astra’s median cost per attempt relative to the lowest-cost model that completed the same task, considering only tasks Astra completed.
Illustrative workloads.
We grouped benchmark tasks into four workloads:
Clinical:
HealthBench Professional, divided into clinical consultations (236 tasks), clinical writing (142) and medical research questions (147).
Finance:
Big Finance Benchmark (139 tasks) and τ³-Banking (97).
Legal:
CorporateBench, divided into questions over company records (48 tasks), questions over emails and documents (48), and knowledge-base reconstruction and topic classification (32), plus Redline Bench (140).
Software:
DeepSWE v1.1 (113 tasks), ViBench 2.0 (17), and Legacy-Bench, divided into COBOL (46) and other languages (54).
Model-selection simulations.
For each workload, we compared using GPT-6 Astra throughout, selecting one model for the whole workload, and selecting a model separately for each task type.
In each of 400 repetitions, we randomly split each task type into two halves. Using the first half, we identified the model that completed the most tasks, then selected the lowest-cost model that completed at least 95% as many. We evaluated that choice only on the remaining half. For the whole-workload approach, we applied the same selection rule across the workload’s selection tasks, considering only models evaluated on every task type in that workload.
Candidate models needed recorded costs on at least 95% of the benchmark’s tasks. Missing per-task costs were filled using the model’s mean cost on that benchmark. Results from the evaluation half were scaled to each task type’s full task count, summed across the workload and averaged across repetitions. Cost reductions are relative to Astra on the same tasks.
Task types generally contain at least 30 tasks because smaller samples made model selection unreliable. Big Finance Benchmark’s six skill categories, containing 18 to 37 tasks each, were therefore treated as one task type. ViBench 2.0, with 17 tasks, is the exception.
Scope and limitations.
The simulations replay recorded results and select models by workload or task type. They do not evaluate per-request routing or any production router, including Fireworks Nexus, and do not predict savings for a specific deployment. Tasks are weighted equally within each workload, so the workload mix reflects benchmark task counts rather than measured usage at real teams. Reported costs cover model inference; they do not include the cost of running the model-selection pilot or implementing the resulting system.
