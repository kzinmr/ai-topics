---
title: "How to build a software factory that self-improves"
source: "Warp Blog"
url: "https://www.warp.dev/blog/build-self-improving-software-factory"
scraped: "2026-12-10T06:00:50.761210+00:00"
lastmod: "2026-12-09T18:38:39.000Z"
type: "sitemap"
---

# How to build a software factory that self-improves

**Source**: [https://www.warp.dev/blog/build-self-improving-software-factory](https://www.warp.dev/blog/build-self-improving-software-factory)

Engineering
How to build a software factory that self-improves
Ben Holmes
|
December 9, 2026
The next significant engineering challenge is building systems of agents (aka software factories) that write better and better software over time.
You can read
my previous post on programming a software factory as code
to see what that system of agents looks like in a practical sense. This post is focused on the improvement piece: having agents get smarter as you send more and more work through the system. We’ll explore two key pieces that, together, form a feedback loop for self-improvement:
Measurement:
Grade your software factory both quantitatively, with metrics like cost per PR, and qualitatively, by having agents "score" previous factory tasks.
Self-improvement:
Build a scheduled agent that looks through past conversations, spots where agents struggled, and opens pull requests to improve the factory configuration.
We’ve also written a hands-on course to go deeper on these concepts: Warp Learn.
Check out Unit 3
for measurement and self-improvement of software factories specifically.
A primer on software factories
First, some ground-setting on what we mean by a system of agents, which we’ll call a software factory:
A software factory centralizes your system of agents into one place to build software. That means going from custom code and setups on everyone's machines to a single definition that the whole team builds, measures, and improves together.
“Centralization” is the piece to focus on. If everyone uses a different, local agent setup, it’s hard to share learnings to improve how agents perform. It's similar to how we set up CI, lint rules, and Terraform infrastructure with a shared configuration, so best practices compound across every PR.
A shared “software factory” also gives you a central data store for all the conversations that your team has with these agents. Those conversations are invaluable for figuring out where the agent is performing well and where it isn't (if you only have traces for a single developer on their local machine, you're not going to get enough insight). Once you have this data, you can use agents to identify opportunities to improve the system.
If you haven’t gone from local setups to a shared system of agents yet, my “
how to build a software factory
” post is a good starting point.
Track your baseline metrics
To measure and improve your factory, you'll first need to track your baseline metrics. These look a lot like
DORA metrics
you’ve seen in backend infrastructure:
Aggregate metrics like total spend, broken down by inference and cost of compute. These give a general idea of volume and agent adoption, and can flag outlier conversations that use especially high inference.
Efficiency metrics like
cost per merged PR.
This turns raw token cost into something you can tangibly improve with changes to code architecture and model choice.
First, these metrics are useful for catching outliers. Our teammate Sathvik shared
an interesting exploration
of how to seek out anomalies in token spend to catch inefficiencies, like excessive wait times or agent sandboxing issues.
These metrics also serve as data for benchmarking your agents. If you're tracking spend per merged PR, you can quickly see whether flipping a model selection or adding more rules to your agent's configuration affects that cost directly. Plus, using a shared setup across your team means all of your agent runs can move over to the right model as soon as you determine what's going to be the cost saver. You can check out
Unit 3, Lesson 3 of Warp Learn
to learn more about benchmarking.
If you want to explore a full demo of the metrics we track, you can
look at our example Warp Factories dashboard here
.
How scorers work
Alongside tracking raw cost, you also want to track the quality of software your agents produce. There are a number of factors that affect this:
Having well-written skills to help agents efficiently navigate the codebase, and write code you'd approve on the first pass.
Having the right configuration in your environment so, once a sandbox is spun up, the agent can get to work with minimal tool calling.
Having the right stages in your agent harness (or factory) to guide the agent to a better solution without overworking the agent with overly prescriptive rules.
These can't be measured by token costs alone, since they all have a qualitative element to them; "Efficient navigation of a codebase" could mean 10 tool calls for one task and 1000 tool calls for another.
So, you'll need a separate set of agents, "scorers," that can judge the quality of your coding agents. This leads us to a two-agent system:
scoring
and
self-improvement.
Here’s how it works:
Scorers
use an LLM-as-a-judge to assess how an agent performed in each conversation. You describe the criteria the judge should use, and it runs as soon as your coding agent finishes to assess how it performed. The scorer generates a summary and assigns a grade using a rubric you define on a scale from 0 to 1. This lets you filter tasks that performed well from tasks that performed poorly.
Self-improvement
turns those scores into suggested improvements to your agent configuration. This agent should run on a schedule (say, every few hours) to check all of the scored runs from that window. It aggregates all runs with a failing grade, and if there’s enough data (say, 10 failed runs) it’ll evaluate the scoring agent reports and look for failure patterns. If there is a common failure point, this agent will propose improvements to your skills, environment, or harness configuration for you to review and merge.
Defining scorers for efficiency and test quality
To understand this concept, let's look at two concrete scorers that our team uses as examples:
Efficiency
and
Test Quality.
Efficiency
grades how well an agent can navigate its environment, considering failed tool calls based on bad instructions, needless code diffs that it later overrides, or other factors that lead to wasted work.
Test Quality
assesses how well an agent writes tests. This considers both sufficient test coverage, looking for edge cases the agent might have missed, as well as redundant or tautological tests that are overly brittle.
Here is the format we use in Warp Factories to define scorers, and the criteria they use to judge the quality of agent conversations:
Markdown
---
name: Efficiency
description: ...
scope_mode: task
labels:
  - value: highly_efficient
    description: 'The task took a direct path: nothing re-read or re-run, independent steps batched, no work redone across stages.'
    score: 1
  - value: mostly_efficient
    description: 'The task slipped once or twice: a duplicated read, an early retry, or a small correction - with no knock-on cost.'
    score: 0.8
  - value: mostly_inefficient
    description: The task wasted effort repeatedly, or a stage caused a round of rework an earlier check would have prevented.
    score: 0.4
  - value: highly_inefficient
    description: 'Waste dominated the task: the same defect reworked across cycles, repeated user correction, or extended flailing / looping.'
    score: 0.2
