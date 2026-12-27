---
title: "Managers, here's why you should still hire human engineers"
url: "https://seangoedecke.com/managers-heres-why-you-should-still-hire-human-engineers/"
fetched_at: 2026-12-27T10:00:39.155983+00:00
source: "seangoedecke.com"
tags: [blog, raw]
---

# Managers, here's why you should still hire human engineers

Source: https://seangoedecke.com/managers-heres-why-you-should-still-hire-human-engineers/

As a manager in a tech company, you must be wondering if it’s time yet. Can you roll out the software factories and get rid of all your expensive software engineers? As an engineer myself, I admit that I’m biased
1
, but the answer is no. It is not yet time to replace human engineers with LLMs.
LLMs just aren’t good enough
. This is a bit surprising — in a world where LLMs can prove the Riemann Hypothesis, why can’t they replace a senior software engineer? — but it’s true. You aren’t in a position to see this first-hand, but I promise you that your engineers are still adding a lot of value: catching obvious architectural mistakes,
realigning
the models with your company’s direction, and in general steering the models hard toward success.
LLMs reward expertise
. In software engineering, LLMs reward expertise at software engineering. Claude Opus 5.6 in the hands of a very competent engineer is a totally different beast to that same model in the hands of a non-technical person.
As a concrete example, even very capable LLMs cannot be trusted to come up with new ideas. You can try this yourself in a domain you’re expert in: for instance, ask a strong model what new features you should build for the product. If it works anything like it does when I ask it about engineering, you will get a mix of obvious ideas and bad ideas. The model will love some of those bad ideas and will resist being pushed away from them. Imagine what would happen if someone who couldn’t identify the bad ideas was just letting the model rip.
LLMs are
really weird
. They do
strange things
that humans would never do. This isn’t currently a problem in practice, because LLMs currently have a lot of human engineers driving them around and going “wait, why did you do that ridiculous thing?” every few hours. But if you take the humans out of the loop, those strange things will persist and magnify
2
over time.
Nobody knows whether LLMs can effectively maintain software over years
. Can a vibecoded product match the lifespan of something like Google Chrome or JIRA? Maybe! Or maybe in five years it all gets too tangled up to work with effectively. Will models become smart enough that the entire product can simply be rewritten (including migrating all the existing data to the new system)? Maybe! Or maybe that simply won’t work, and you’ll be stuck with a system that can’t be maintained at all. However, teams of human engineers can definitely maintain a fabulously profitable software product over years or decades. Every current fabulously profitable software product is in this category. Replacing those teams with LLMs
might
work, but it’s a big risk
3
.
I appreciate that most of this boils down to “just trust me”. I know all of this because I spend my workday struggling to keep coding agents (both mine and others’ agents!) on the right path. The ways in which they’re deficient are painfully clear to me. If your primary exposure to agents is messing around with demos, your experience will be very different
4
. But demos are not a good yardstick for “real” engineering, for a few reasons:
Even flashy demos like “rewriting ffmpeg to be faster” have no persistent data, so mistakes are trivial to fix
Demos obviously have no customers (and thus no conflicting demands, no “urgent” fire drills, etc)
Demos do not need to comply with regulations or laws
5
Demos don’t have to be maintained over time
If you don’t trust me, trust the companies that are the most AI-pilled: the big labs themselves. They know all of this already. Despite having access to models months ahead
6
of the public, and using truly massive
agentic swarms
for their work, both
Anthropic
and
OpenAI
are still aggressively hiring human engineers. We are not yet in the age where LLMs can cleanly replace us. Instead, we are in the
centaur age
, where human-LLM pairings are far more effective than either by themselves. Hire accordingly.
Here's a preview of a related post that shares tags with this one.
