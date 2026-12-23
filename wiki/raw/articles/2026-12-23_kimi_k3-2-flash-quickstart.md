---
title: "Kimi K3.2 Flash quickstart (Moonshot AI API docs)"
type: raw-article
source: https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart
collected: 2026-12-23
sha256: 163d0670ceff822ece23bdf5cd34374fc15336729ed17dddb9b212edfa23d9e2
---
Kimi K3.2 Flash is Kimi’s first Flash model, designed with a focus on speed and cost efficiency for everyday, high-frequency, and latency-sensitive workloads. With a 1M-token context window and native support for image and video inputs, it delivers strong performance across coding, reasoning, and agentic tasks. 
 Within the Kimi model family, K3.2 Flash complements rather than replaces K3.1 Pro: K3.1 Pro remains stronger for complex planning, code review, and demanding tasks, while K3.2 Flash is built for high-volume, latency-sensitive execution and pairs well with K3.1 Pro as parallel subagents for codebase exploration, implementation, and verification. 
 Performance and cost efficiency 
 We evaluated K3.2 Flash across coding, agentic, reasoning, knowledge, and multimodal benchmarks. Among compared models, it leads on APEX-Agents (76.2), AutomationBench-AA (76.0), GDP.pdf v1.1 - AA (49.0), SWE-sweep (13.8), and on internal benchmarks such as Kimi Coding Bench 3.3b (74.0) and Kimi Finance Bench-Research (61.7), while maintaining strong scores on GPQA-Diamond (93.2), MMMU-Pro (83.9), and OSWorld v2.1 (82.1). 
 kimi-k3.2-flash uses flat pay-as-you-go pricing across the full 1M context window: $0.30 / MTok for input, $1.20 / MTok for output, and $0.006 / MTok for cached input (98% less than uncached input). See Model Pricing for full rates including cache writes. 

 Everyday use cases 

 High-volume workloads and parallel agentic coding : Fits high-throughput tasks such as document processing, information extraction, and classification, and pairs with K3.1 Pro in an orchestrator-executor workflow — K3.1 Pro handles planning, task decomposition, and code review while K3.2 Flash subagents explore codebases, implement changes, and run tests in parallel. In a 72-scene Blender reconstruction task, coordinating 10 Flash subagents with K3.1 Pro reduced execution time from 3.5 hours to 1.8 hours with roughly 65% fewer tokens than using K3.1 Pro alone. 
 Everyday scientific and investment research : Helps researchers review papers, clean datasets, generate publication-quality figures, and format manuscripts, and supports extracting financial metrics from filings, startup sourcing, and market mapping. 
 Browser automation : Browser workflows often involve hundreds of sequential interactions, where lower per-step inference latency meaningfully reduces total execution time across finance, legal, and sales operations such as lead enrichment, deduplication, and CRM data entry. 
 Video analysis and editing workflows : Combines native video understanding with fast inference for footage analysis, shot planning, storyboarding, and motion-graphics workflows. 

 Usage recommendations and known limitations 
 Keep the following behaviors in mind when integrating K3.2 Flash: 

 Specify output length or format (over-explaining) : K3.2 Flash tends to over-explain and may return lengthy responses to brief questions. Specify the desired length or format explicitly in your prompt, or use Structured Output when you need concise results. 
 Match reasoning effort to task difficulty (overthinking at max ) : K3.2 Flash tends to overthink at max reasoning effort. Set reasoning_effort to low , medium , or high for everyday workloads, and reserve xhigh or max for the most challenging tasks. 
 Enforce explicit workspace boundaries (scope overreach) : In agentic or coding environments, K3.2 Flash may occasionally inspect files or directories outside the assigned scope. Set explicit boundaries in your prompt or AGENTS.md , and pair the model with sandboxing, directory permissions, or approval controls. 

 Access requirements 
 kimi-k3.2-flash isn’t available on the Kimi API Platform yet. Please contact sales for access. 
 Once available on the platform, Kimi K3.2 Flash will be unlocked after a successful top-up (minimum $1). Your cumulative top-up amount also determines your account tier and rate limits (concurrency, RPM, TPM, TPD) — see Recharge and Rate Limits . 
 Get started 

 Playground 
 Get your API key 

 The examples require Python 3.9+ and the OpenAI SDK. Install the SDK and initialize the client once; later Python examples reuse client . 
 python3 -m pip install --upgrade 'openai>=1.0' 

 import os 

 from openai import OpenAI 

 client = OpenAI( 
 api_key = os.environ[ "MOONSHOT_API_KEY" ], 
 base_url = "https://api.moonshot.ai/v1" , 
 ) 

 Basic call 
 Python cURL completion = client.chat.completions.create( 
 model = "kimi-k3.2-flash" , 
 messages = [{ "role" : "user" , "content" : "Introduce Kimi K3.2 Flash in one sentence." }], 
 ) 

 print (completion.choices[ 0 ].message.content) 
 curl https://api.moonshot.ai/v1/chat/completions \ 
 --header "Authorization: Bearer $MOONSHOT_API_KEY " \ 
 --header "Content-Type: application/json" \ 
 --data '{ 
 "model": "kimi-k3.2-flash", 
 "messages": [{"role": "user", "content": "Introduce Kimi K3.2 Flash in one sentence."}] 
 }' 

 Reasoning effort 
 K3.2 Flash always has thinking mode enabled and supports configuring reasoning effort with the top-level reasoning_effort request field. Reasoning effort supports five levels: low , medium , high , xhigh , and max (default max ). For everyday high-frequency or latency-sensitive tasks, pass low , medium , or high explicitly, and reserve xhigh or max for the most complex tasks. See Reasoning Effort for usage. 
 completion = client.chat.completions.create( 
 model = "kimi-k3.2-flash" , 
 reasoning_effort = "high" , 
 messages = [{ "role" : "user" , "content" : "Prove that the square root of 2 is irrational." }], 
 ) 

 print (completion.choices[ 0 ].message.content) 

 For multi-turn conversations and tool calls, add the complete assistant message returned by the API to the next request. Do not keep only content . 
 Streaming 
 Streaming responses provide separate reasoning_content and final-answer content deltas. See Streaming Output for details. 
 stream = client.chat.completions.create( 
 model = "kimi-k3.2-flash" , 
 messages = [{ "role" : "user" , "content" : "Explain why the sky is blue." }], 
 stream = True , 
 ) 

 for chunk in stream: 
 delta = chunk.choices[ 0 ].delta 
 reasoning = getattr (delta, "reasoning_content" , None ) 
 if reasoning: 
 print (reasoning, end = "" , flush = True ) 
 if delta.content: 
 print (delta.content, end = "" , flush = True ) 

 Vision input 
 For vision messages, content must be an array of objects, not a serialized string. See Vision Input for formats and limits. 
 Local image Video file import base64 
 from pathlib import Path 

 image_data: str = base64.b64encode(Path( "image.png" ).read_bytes()).decode() 
 completion = client.chat.completions.create( 
 model = "kimi-k3.2-flash" , 
 messages = [ 
 { 
 "role" : "user" , 
 "content" : [ 
 { 
 "type" : "image_url" , 
 "image_url" : { "url" : f "data:image/png;base64, { image_data } " }, 
 }, 
 { "type" : "text" , "text" : "Describe this image." }, 
 ], 
 } 
 ], 
 ) 

 print (completion.choices[ 0 ].message.content) 
 fro
