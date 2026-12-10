---
title: "No-GPU: Train and serve your own models, pay per token"
source: "Fireworks AI Blog"
url: "https://fireworks.ai/blog/no-gpu-train-and-serve-your-own-models"
scraped: "2026-12-10T06:00:49.853295+00:00"
lastmod: "2026-12-09T20:26:35.000Z"
type: "sitemap"
---

# No-GPU: Train and serve your own models, pay per token

**Source**: [https://fireworks.ai/blog/no-gpu-train-and-serve-your-own-models](https://fireworks.ai/blog/no-gpu-train-and-serve-your-own-models)

You train your own model because you see a way to make your product better. You want to spend your time and budget testing those ideas and bringing the improvements to users. But getting a promising checkpoint into your application can mean choosing GPUs, sizing a deployment, and paying for capacity around the clock, even when you’re only testing or serving occasional requests.
Today, we’re making that path simpler with Specialized Model Inference, now generally available on Fireworks.
Together with the Serverless Training API, it lets you train, evaluate, and serve your models in production without managing GPUs. You control your training loop and decide what to ship. Fireworks runs and optimizes training, sampling, and serving, with per-token pricing and no idle serving charges.
Specialized Model Inference supports LoRA adapters for
Muse Glimmer 30B, GLM-5.3-Flash, and Kimi K3
whether trained on Fireworks or elsewhere. Move from testing your model in your application to serving users without a separate deployment step. Your adapters stay private to your account.
To help you get started, training on Inkling 2 Small and GLM-5.3-Flash is free through January 7.
Train for free →
Serve on SMI →
Control your training loop. Test your next idea faster.
The
Serverless Training API
lets you bring your data, define your loss or reward, and control your training loop. Adapt your approach as results come in, without wasting time and money on GPU provisioning and cluster management.
For reinforcement learning, Fireworks builds the trainer and rollout engine as one system so updated weights move straight to inference without a checkpoint export and reload. Your team spends less time waiting between experiments.
Faster iteration only helps if you can trust the results. Numerical differences between training and rollout inference can distort the learning signal, making infrastructure issues look like problems with your data or reward. Fireworks
aligns numerical formats and computations
, then validates agreement on the same sequences, so your team can focus on whether its training approach is working.
Shorten the path from experiment to production
With Specialized Model Inference, you can test your trained model against your application’s quality, latency, and cost targets, then serve it to users through the same Fireworks API. There’s no need to choose GPU types, size a deployment, or predict how much throughput to reserve.
Each adapter has its own model ID, so you can keep your current model serving users while you train and test the next version. Switch when you’ve validated the improvement, then use what you learn in production to guide your next training run.
Your adapters stay private to your account, and inference requests have the same Zero Data Retention protections as Fireworks Serverless APIs.
Kera Health uses this workflow to test models for health insurance claims processing:
“Specialized Model Inference takes the friction out of experimenting: we can deploy a trained model with a single command and get straight to testing it in our workflows. Knowing our adapters stay private to our account gives us confidence to build on our proprietary data.” - Mitiku Yohannes, Production ML Lead, Kera Health
You pay for the tokens you use, with no idle serving charges between tests. At Praetorian, removing deployment sizing and lowering evaluation costs gave the team room to explore more approaches:
“Specialized Model Inference lets us load our adapters and start evaluating without having to work out deployment sizing. Experiments that used to cost over a hundred dollars now cost about $15 each. With lower costs and less infrastructure to manage, we’ve been able to run about three times as many experiments.” - Evan Leleux, Lead Software Engineer, Praetorian
Fireworks also offers dedicated deployments for workloads that need reserved capacity, sustained high throughput, or greater control over serving configuration. See the
Specialized Model Inference guide
for loading behavior, supported adapter configurations, and serving limits.
Get optimized serving without tuning the stack yourself
Requests to your model often share a system prompt or tool schema, even across user sessions. Fireworks routes requests based on the adapter, cached prompt overlap, and worker load to increase cache reuse and reduce latency.
New sessions can reuse context already cached for the same adapter, avoiding repeated prompt processing. As caches are evicted or workers become busy, routing adjusts rather than keeping requests pinned to one worker.
Build a business around your model
A model that performs well on a specific kind of work can become a product other companies build on. Paper Instruments shows how a small team can turn specialized research into a commercial offering.
Paper Instruments’ five-person team built
Ultramarine 1 Flash
for professional analysis, writing, and presentation. Using the Training API, they trained an open model with reinforcement learning, developing their own data and rewards around analytical judgment, clear writing, and appropriate presentation. On their internal PI Knowledge Work benchmark, Ultramarine outscored Fable 5 at roughly 98% lower inference cost per task.
Other developers can use Ultramarine through a Fireworks account and API key. Fireworks handles the serving infrastructure, so Paper Instruments can keep its model available to customers while its team develops the next version.
“We’re building a business around making frontier-level performance on knowledge work affordable for developers. Specialized Model Inference makes that possible for a team our size. We can get our model Ultramarine 1 Flash into customers’ hands while continuing to invest in the research that makes it worth choosing.” - Daanish Khazi, Co-founder, Paper Instruments
Start training and serving
Train a model for your task.
Use
Training Skills
with your coding agent to help configure and troubleshoot training, or write your own loop with the
Serverless Training API
.
Serve an existing adapter.
Follow the
Specialized Model Inference guide
to check compatibility, upload your adapter, and make your first request.
Bring your training workflow from Tinker.
Follow the
migration guide
, or use the
migrate-tinker skill
with your coding agent to help move your training loop to Fireworks while preserving your dataset logic, rewards, and training objective.
See it in action.
Join Sinan Ozdemir, Head of AI Developer Education, for a live walkthrough of taking a trained adapter into production with Specialized Model Inference.
Register for the webinar →
Announcement
Training
Inference
