---
title: "Unmodified 748B DeepSeek-V4.1-Flash on one RTX 4090"
url: "https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090"
fetched_at: 2026-12-07T11:05:00+00:00
source: "axel-labs.com"
tags: [local-llm, inference, deepseek, self-hosted-inference]
---

# Unmodified 748B DeepSeek-V4.1-Flash on one RTX 4090

Source: https://axel-labs.com/research/deepseek-v4-1-flash-on-one-rtx-4090

Unmodified 748B DeepSeek-V4.1-Flash on one RTX 4090 · Axel Labs Skip to content Menu Axel (opens in a new tab) Mynd Organizations Vision Research About Investors Contact Research December 3, 2026

Unmodified 748B DeepSeek-V4.1-Flash on one RTX 4090

We’re building toward a machine people can own that runs Axel (opens in a new tab) privately. For this first public demo of the Axel Engine, we started with one question. How fast could a single machine serve DeepSeek’s 748B model at its original precision when most of the weights had to live in system RAM?

We ran the full 748-billion-parameter DeepSeek-V4.1-Flash model on one machine with a single active 24 GB RTX 4090 and one AMD EPYC 9534 CPU socket. The official release is 510.3 GB, so host memory is a substantial part of this result. The Axel Engine used 468.1 GiB of resident host RAM while serving the original FP8 + MXFP4 weights at their release precision.

For the recorded run, we asked DeepSeek to draw an animated SVG of a pelican riding a bicycle with an RTX 4090 strapped to its back. It generated 6,862 output tokens in 91.61 seconds, averaging 78.76 tokens per second during decode and 74.91 tokens per second end to end, including the 4.50-second wait for the first token.

The client received one token in the first delivery. The remaining 6,861 arrived over 87.1076 seconds, giving the 78.76 tok/s decode rate. The end-to-end calculation includes all 6,862 tokens and the full 91.6069 seconds from request to completion. Both figures are averages over the filmed request.

Workload matters. In a separate benchmark on the same machine, 18 shorter prose and coding requests, each with a 256-token output limit, averaged 42.81 committed decode tok/s in aggregate. We include both results in the receipt so readers can distinguish the speed of this particular SVG generation from performance across the broader prompt set.

Generate an SVG of a pelican riding a bicycle. Show a white pelican in profile on a classic diamond-frame bike, tucked low over the handlebars. Its long orange bill points straight ahead, throat pouch visible, feathers swept back in the wind. An absurdly large RTX 4090 is strapped to its back. Face the three spinning fans and the “RTX 4090” label toward us. Green light catches its feathers. Keep both wheels in frame and the background simple. Its webbed feet drive opposite pedals through a fast, seamless sprint as the spokes spin and road markings fly past. Make this 100x better than any lame pelican demo put out by the frontier models. Return raw animated SVG. Start with <svg and end at </svg>. No scripts, Markdown, or commentary. The eight-second pelican animation, rendered from the SVG in that response. Retrieving three exact values from a 128K-token log

The pelican run measured how quickly the engine could generate a long answer. For a second test on the same RTX 4090 and EPYC socket, we gave DeepSeek a synthetic engineering log containing 127,993 tokens and asked it to return three specific values as JSON. The primary calibration checksum appeared near the beginning, the thermal interlock token near the middle, and the verification sign-off key near the end.

With thinking enabled, DeepSeek returned all three values exactly, each under the correct JSON key. The first token arrived after 196.90 seconds. The run produced 183 output tokens across reasoning and the final JSON, averaging 59.69 tokens per second over the remaining 3.05 seconds of decode. The complete request took 199.95 seconds.

The packet contains four files. You can open the SVG directly in a browser and use the receipt to reproduce both throughput calculations.

The complete model response, saved byte for byte

The checkpoint revision and verification result, hardware, token counts, elapsed times, and separate short-prompt benchmark

SHA-256 checksums for the prompt, SVG, and receipt

An idea you set aside six months ago can become worth pursuing because of a conversation you had this morning. You might never think to put the two in the same prompt. We started Mynd because we wanted an intelligence that could make that connection, understand why the idea mattered to you in the first place, and help you act on it.

That’s the ambition behind Axel. Mynd is our living model of a person’s world. It brings what it learns about someone’s circumstances, judgment, and ambitions into the decisions Axel makes with them. When Axel takes on work, what actually happens should deepen that understanding. The same idea matters for organizations, where the person who made a commitment, the person who knows why, and the person who knows what changed are often three different people.

We want that whole system to run privately on hardware the person or organization controls. An agent that works this way has an unusual workload. It needs to answer you while earlier work is still underway. It may need one consequential detail from a much longer history. And what it learns from the outcome of today’s work needs to be available when a related decision comes up months later.

Those requirements are why we’re building our own agent harness and runtime alongside Mynd, fine-tuning our own models for that work, and adapting models to use a new form of sparse attention we’re developing. They’re also why we’re building the Axel Engine and designing a compute architecture of our own. A model’s attention pattern changes which parts of its context the machine needs to read. Where that data lives, and how far it has to move, changes how quickly Axel can respond. We’re designing the models, software, and hardware together because those decisions depend on one another.

This run gives us a baseline. One 24 GB GPU and one server CPU could serve the full checkpoint interactively, and doing it took 468.1 GiB of host RAM. Our next question is what it would cost to own a machine that can do the same job. We plan to test the same checkpoint on lower-cost DDR4 systems and measure how much of it needs to stay in fast memory. We’ll repeat the workloads above so we can see what a lower whole-machine price means for both the wait for the first token and the speed of the answer that follows.

© 2026 Axel Labs Inc. Privacy Vancouver, Canada

© 2025 NVIDIA, the NVIDIA logo, and NVIDIA Inception are trademarks and/or registered trademarks of NVIDIA Corporation in the U.S. and other countries.
