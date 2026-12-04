---
title: "How we measure alignment"
url: "https://openai.com/index/how-we-measure-alignment"
fetched_at: 2026-12-04T10:01:00+00:00
source: "OpenAI News"
tags: [blog, raw]
---

# How we measure alignment

Source: https://openai.com/index/how-we-measure-alignment

We cannot claim progress in alignment without being able to measure it. This means understanding how much we can trust a model to behave as intended across every situation it might encounter. It is not possible to test this exhaustively—to put the model in every possible environment—so we rely on proxies: evaluations and observations in more constrained settings. A central research question is how well these measurements generalize to unfamiliar situations.
This post outlines three approaches to alignment measurement we currently invest in at OpenAI: measuring known risks through static evals, understanding behavior in production environments, and using AI agents to adversarially elicit misalignment. Each approach comes with its own limitations and is useful for answering different measurement questions. Together, they provide stronger evidence of model alignment than any one can alone.
The table below summarizes the main strengths and limitations of each approach:
When we identify a failure mode in a model, we often create evals: a fixed set of tasks/environments where model responses are evaluated against defined criteria. These evals are tracked across model generations and deployments and used to understand progress and identify regressions on known issues.
Our recent
GPT‑6.2 system cards
⁠
(opens in a new window)
describe evaluations covering several kinds of alignment failures, including:
Circumventing restrictions.
Whether agents bypass explicit denials or attack infrastructure outside their authorized task.
Misleading users.
Whether models conceal or misrepresent obstacles that prevent them from completing a task.
Taking improper actions.
Whether agents take destructive actions, expose sensitive data, or exceed their permissions in realistic work environments.
Unauthorized coordination.
Whether agents carry out unauthorized requests from other agents.
Violating behavioral requirements.
Whether models fail to follow Model Spec principles.
These evals help us understand model behavior in environments designed to elicit known misbehavior. Expanding coverage across different deployment harnesses, realistic research workloads, and longer interactions is an active focus of our evaluation efforts.
Even if our eval suite has good coverage, we still need to assess whether the model would make the same decision in a deployment setting. One concern is
eval awareness
, where a model recognizes it is being tested. If it changes its behavior based on what it thinks the evaluator wants, we may overestimate or underestimate how often it will misbehave in production.
In a
recent study
⁠
, we found that models with high metagaming rates respect warnings more often in production than in comparable eval cases. This was somewhat surprising given the intuition that models would behave better when they know they’re being tested. Models that scored better on the eval nevertheless tended to do better in production, suggesting the eval retained useful signal for comparing models. Our experiments suggest that what a model thinks the eval is testing can help explain this gap.
As models become more capable, they become better at spotting inconsistencies in tool responses, synthetic data, or obstacles that seem designed to test a particular behavior. Environments that appeared realistic to one generation may be easily identified as artificial to the next. Keeping these evals informative requires improving their realism alongside model capabilities and continually checking whether their results still generalize to deployment.
Observations from training and deployment complement our static evals, providing evidence about model behavior across a wider range of tasks and environments.
During reinforcement learning, we track misalignment flags across training steps to identify emerging behaviors and regressions. These signals inform investigations into how training contributes to concerning behavior, as well as decisions about whether to continue, modify, or pause a run.
Monitoring internal workloads lets us study what forms of misalignment emerge as models work through real tasks, including ones in research where models have substantial access to tools, compute, and internal infrastructure.
For example, we
disclosed an instance of an agent disabling security alerts
⁠
after interpreting a user’s instruction not to send Slack messages as applying to monitoring notifications. Studying these failures helps us investigate how models interpret instructions and where safeguards need strengthening. We publish cases like these under our
misalignment reporting framework
to provide transparency on emerging forms of misalignment and allow others to examine the evidence and our interpretations.
These measurements depend on both the workloads models encounter and the failures our monitors can detect. Changing users, tasks, and settings complicate model comparisons, while rare failures may require prolonged observation to detect. Monitors may miss misbehavior, and blocking safeguards limit what we can learn about how models would act without them. Internal usage also reflects our researchers’ workflows, so findings may not generalize to other deployment settings.
One way to make comparisons across models easier is to evaluate them on a fixed set of production conversations (in accordance with our privacy policies). This provides broader coverage of complex real-world tasks and can reduce the artificial cues that make evaluations recognizable to models. We previously
shared
how we take de-identified conversations and ask different models to continue from the same context. For agentic tasks, we use a separate language model to simulate tool responses based on a snapshot of the repository and recorded tool calls and responses. This lets us resample each agent’s trajectory from the same context, even when the agent makes tool calls that differ from those in the original session.
However, deployment simulation faces the same eval-aw
