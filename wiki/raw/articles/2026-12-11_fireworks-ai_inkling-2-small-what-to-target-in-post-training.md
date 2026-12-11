---
title: "Inkling 2 Small: what to target in post-training"
source: "Fireworks AI Blog"
url: "https://fireworks.ai/blog/inkling-2-small-what-to-target-in-post-training"
scraped: "2026-12-11T06:00:54.437978+00:00"
lastmod: "2026-12-10T16:07:50.000Z"
type: "sitemap"
---

# Inkling 2 Small: what to target in post-training

**Source**: [https://fireworks.ai/blog/inkling-2-small-what-to-target-in-post-training](https://fireworks.ai/blog/inkling-2-small-what-to-target-in-post-training)

Thinking Machines’
Inkling 2 Small
shows strong coding performance and promising capabilities for tool-using agents. Where could targeted training help teams turn those strengths into the quality their workflows require?
Practitioner-built evaluations in the
Specialized Intelligence Index
(SII) offer several concrete starting points:
Learn from successful coding attempts.
Mixed outcomes on the same tasks create an opportunity for reinforcement learning to reward successful solutions and make them more consistent.
Train against specific recurring mistakes.
Patterns in rule application, exception handling, connecting information, and verification can guide training examples and verifiable rewards.
Reason more efficiently to deliver finished work.
Attempts that produced drafts but missed the deadline suggest an opportunity to train the model to reduce unnecessary reasoning.
Inkling 2 Small is
free to train
on Fireworks through January 7.
Explore the findings below for potential training targets.
Capabilities to build on
Coding: broad capability, with room to improve consistency
On
DeepSWE
, which evaluates coding tasks, Inkling ranked second of 19 models by tasks solved within three attempts (pass@3), behind MiniMax M3.1 Flash and ahead of GPT-6 Astra and Claude Opus 5.5. Inkling solved 100 of 113 tasks at least once, though only 50 on all three attempts.
For the 50 tasks with mixed results, Inkling already produced successful solutions. That makes them promising targets for reinforcement learning: generate multiple attempts, score them against the task’s tests, and reward successful solutions to encourage the model to produce them more consistently.
Open in lightbox
Clinical answers: strong performance, with variation across attempts
Inkling ranked fifth of 19 models on OpenAI’s
HealthBench Professional
, which measures the quality of responses to clinical questions. Taking each model’s highest-scoring response to every question, Inkling averaged 77.4 versus GPT-6.1 Sol’s 75.0. Taking the lowest-scoring responses, it averaged 34.1 versus Sol’s 54.2.
Like the coding results, this suggests an opportunity to make demonstrated capability more dependable. A training experiment should check whether it improves weaker responses as well as the average score.
Tool interactions: well-formed calls and accurate reporting
For developers building agents that take actions through tools, Inkling demonstrated two useful strengths: correctly formatted tool calls and accurate reporting of completed actions.
In Sierra’s
τ³-Banking
, which evaluates customer requests under banking policies, it produced no malformed arguments across 31,439 tool calls. None of its 1,455 reports to customers about completed actions contradicted the tool log.
Identifying behaviors to target
To choose what to train, teams need to understand which behaviors led to unsuccessful results. Surge AI’s DAYJOB and sudo L7 evaluations ask models to complete professional assignments, such as
drafting legal motions
,
calculating taxes
, and
upgrading software
. Surge’s analysis identified four recurring failure patterns, each more common in Inkling’s attempts than in Claude Fable 5.2’s.
Open in lightbox
Here’s what those errors looked like in Inkling’s work:
Misapplied a rule or formula.
Inkling taxed 20% of a hosted-software charge instead of the required 80%, then marked its answer “Confident.”
Missed a context-dependent exception.
It kept an inventory write-down after prices recovered, overlooking the interim-reporting exception that called for reversing it.
Failed to connect related information.
It never compared a warrant with the narrower search request behind it, missing a potential legal argument.
Overstated what it had verified.
It ran one test file, then described the results as covering the full suite and the six failures as pre-existing.
These examples give teams specific behaviors to target. For each, teams can create examples of correct behavior for supervised fine-tuning and define checks that reward successful execution during reinforcement learning. For example, a verification check could compare an agent’s claims about testing with the tests it actually ran.
Similar difficulties applying rules appeared in τ³-Banking. Inkling missed a limit on dispute credits in 52 of 130 evaluated cases, approving additional credits without accounting for those it had already approved.
These cases show why an evaluation needs to check the full sequence of decisions, including how earlier actions affect what is allowed later.
Completing work within the time budget
Another potential target is how Inkling balances checking its work with delivering a result before the deadline.
In Epiq’s
CorporateBench
, which evaluates answering questions using company records, one Inkling attempt contained a draft answer after five and a half minutes. It then spent another 17 minutes double-checking its answer to another question and reached the deadline without submitting either. This was a recurring problem: 51 of 55 timed-out attempts submitted no answer, although most already contained drafts.
The same gap appeared in document editing. In Crosby’s
RedlineBench
contract-negotiation tasks, 20 of 420 final contracts contained none of Inkling’s edits. In nine of those cases, it was still testing changes on a working copy when time ran out.
Reducing unnecessary reasoning could leave more time to finish and submit the work. With
Ember-1
, Fireworks Labs used post-training to reduce token use by 40% while preserving Kimi K3’s quality. Fireworks Labs is investigating whether a similar approach can help Inkling complete more work within the time budget without sacrificing quality.
Turning the findings into training experiments
Prioritize a recurring failure by how often it happens and how much correcting it would improve your users’ experience. Once you have a target, pair training examples with a reliable way to check success:
Make coding success more consistent.
Collect tasks from your own workflow where Inkling sometimes succeeds and sometimes fails. Use tests that capture your requirements to score attempts and provide rewards for RL.
Improve rule and exception handling.
Create examples showing how the correct decision changes with context or earlier actions. Use supervised fine-tuning (SFT) to teach those distinctions, then RL with checks that reward completing the task within policy.
Complete more work within the time budget.
Test RL rewards that encourage correct results with fewer reasoning tokens. Then evaluate whether the model delivers more finished work before the deadline while preserving quality.
Compare the trained and original models on held-out tasks from your workflow. Check whether the targeted failures become less frequent across repeated attempts and whether other capabilities are preserved.
Fireworks Labs can work alongside your team to design and run these post-training experiments, define rewards for the behaviors your application requires, and evaluate the results on your own tasks.
To start experimenting,
Inkling 2 Small is free to train on Fireworks through January 7
.
Train Inkling 2 Small for free →
Talk to Fireworks Labs →
Learn
Benchmarks
Training
