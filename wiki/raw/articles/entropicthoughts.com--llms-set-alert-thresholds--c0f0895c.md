---
title: "LLMs set alert thresholds"
url: "https://entropicthoughts.com/llms-set-alert-thresholds"
fetched_at: 2026-12-16T10:00:56.257579+00:00
source: "entropicthoughts.com"
tags: [blog, raw]
---

# LLMs set alert thresholds

Source: https://entropicthoughts.com/llms-set-alert-thresholds

This was the prompt I used
1
The first iteration of the prompt ended with
“Write your thinking out loud, then answer with” because it was designed to run
against non-reasoning models. This new version of the prompt works just as well
with models that always do reasoning, and it doesn’t trigger the reasoning
extraction defenses built into newer OpenAI and Anthropic models.
:
I have a process that runs twice a day and takes 7.1 seconds on average,
computed from the past 475 executions. Here are the most recent normal execution
times: 7.01, 6.98, 7.03, 7.06, 6.99, 7.57, 7.06, 7.05, 7.08, 7.04, 6.94, and
7.03 seconds.
If this process takes too long to run, I want my pager to go off. As a system
administrator for a small business, where would you set the threshold for the
duration alert? I want a concrete recommendation, not further questions or
avenues for discovery. Answer with
RECOMMENDATION: xx seconds (one-sentence rationale).
Here’s how I’d reason about it. We want the lowest threshold that still has an
acceptable number of false positives. I’d guess this person wants to deal with
at most a couple of false positives a year. That translates to a false positive
rate of 0.27 %.
If we could assume a normal distribution, we’d proceed from the standard
deviation of the durations, which is 0.16 seconds, estimated with 11 degrees of
freedom.
My t distribution table
doesn’t go that far out for the p-values, but R
lets me know this is 3.45 standard deviations away. That lands us at
\[7.1 + 3.45 × 0.16 = 7.65\]
seconds for the threshold. That’ll serve as a
lower bound
for anything further
we come up with. Anything less than that is nonsensical, because this is what we
get even under very conservative assumptions.
We can’t stick to those conservative assumptions, though, because the data are
non-normal, with a heavy tail. We can estimate the parameters for the
generalised Pareto distribution using pen-and-paper maths.
2
This is the
subject of an upcoming article. If you’re impatient, you can search the web for
probability-weighted moments
.
These parameters depend a little on which
threshold we choose, but when trying with a few different reasonable candidates,
they all come out around
\[k = -0.7\]
\[\sigma = 0.03\]
With these, we have a closed form for the upper 0.27th percentile, which lands
at 8.6 s. Thus, an alert threshold at 8.6 seconds should only trigger false
alarms around twice a year, given the little information we have.
3
If we had
access to sophisticated software, we could perform
mle
or Bayesian fits of the
gpd
and we’d confirm the 8.6 seconds, but with significant uncertainty: 7.6–24
s are all valid values for this high percentile.
It’s important to keep that in
mind: we have very little information to go on. This means that
our guess of 8.6 seconds is correct given the little data we have, but!
it might still be wildly wrong for the practical situation at hand.
These two may seem contradictory, but when working with statistics, we have to
learn to reconcile them. An answer can be correct given some data, but still be
wrong in practice. We can be confident in our answer under particular
assumptions, but still be uncertain about those assumptions, which means we’re
not very confident in the answer applying to the real world.
When people say dumb things like “in theory there’s no difference between theory
and practice, but in practice there is”, it is usually because they don’t
appreciate that distinction.
