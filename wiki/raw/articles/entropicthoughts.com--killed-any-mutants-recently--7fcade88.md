---
title: "Killed any mutants lately?"
url: "https://entropicthoughts.com/killed-any-mutants-recently"
fetched_at: 2026-12-02T10:00:18.189952+00:00
source: "entropicthoughts.com"
tags: [blog, raw]
---

# Killed any mutants lately?

Source: https://entropicthoughts.com/killed-any-mutants-recently

I think most people agree this is such an obvious way to measure test coverage.
We ask literally the one question that matters:
how many bugs are detected by
our test suite?
This is the same idea as the red phase in the
tdd
mantra of
red–green–refactor
: if we haven’t seen the tests fail for an incorrect
implementation, how can we have any faith in their discriminatory
power?
7
With the data we get out of the mutation test, we can also grade the
effectiveness of individual test cases in our test suite. Maybe some of them
aren’t pulling their weight in killing mutants, and we could remove them without
losing any power. When that allows us to remove expensive and/or slow test
cases, that’s really nice.
Yet! I have never seen mutation testing used in the wild. Not once. I was
introduced to it in university, and I, naïve at the time, assumed everyone used
it. Then I got out into the workforce and realised people in the industry
haven’t even
heard
of it.
At first I thought cost was the reason it’s unpopular. Both generating mutants
(if done by a human), and running the test suite for each of them (if the tests
are expensive and/or slow) can seem prohibitive. But on closer inspection, that
can’t be the reason. With the right interface, it’s very cheap even for a human
to generate a bunch of mutants. And while yes, running the full test suite is
often expensive, mutation testing doesn’t require thousands of mutants to be
useful.
Even if we can only afford to test one mutant per day, that’s
still
giving us
data we wouldn’t have otherwise. Remember, before we test our first mutant, we
have
no
information on how well our test suite actually detects bugs. That
first mutant is the
first time we get any information on the quality of our
test suite!
In terms of value of information, it doesn’t get much better than that.
And once we have tested one mutant, maybe we can upgrade to testing a new mutant
once a day. When we have done that for a while, we can measure the cost of
testing a mutant, pretend there’s a standard cost of not detecting a bug in the
code, and together with our current mutation coverage, we get a specific figure
for how many mutants it is economically defensible to test per day.
There’s really no reason to wait. Start mutation testing today. See where it
takes you.
