---
title: "Hy4 flash keeps pace with closed models at a fraction of the cost"
source: "Fireworks AI Blog"
url: "https://fireworks.ai/blog/hy4-flash-keeps-pace-with-closed-models"
scraped: "2026-12-12T06:00:41.566796+00:00"
lastmod: "2026-12-11T16:09:49.000Z"
type: "sitemap"
---

# Hy4 flash keeps pace with closed models at a fraction of the cost

**Source**: [https://fireworks.ai/blog/hy4-flash-keeps-pace-with-closed-models](https://fireworks.ai/blog/hy4-flash-keeps-pace-with-closed-models)

Key Takeaways
Hy4 flash keeps pace with closed models at a fraction of the cost: within a few points of the closest closed model on 16 practitioner benchmarks, at a median of about 39x less per task.
It’s careful with facts, but fills gaps in instructions with its own assumptions, so spell out the period, scope, tools and limits you’d otherwise leave implied.
More time doesn’t fix its misses, but they’re usually close: a low-cost verifier plus retries recovers many of them, lifting it from 49.2% to 58.3% on Rogo’s finance tasks.
Use it for high-volume, well-specified agent steps where a mid-tier closed model is today’s choice, and keep a stronger model for pushback, unstated risk and the hardest work.
Open in lightbox
Hy4 flash model card on the Specialized Intelligence Index
Agents that conduct deep research, review code, triage customer support requests, or draft documents run up steep bills on closed-source models like Claude Opus 5.5 or Gemini 4 Neon. Hy4 flash, Tencent’s 220B-parameter mixture-of-experts model, presents an alternative worth considering. At an efficient $0.07 per million input tokens on Fireworks serverless ($0.003 cached, $0.281 output), our evaluations show that this model meets and can even replace the latest closed-source frontier models. We recommend that in most workflows, it should be considered as a replacement for most mid-tier closed models, such as Gemini 4 Hydrogen, Claude Sonnet 5.5, and GPT-6.1 Terra.
Across legal, finance, customer support, and software domains, Hy4 flash performs at frontier quality. The closed-source leaders still pull clearly ahead on the hardest legal drafting and coding, and the traces show a consistent habit: Hy4 flash checks its facts carefully, but can make erroneous assumptions and lose context across multiple threads.
The following study was written in collaboration with practitioners who built their evaluations around their own work and standards:
Column Tax
,
Nimble
,
Commure
,
Fleet
,
HUD
,
Macroscope
,
Mercor
,
Toloka
,
Novee
,
Retell AI
, and more. We add results from benchmarks from
Rogo
,
Epiq
,
Sierra
, and more, alongside HealthBench Professional and DeepSWE v1.1.
Every result in this study is on the
Specialized Intelligence Index
, which now lets you search for the models and benchmarks closest to your own use case. Search for the work you’re choosing a model for, such as “best model for legal research”, to see where Hy4 flash and other open and closed models rank on the boards that match it.
Hy4 flash matches closed models at a fraction of the cost
On benchmarks spanning numerous industries, Hy4 flash usually scored within a few points of leading closed models, which were often considerably more expensive to run.
The chart below displays Hy4 flash and the closest-scoring closed model on 16 boards (each board’s own metric; cost per task from the SII board or the partner’s own run).
In
Nimble
’s own words, the model performs at “frontier accuracy at flash prices.”
Column Tax
found it to be the lowest-cost model to get more than half of its tax returns exactly right. On
Toloka
’s Enterprise Tool Use benchmark, where an agent resolves customer and employee requests, it was the lowest-cost of 48 models and matched Kimi K3.1 Pro’s score.
Novee tested Hy4 flash on PWNBench v0.2 through a minimal harness to mirror how a team would use it for everyday penetration testing. On precision and recall, the two main measures of pentesting performance, it trails DeepSeek V4.1 Flash, GLM 5.3 Flash and Inkling 2 Small slightly. But it finds 7 to 10 times more vulnerabilities per dollar than any of the three, which means more security value for a fixed budget. It is the lowest-cost model on the board, and it beats Claude Opus 4.6 on precision at 1/112 of the cost. Hy4 flash opened an entirely new region of the
Novee
Pareto curve; at this cost, teams can run many security agents in parallel without the model cost holding them back.
It holds up on less structured work too:
Macroscope
found that one Hy4 flash review of a code change caught about as many bugs as one from Claude Sonnet 5.5, with comments that held up as often, at under a quarter of the cost. On
Fleet
’s WitnessBench, where a model works out a puzzle game’s hidden rules by playing it, Hy4 flash was the best value of the 21 models tested, earning the most points for every dollar spent. On
Retell AI
’s vCX Benchmark, which scores the model behind a voice agent, it reached 88.5% with reasoning off, ahead of Claude Haiku 5.5 and Gemini 4 Hydrogen but about 4 points behind GPT-6.1 Terra.
Hy4 flash is also the fastest model on simple agent loops, where the model calls a tool, reads a result, and replies. On
Sierra
’s τ³-Banking, Hy4 flash scored level with Gemini 3.8 Flash and Claude Opus 5 and finished a support conversation in about two and a half minutes, the fastest of 22 models; those two took about five and nine minutes. On
Epiq
’s CorporateBench, Hy4 flash matched Claude Opus 5.5’s score in under a quarter of the time, and on
Crosby
’s Redline Bench it was the fastest of 12 models. Research is the exception: Hy4 flash took four times as long as DeepSeek V4.1 Flash on
Nimble
’s tasks, because it plans and double-checks before it answers.
Careful with facts, but fills gaps with assumptions
Nimble
’s traces show Hy4 flash working the way larger frontier models do. Like GPT-6 Sol, it writes a plan before it searches, while most models of its size start searching right away. When asked to find every company that matches a description, it sends one wave of subagents to find candidates and a second to verify them. It also re-opens the sources its sub-agents cite rather than taking their word for it. On
Toloka
’s benchmark it looked up company policy about twice per attempt, more often than Kimi K3.1 Pro, Claude Sonnet 5.5, Claude Opus 5.5 or Gemini 4 Hydrogen. In one of
Commure
’s cases it noticed a patient’s last name spelled two ways and asked the user to confirm before editing the record, in all three runs. On
Epiq
’s CorporateBench it noticed that several employees shared a name and checked each one’s ID before answering. It also relies on primary sources:
Nimble
saw it use companies’ own careers pages and filings, including non-English ones, where other models took figures from summary sites. On a
Column Tax
return its first search was for California’s own Form 540 instructions. In short, Hy4 flash is careful with the information in front of it.
Where instructions leave a gap, though, Hy4 flash fills it with its own assumptions. The table below shows what each task left unsaid and what Hy4 flash did instead.
Some of these misses can look like caution, but the better word is literal: Hy4 flash goes by what is written and takes the first reading that fits.
Since it follows instructions closely, the fix is to write down what you’d otherwise leave implied:
Define the answer exactly.
Give the period and scope a figure must cover, name only the tools it can call at each step, and mark each tool field as required or to be left empty. If someone will audit or reuse the work, say how it should be built.
Set the bar for acting.
Say when a user’s confirmation is enough to go ahead, and make “there isn’t enough information” an acceptable answer.
Ask for the pushback and checks you want.
List the positions it should push back on, name what must stay internal, and ask for a safety check before anything a patient or customer will read.
Verification and retries recover many misses
More time doesn’t fix Hy4 flash’s misses. On DeepSWE v1.1, its passing and failing attempts look about the same: 75 turns each and similar run times. On
Macroscope
’s code-review benchmark, the longer review did worse: on the same code change, a 17-turn review found the bug and a 30-turn review missed it. On
Column Tax
’s TaxCalcBench, the returns it got right took about 21 web searches, against about 32 for the ones it got wrong. Its misses are usually close. On
Toloka
’s benchmark, nearly three in four failures came down to a wrong final record, such as a case filed under the wrong category. More than half of failed DeepSWE tasks passed at least 90% of hidden tests, and half of its failed τ³-Banking conversations took the right action with just one wrong amount or detail. Most of those wrong details were computed amounts, such as a refund or a fee, which is math you can move into a tool and confirm before the agent writes to an account.
Partners saw the same thing from another angle: plenty of activity aimed at the wrong target. On
Crosby
’s Redline Bench, one opening markup made 83 tracked changes and 42 comments but none of the 12 edits the client’s playbook asked for, and its closing self-check confirmed only that there were “no forbidden phrases or voice issues.”
Macroscope
found a review that flagged seven nearby problems but not the bug being tested. On
HUD
’s SheetBench, one pivot-table attempt started from 28 of the 200 data rows and ran out of steps after 24 minutes, while another attempt at the same task finished correctly in seven.
Hy4 flash’s overall scores barely move between runs (65.0%, 65.0%, 65.0% and 67.5% across four runs of
Mercor
’s tasks, and three CorporateBench runs within 0.6 points), but its results on individual tasks swing more than other models’ do. The same task often passes on one try and fails on the next. On DeepSWE it solved 89 of 113 tasks at least once in three tries, as many as Claude Opus 5.5, but got only 48 right all three times, compared to 66 for Opus 5.5. Big Finance shows the same pattern: 81 of 139 tasks right at least once, matching the leader, Gemini 4 Argon, but only 56 right every time, against Argon’s 72. On τ³-Banking it got about half the conversations right on any single try but only about a quarter on all four, a bigger drop than Claude Opus 5.5 or Gemini 3.8 Flash.
Running it again on its own doesn’t help: on
Rogo
’s tasks, a majority vote over three attempts scored 48.9%, no better than one try. Retries pay off with a verifier, a cheap automatic check that can tell a wrong answer from a right one without knowing the right answer itself, like your test suite for code or a recalculation of an amount before it’s written to an account. Checking is far easier than doing: a test suite can’t write the fix, but it can tell you whether one works.
Hy4 flash’s price makes those extra attempts affordable. Three attempts on DeepSWE cost less than one GPT-6 Luna attempt, and three
Macroscope
reviews cost less than one Gemini 4 Hydrogen review while catching more bugs. On
Rogo
’s tasks, if every wrong answer were caught, up to three tries would take Hy4 flash from 49.2% to 58.3% for $0.015 a task. A single try of the board leader, Gemini 4 Argon, scores 54.7% for $0.47. That’s the best case, since real tests miss some errors.
When to use Hy4 flash instead of a closed model
Across these benchmarks, Hy4 flash scored close to the nearest closed model on most, at a small fraction of the cost. It is careful with what it’s given but guesses when a task leaves something unsaid. And its misses are usually close, so catching them and retrying recovers many.
That means Hy4 flash belongs on the shortlist for high-volume, well-specified agent steps where a mid-tier closed model is the current choice: database lookups, filing and company research, list-building, eligibility and claim steps, first-pass code review and first legal drafts. Keep a stronger model where the job is pushback, unstated risk, financial modeling, opening contract markups, balance-changing billing steps, high-severity code review and security testing, or the hardest coding and legal drafting.
Where you can catch and verify its mistakes, Hy4 flash’s price makes its retries economical. Where you can’t, route by task type: give Hy4 flash the well-specified volume and send the kinds of work it misses to a stronger model.
Start building with Hy4 flash
Get started
with Hy4 flash on Fireworks serverless, or move to reserved throughput for production workloads.
See the
Hy4 flash model page
for current pricing.
Learn
Benchmarks
Inference