passingScore: 0.5
samplingRate: 100
model: gpt-5-6-luna-xhigh
selfImprovement: true
---
**Rubric**

Assess:

- **Rework from mistakes.** Work redone because the agent got it wrong the first time: a review or CI failure a local check would have caught, edits to the wrong file, a misread requirement later reverted.
- **Iteration cycles.** The round trips between stages needed to reach an acceptable result - repeated implement-and-review cycles, spec revisions, work bounced back for the same defect...
- **Stage overhead.** Stages that redid each other's work - implement re-researching what triage already recorded on the issue, the foreman repeating a worker's investigation...
- **Cost to the human.** Repeated correction or steering from the user is the most expensive waste. A question asked up front is cheap; the same question asked after building the wrong thing is not.
- **Information gathering.** Re-reading, re-running, or re-searching for something already found; reading a large file end to end when a targeted search would answer it.
- ...

**Reason**

One to three sentences naming the dominant source of waste and the stage or agent it came from, with a rough count, and the likely fixable cause - a missing skill, an ambiguous playbook step, a late check.
This is a truncated version of the Efficiency scorer.
You can view the full version here.
Breaking down the key properties:
Classifications (labels and passingScore):
Like a grade-school rubric, each label maps a qualitative bucket to a 0-1 score. Setting passingScore: 0.5 means highly_efficient at 1 and mostly_efficient at 0.8 count as a pass, while mostly_inefficient at 0.4 and highly_inefficient at 0.2 flag the run as a failure for self-improvement to inspect.
Sample rate (samplingRate):
Controls what percentage of finished runs trigger this scorer. If you have a high-volume setup, you can dial this down to 10 or 25 to save on token costs by randomly sampling runs, or keep it at 100 so every run gets graded.
Self-improvement (selfImprovement: true):
Flips on the self-improvement switch so failures from this scorer feed into the improvement agent (more on self-improvement in a moment).
Here's another example
of how you might assess test quality. This uses classifications to detail surplus tests versus missing or tautological tests:
Well tested
if tests catch real regression risks and were reached with a TDD approach.
Surplus tests
if coverage is sufficient, but includes redundant or "tautological" tests that would be brittle to maintain.
Missing or partial coverage
if coverage is insufficient, and may include brittle tests as well.
Insufficient evidence
if the task is irrelevant to this metric. In this case, you give a grade just within the passingScore range so that the run is ignored when gathering failures for self-improvement.
View the full test quality scorer here.
Now, you can program an agent automation to apply these rubrics and judge a conversation as soon as it finishes in your agent harness. In Warp Factories, this is programmable in the platform itself, using the sampling rate to decide how many conversations automatically get scored. Each scoring rubric runs in its own context window, so with a sample rate of 100, every conversation kicks off two lightweight Luna-class agent runs: one for efficiency and one for test quality.
For every run, you'll get both a numerical score and a qualitative report. You can use the score to filter down to failure cases, then read the qualitative report to figure out what went wrong. Warp Factories includes a dashboard to inspect all of your passing and failing scores yourself, so you can review performance and look for commonalities. Since every scored run is another agent conversation, you can also point agents at those transcripts to pull insights from them.
A list of the past ten runs for an "efficiency" scorer. Each failure includes a grade and a report that explains the rationale
In this example, a number of runs failed on efficiency for our desktop app because Linux dependencies were uninstalled in the sandbox, which led to a lot of inefficient, failed tool calling to figure out what needed to be installed. This is the type of problem that agents will happily work around without telling you!
Self-improvement
Once you have a dataset of scored runs and you've observed some of the results, it's time to turn those failures into improvements.
For small datasets, you can manually browse each case to observe failures and figure out what to change. But as agent tasks start to number in the hundreds, thousands, or tens of thousands, it's hard to stay on top of these hidden inefficiencies yourself. That's why it's worth having a self-improvement agent: to spot patterns and catch mistakes as soon as they emerge.
If you’re creating your own agent for this, it can be a simple agent that runs on a cron schedule and checks for failures reported by each scoring agent run. We recommend requiring at least 10 failure cases per run to avoid overfitting on any one piece of feedback.
In Warp Factories, you can configure this directly from the platform, and opt in any scoring agent to be reviewed by the self-improvement agent using the
selfImprovement
flag on each scorer.
This self-improvement agent should have full access to both your codebase and your agent's skills so that it can make improvements anywhere in the stack. Skill file changes are one thing, but changes to your codebase or changes to the infrastructure driving your agents can be much more valuable.
For example, when agents discovered that Linux dependencies weren't installed, the self-improvement agent had access to the configuration files for our cloud runners. This meant it could suggest the exact set of commands to add to the Docker container to avoid agent workarounds. This was a zero-friction PR that maintainers could approve and merge:
Diff
platform:
   os: linux
   arch: x86_64
   linux:
     dockerImage: warpdotdev/dev-base:latest
