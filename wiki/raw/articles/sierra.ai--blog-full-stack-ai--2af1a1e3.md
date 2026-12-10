---
title: "Full-stack AI: Why the whole system matters"
url: "https://sierra.ai/blog/full-stack-ai"
fetched_at: 2026-12-10T10:00:25.265504+00:00
source: "Sierra Blog"
tags: [blog, raw]
---

# Full-stack AI: Why the whole system matters

Source: https://sierra.ai/blog/full-stack-ai

An AI agent can explain a refund policy perfectly and still fail to process the refund, or review hundreds of pages of legal documents and miss the one clause that puts a client at risk.
Sierra, the leading customer experience AI platform, and Harvey, the leading AI platform for legal and professional services, see versions of this problem every day. We’ve found that making AI reliable means improving everything from the models themselves to the layers around them, from the tools they use, to the information they draw on, and how their work is evaluated.
We call this full-stack AI. In a new joint report,
Full-Stack AI: Building and Evaluating Agentic Products
, we brought together research from Harvey and Sierra to explore how these layers work together, and what it takes to build AI that can handle real work.
Three findings stand out: grade the whole assignment, expect expert judgment to be hard to automate, and look for gains in every layer.
Evaluating AI agents
There’s a big difference between an agent that gives an answer that sounds right, and one that actually completes the task. Harvey’s
Legal Agent Bench
(LAB) evaluates AI on realistic legal tasks. It gives an agent an assignment, a set of matter files, and requirements written by legal experts. One task has 57 criteria, and the agent only passes if it meets every one. Agents that went back to the evidence and revised their drafts did better than those that didn’t.
Sierra’s
𝜏-bench (tau-bench)
, one of the foundational benchmarks for evaluating AI agents, applies the same idea to customer interactions. Rather than checking whether an agent gives the right response, τ-bench checks whether the agent actually completes the requested action while following company policy. For example, an agent might tell a customer it has cancelled their flight without ever making the change in the airline’s system. In
𝜏-knowledge
, agents given the exact documents they needed only succeeded on the first try about 40% of the time. Finding the information was only part of the job.
Expert judgment is hard to automate
Evaluating complex work also requires judgment about which qualities matter most. Harvey’s
BigLaw Bench: Arena
collects tens of thousands of expert preference votes each month. Lawyers compare outputs and explain which they prefer and why, helping Harvey identify what to improve in its systems.
Harvey also studied how closely AI judges could reproduce those expert judgments.The AI judges often agreed with lawyers on the winner, but lawyers agreed with their reasoning only about 64% of the time, and some judges gave too little weight to critical factual errors. This is especially important when those evaluations are used to train the next model: if the AI judge rewards the wrong things, the model learns to optimize for them.
Voice has its own version of this challenge. Traditional benchmarks measure how many words a system gets wrong, but missing an “um” is not the same as mishearing a digit in a phone number. Sierra’s
μ-bench
focuses on errors that actually change the meaning of what someone said, and
𝜏-voice
evaluates the full call, including interruptions and turn-taking. To evaluate how natural an agent sounds, Sierra still relies on blind listening tests, because there isn’t a metric that’s good at judging whether a voice sounds right.
Gains come from every layer
When an agent gets something wrong, the model isn’t necessarily the problem. The fix might be in the model, but could also be in the tools around it, or the information it draws on.
In one case, Sierra found that a company’s knowledge base didn’t clearly distinguish between its different brands, so the fix was simply reorganizing that information. Other problems required training new models. Sierra built
Linnaeus and Darwin
to help agents find relevant information using the whole conversation rather than a short query. In production, the models cut search cost and latency by more than 75% while also improving resolution rates.
Harvey has taken a similar approach to improving performance through model training.
Harvey Tenet,
its first model built for legal work, was trained in realistic legal environments graded by expert rubrics. On LAB assignments excluded from training, Harvey Tenet completed almost twice as many as its base model, while keeping inference cost stable.
What full-stack AI means in practice
As AI takes on more complex work, making it reliable means looking beyond the model or a single layer. How an agent is evaluated, the expert judgment behind it, the model, and the system around it all shape the results. For companies deciding where to use AI, the question isn’t which model is best, but whether the whole system can do the job to the standard required.
Read the full report:
Full-Stack AI: Building and Evaluating Agentic Products
