---
title: "How to eval your coding agents"
source: "Warp Blog"
url: "https://www.warp.dev/blog/how-to-eval-your-coding-agents"
scraped: "2026-12-19T06:00:48.996595+00:00"
lastmod: "2026-12-18T14:14:29.000Z"
type: "sitemap"
---

# How to eval your coding agents

**Source**: [https://www.warp.dev/blog/how-to-eval-your-coding-agents](https://www.warp.dev/blog/how-to-eval-your-coding-agents)

Engineering
How to eval your coding agents
Ben Holmes
|
December 17, 2026
Alright, it’s time to get serious about evals.
We’re at a transition point in software engineering: the move from interactive prompting to full automation. We’re trusting agents with longer tasks, triggering them on schedules, and even
letting agents auto-merge their own work
. This means engineers are no longer in the loop for every agent session, and are now managing agents at a systems level.
But if you’re planning to give up your “agent babysitter” badge and let them run free, you can’t keep running your agents off of vibes. You need to test them.
So let’s talk about what it means to eval agents effectively:
Building up a sample eval set from past agent conversations to measure how well agents navigate your own codebases
Choosing the right targets to eval so you can find areas to improve
Exploring some early successes we’ve found on the Warp team tuning our own agent configuration – from code review and risk assessment to agentic researching and spec writing – based on real eval results
For a step-by-step walkthrough you can run yourself, you can also follow along in our
Warp Learn course lessons on benchmarking
.
Building your eval suite
Let’s start by defining an eval. It’s a real task you hand an agent, run in a controlled environment, and grade against clear criteria. That grading usually combines static checks (builds, linters, tests) with an LLM-as-a-judge to score the output quality.
Since the goal is to improve the quality of
your
coding agents, these evals should be the closest representation of your team’s real-world workloads possible. That often means sampling from work agents have done in the past on your team’s own codebases.
Multi-step process for sourcing sample tasks to convert into evals
The simplest inspiration for evals is your team's merged pull requests. These capture outputs that meet your team’s quality bar, and should have an issue attached to understand the goal.
Claude’s /eval-builder
is a nice place to start.
That said, relying on pull requests alone comes with two limitations:
Single-repository scope:
Pull requests are tied to a single repository, so this won’t eval how an agent handles a prompt that spans multiple PRs across repositories.
Missing prompt and steering nuance:
A merged PR shows the final diff, but misses the initial user prompt and the mid-conversation steers that led to the outcome.
To address this, you can reference completed agent traces that
led
to the PR
as well. You can pull conversation transcripts from local
.claude
or
.codex
folders on your machine to start, and as you scale up, build a shared set of conversations across your
entire
team.
To make sharing this conversation data simpler, the Warp team has moved a majority of agent workloads to shared cloud runners so all conversations are tracked in one place to build and refine eval sets.
More on that here
if you’ve been exploring such a migration.
Once you have a base dataset, the next step is sampling the right tasks. We've built up a
candidate-mining skill
that we continue to refine for this, which you can adapt to your own codebase.
For coding tasks, our approach has an LLM scan merged PRs (tagging which ones were agent-authored) to assemble a candidate pool for an engineer to review and filter down. To keep coverage balanced, the agent organizes candidates across focus areas (such as frontend changes, backend changes, and data migrations) and difficulty ratings (easy, medium, or hard). We also weigh tasks that were human-driven as especially hard.
An engineer trims this suite down to 10–20 representative tasks, and we pull the full agent transcripts for those selected runs to draft the eval prompt and LLM-as-a-judge grading rubric.
Turning agent tasks into evals
It’s time to turn these tasks into evals. Each eval comes down to three pieces:
The initial agent prompt
used to kick off the task
A pinned codebase state
capturing the exact commit the agent should start from
Correctness criteria
that an LLM-as-a-judge uses to grade whether the agent performed well
1. Setting the initial prompt
Pulling from the full conversation transcript lets you reconstruct what the original task actually was, either using the first user prompt, or crafting a larger prompt that captures all of the manual steers that occurred throughout a conversation. You can use an agent to create these initial drafts.
For our examples, we’ll suggest using single-shot prompts to kick off an eval, and having the agent execute the task end-to-end. You can get fancier by simulating human steers mid-session to mirror a transcript more closely, which our team is actively exploring for collaborative workflows like working with a speccing agent. Though for less nuanced work like research or code review, a single-shot prompt should give sufficient signal.
2. Pinning the codebase state
Once the prompt is defined, you’ll want to control the environment to simulate your codebase just before that task was executed. That means pinning the repository commit prior to when the original agent started working, and instructing the agent to
avoid
fetching later states of the codebase (or adding such
git
calls to a denylist in your harness, if you want more guardrails)
.
This is another reason we recommend sandboxing for each eval, either with local containers or using
cloud runners
. This makes it
easier to standardize setup steps, control which tools are available in the
environment
, and pin exact commits across multiple repositories when a single task spans more than one PR.
3. Setting correctness criteria
Once the agent completes a task, you’ll need to define checks to verify the result. This will be a combination of static checks (builds, linters, and the rest of your CI pipeline) and qualitative checks using an LLM-as-a-judge.
LLM-as-a-judge checks are meant to handle ambiguity. For example, evaluating how well a research agent investigates a topic requires qualitative judgment, and evaluating how well a code review agent performs means reviewing the end PR for bugs that static checks might miss.
That's where you bring in an
LLM-as-a-judge
with a grading rubric. Defining good correctness criteria is more art than science, so to draft these rubrics, it helps to use a high-intelligence model with the original conversation transcript as context. This captures human steers that are worth considering.
Once your eval set and LLM-as-a-judge rubrics are ready, you need an environment to run them. Eval suites can take hours to run (or even overnight), so we suggest running trials in isolated cloud sandboxes where every agent works on its own branch, and where the harness can retry failed runs. We provide a dedicated system for this in Warp Factories through
benchmarking
.
Evaling code review
One natural place to apply these ideas is building and tuning your own code review agent. We've shared before
why we steer away from off-the-shelf review bots
, and evals are the biggest reason: bringing that step in-house lets you test and improve code review directly against your own setup, codebase conventions, and post-merge signals (rollbacks, incidents, and follow-up fixes).
Anthropic’s research on evaling code review
is worth a read on this topic.
With an eval suite defined, you can test both the quality of the code review prompt itself, and the overall architecture of how review runs in your pipeline. That second question is what we chose to eval on our team, looking across three common patterns:
Adversarial review loops:
A separate review agent starts in a clean context window, inspects the diff, and leaves structured comments for the implementation agent. They go back and forth for a few rounds until the feedback is settled.
Self-introspection:
Rather than spinning up a second agent, the implementation agent steps through a dedicated review stage using a skill to evaluate its own diff against the spec and repo guidelines without an extra context window.
Separate refiner agents:
Instead of leaving comments for the implementation agent to address, the implementer hands off to a separate refiner agent that commits fixes directly.
Matt Pocock has pushed this pattern
in his own workflows.
For our experiment, we compared our existing default (independent adversarial review) with self-introspection, sampling 7 “hard” tasks with 2 repetitions.
Then, we plotted the results on a cost vs. correctness graph, where “cost” aggregates inference and compute, and “correctness” averages the grades given by each LLM-as-a-judge assessment.
Walk through
a full eval report, generated by Warp Factory Benchmarks
Here's what stood out in our numbers:
Self-introspection saw comparable correctness by our own assessment.
Adversarial review more than doubled the cost per task.
This was due to the separate context window and multiple rounds of comment passing
.
For our own cost vs. quality tradeoff, it made sense to use self-introspection as our approach, and to let the agent skip review altogether for trivial changes. We may also explore different model selections in follow-ups to see how cost compares.
You may review this outcome and decide adversarial review is worthwhile for the bump in correctness, or that adversarial review deserves more tuning to decrease cost (say, banning nitpicks). You may even run a similar eval suite and find different results on your own setup. This is why owning your code review, and your eval process, can be very valuable to back up your choices with real data.
Eval the rest of your pipeline the same way
Beyond code review, there are many other steps in the agent pipeline that are worth owning and evaluating as well.
These are a few questions we’ve started evaluating in our own agent pipeline:
Upfront specs:
How much does adding a
product and technical spec stage
improve final PR quality and reduce wasted implementation rounds?
Dedicated research agents:
Does it help to move research tasks, like codebase exploration or web search, to a separate subagent running on a lighter-weight model?
Risk assessment and auto-merge:
Can an agent accurately score the
merge risk of its own PR
? This is a vital question as we start to address the code review bottleneck and have agents merge low-risk work.
Like code review, you can investigate any of these with evals and run a controlled comparison against your current setup.
Evaling a research subagent
Let's use the research subagent as another example. We noticed that a sizable amount of token spend came from codebase research. So, we decided to evaluate a research subagent that runs in a separate context window using a cheaper, lighter-weight model.
We sampled past codebase Q&A conversations from our history and ran a head-to-head eval: having our primary agent handle research inline versus delegating research to a subagent running a lightweight model (GPT-5.6 Luna).
Comparison on correctness vs. average cost
Comparison on correctness vs. average time
Here's what stood out to us:
Correctness went up while token cost went down.
Moving exploration into a separate context window on GPT-5.6 Luna beat inline research on both answer quality and overall token spend.
Latency more than doubled.
Average time to get an answer jumped from 2m 30s to 5m 50s, mostly from handoffs and message passing between the primary agent and the research subagent.
Even with better answers at a lower token cost, waiting another three-plus minutes is a real tradeoff when someone is waiting on a reply in chat. Seeing that latency jump in the eval gave us clear next ideas to test, like trying different models (such as Gemini Hydrogen), or making the subagent optional, so the primary agent only reaches for it on harder questions. Depending on whether your own workflows run interactively or in the background, you might weigh that cost-to-latency tradeoff differently.
Treat your agent setup like infrastructure
There’s no single right way to build agents for software development; teams have different tradeoffs to make between cost, performance, and latency, and these all deserve evals to build the best configuration.
And the more evals you build up, the more you can invest in the infrastructure, like cloud sandboxing and shared team conversation storage, to make them easier to write.
To go further, you can check out
the “benchmarking” lessons in our Warp Learn course
for some free, hands-on walkthroughs to build evals from your team’s coding tasks. And if you want to start centralizing where your agents run,
Warp Factories
is worth a look too.
Start your software factory
Book a demo and we’ll walk you through the workflows that map to your stack.
Get Started
Related articles
Dec 16, 2026
|
Engineering
8
min
Package management for factory components
8
min
Dec 9, 2026
|
Engineering
12
min
How to build a software factory that self-improves
12
min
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
View all articles