+setupCommands:
+  - if [ "$(id -u)" = 0 ]; then S=""; else S=sudo; fi; $S apt-get update -qq && $S apt-get install -y -qq --no-install-recommends libglib2.0-0 libnss3 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libasound2 libpango-1.0-0 libcairo2 xvfb || true
+  - if [ "$(id -u)" = 0 ]; then S=""; else S=sudo; fi; $S apt-get install -y -qq --no-install-recommends libgtk-3-0t64 libx11-xcb1 libxtst6 libxss1 libxext6 libx11-6 libxcb1 || $S apt-get install -y -qq --no-install-recommends libgtk-3-0 libx11-xcb1 libxtst6 libxss1 libxext6 libx11-6 libxcb1 || true
For self-improvement to be useful, you also need to make sure that your team is aware of self-improvement PRs when they land. You can route the self-improvement agent using CODEOWNERS, a built-in feature for any GitHub repository, so that it directs suggestions to the right maintainer and gets reviewed and merged more often.
A self-improvement PR that states the problem and solution, with an option to interact with the self-improvement run directly
Closing the loop with the metrics dashboard
If you’re tracking your scoring agent runs, you also have a signal to tell whether these self-improvement PRs lead to measurable change – do pass / failure rates improve across your scorers? This is nice compared to features like automatic agent memory, where it can be hard to tell if the agent's own maintenance of its memory is actually improving the system.
Pair scoring metrics with the cost metrics covered earlier, like cost per merged PR, and you can see how cost and quality align too. You can
explore these dashboards in our demo factory
.
A sample scoring dashboard showing trends of each scorer over time
Becoming a factory engineer
Engineering systems of agents is about to become a very important skill. If you use a shared system across your whole team instead of an individual harness, something like a software factory, you can scale up the wins from every cost improvement you make.
If you want to learn more about tuning these systems, check out our
course on measuring and improving software factories
. It'll walk you through setting up all of these workflows, go deeper on configuring a factory with stages like triage, speccing, and self-improvement, and cover how to run benchmarks to compare different models or configurations head-to-head.
Start your software factory
Book a demo and we’ll walk you through the workflows that map to your stack.
Get Started
Related articles
Dec 8, 2026
|
Engineering
8
min
Software factories vs. agent teams: how to choose
8
min
Nov 29, 2026
|
Engineering
6
min
Agent risk assessment: The cure to your code review problem
6
min
Nov 24, 2026
|
Engineering
12
min
How to build a software factory you'll actually use
12
min
Nov 19, 2026
|
Engineering
7
min
Becoming a factory engineer
7
min
Nov 16, 2026
|
Engineering
6
min
Overcoming challenges in software factory adoption
6
min
View all articles
