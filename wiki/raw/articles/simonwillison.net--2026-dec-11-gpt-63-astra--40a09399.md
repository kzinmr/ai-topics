---
title: "GPT-6.3 Astra"
url: "https://simonwillison.net/2026/Dec/11/gpt-63-astra/"
fetched_at: 2026-12-12T10:00:17.300716+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# GPT-6.3 Astra

Source: https://simonwillison.net/2026/Dec/11/gpt-63-astra/

GPT-6.3 Astra
(
via
) Presumably OpenAI's last flagship model of 2026? It looks like it's a really good one.
OpenAI's self-reported benchmarks are strong:
On Terminal-Bench 4.1, GPT‑6.3 Astra scores higher than both Gemini 4 Neon and Claude Fable 5.2, at one-tenth of Fable’s cost per task.
Artificial Analysis still
rate Fable 5.2 Max a point ahead of GPT 6. Astra Max
, but with this note about the cost:
GPT-6.3 Astra's 2-point gain over GPT-6.2 Astra costs only ~4k extra output tokens per task. Claude Fable 5.2 spends ~230k more output tokens per task than GPT-6.3 Astra for its 1-point lead
And notably for OpenAI subscribers and API users:
We’re increasing GPT-6.3 Astra usage by 3x compared to GPT-6.2 Astra for ChatGPT Plus, Pro, and Business users to put our frontier model within reach of more people, for more of their work. And in the API, we’re increasing the speeds at which we serve both standard and fast modes by 25%, making GPT-6.3 Astra our fastest frontier model to date.
A 3x usage boost is a really big deal. I expect I'll be getting a whole lot done with the new Astra over the next few weeks.
The model is also multi-modal beyond just image inputs. From
the new model page
:
In the Responses API, you can send
audio
directly, use the
video understanding tool
to inspect a recording, or use
persistent reasoning
to let Astra work toward a goal across multiple tool calls.
Video understanding is tool-based: you either upload the video to OpenAI first, or you implement your own client-side execution of their new
video_read_call
tool which then requests e.g. 2fps 768x432 frames from 1-3s and expects you to return four base64-encoded frame images plus the encoded
audio/wav
audio data.
That persistent reasoning mode lets you run
really
long prompts - you can send the following JSON to the Responses API to give the model up to 24 hours to come to a conclusion:
reasoning={"experimental": {"persistent": {"deadline": "24h"}}}
I
ran some pelicans
at low, medium, high, xhigh, and max. Here's xhigh and max:
I really like the illustration style here (
previous OpenAI models for comparison
). The max pelican messed up the layers a tiny bit - the rear leg and pedal appear in front of the back wheel. Still, a really good effort.
Meanwhile, Twitter is filling up with all sorts of impressive examples of 3D scenes created using the new Astra. My favorite so far is
this recreated video
of the Sutro Baths in San Francisco, manifested by Sharif Shameem.
