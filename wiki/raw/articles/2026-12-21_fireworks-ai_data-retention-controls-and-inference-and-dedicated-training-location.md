---
title: "Data Retention Controls and US-only processing on Fireworks"
source: "Fireworks AI Blog"
url: "https://fireworks.ai/blog/data-retention-controls-and-inference-and-dedicated-training-location"
scraped: "2026-12-21T06:01:00.980197+00:00"
lastmod: "2026-12-18T21:05:56.000Z"
type: "sitemap"
---

# Data Retention Controls and US-only processing on Fireworks

**Source**: [https://fireworks.ai/blog/data-retention-controls-and-inference-and-dedicated-training-location](https://fireworks.ai/blog/data-retention-controls-and-inference-and-dedicated-training-location)

As your AI product evolves, your codebase expands, and your engineering team grows, enforcing a consistent data retention and processing policies can be challenging. A single API parameter can determine whether a conversation is stored. A new deployment can introduce processing in a region your security team hasn’t approved.
Today, we’re introducing two account-wide governance settings that let you enforce these policies at the account level. These settings are available to all accounts, no enterprise contracts required:
Data Retention Controls
govern which features can persist data.
Inference and Dedicated Training Location
controls where workloads can run.
Data Retention Controls
Fireworks provides
zero data retention
(ZDR) with three simple promises:
We don’t keep your prompts or the model’s outputs after a request completes; the one exception is a prompt cache that only your account uses, deleted within 24 hours.
No one at Fireworks reviews your content.
We don’t use your inference content to train a general-purpose foundational model. To optimize inference speed, we adapt a speculator on traffic under a setting you control.
Some features store content because that’s what makes them useful. The Responses API can keep a conversation for up to 30 days, allowing multi-turn and agentic apps to conveniently maintain context by referencing the previous response instead of resending the full history. Its background mode runs long reasoning or agent jobs asynchronously, holding the result for up to 24 hours until your app retrieves it. Training a model produces checkpoints and weights you can deploy, evaluate and keep improving.
Data Retention Controls let account administrators restrict access to these features across every user and API key on the account. You can enable either control independently or enforce both.
Open in lightbox
Data Retention Controls in the Fireworks console, under Settings → Governance → Data Retention. Each control stays off until an admin enforces it.
Saved responses
What it restricts:
Responses API calls unless
store: false
and
background: false
are set; Chat Completions calls with
store: true
; and custom model uploads or imports. Chat Completions is Fireworks’ stateless, OpenAI-compatible inference endpoint for applications that manage their own conversation history and tool execution. Nothing is stored unless a request explicitly passes
store: true
.
See the full list →
When to use it:
Enable it to keep conversation history and model uploads off the Fireworks platform entirely. Stateless inference keeps working, including Chat Completions, the Anthropic Messages API, embeddings, reranking, and Responses API calls that send
store: false
. Blocked requests return an error.
Trained models and checkpoints
What it restricts:
Fine-tuning jobs, the Training API, evaluation jobs, and custom model uploads or imports.
See the full list →
When to use it:
Enable to restrict training activities on Fireworks; leave it off if you train on Fireworks. Training API requests and responses remain covered by ZDR, and rollout data passed between training steps is deleted within 6 hours. Checkpoints have a 30-day lifecycle and can be deleted at any time. Models you promote from a checkpoint have no expiry, stay private to your account, and are encrypted at rest, with customer-managed keys (CMEK) available.
What these controls leave unchanged
Both controls leave prompt caching, operational and billing metadata, legal retention requirements and abuse prevention unchanged.
Read the Data Retention Controls documentation →
Inference and Dedicated Training Location
For organizations with geographic restrictions on data processing, the Inference and Dedicated Training Location control lets administrators restrict where services run to a single region.
We’re starting with the United States. The policy applies to every API key and covers:
Serverless inference
Dedicated inference and training
Nexus requests to models served by Fireworks. (When Nexus routes a request to a third-party model provider, that provider’s terms govern its handling of the request.)
Once enabled, Fireworks rejects inference requests sent to
api.fireworks.ai
with a 403. Send them to
us.api.fireworks.ai
instead, using a model served in the US. New deployments and dedicated training jobs outside the region are rejected as well.
Open in lightbox
Inference and Dedicated Training Location in the Fireworks console, under Settings → Governance. Accounts stay unrestricted until an admin selects a region.
Configuring US-only processing
The location setting enforces regional restrictions.
Update your clients and infrastructure before enabling it to avoid interrupting production traffic:
Update your inference clients.
Point requests to
us.api.fireworks.ai
and use
US-only Serverless model IDs
.
Migrate dedicated deployments.
Replace deployments outside the US. Existing deployments will continue running and accruing charges, even after the policy blocks requests to them.
Specify a training region.
Configure each dedicated training job with an explicit
US region
.
Enable the location restriction
in your account’s Governance settings.
Scope and availability
The location policy governs where Fireworks processes workloads. Storage location for checkpoints, outputs, and other artifacts is managed separately and is located in the U.S. by default.
Contact us
if your organization requires further guarantees on data storage location and/or additional regions.
A few additional considerations apply:
Serverless training
is unavailable while a regional restriction is active. Dedicated training remains supported.
Sovereign deployments,
where you run Fireworks on your own GPUs or cloud, aren’t supported while a regional restriction is active as Fireworks can’t guarantee where they run.
Third-party models
accessed through your own Anthropic, OpenAI, or Amazon Bedrock account follow that provider’s regional configuration.
US-only serverless inference
carries a premium over standard
serverless pricing
.
Read the Inference and Dedicated Training Location documentation →
Getting started
Account administrators can configure both settings under
Settings → Governance
in the Fireworks console, through
firectl
, or via the Policy Settings API (requires an admin sign-in session). Changes take effect immediately upon saving.
For further reading on our ZDR policy, see
What Zero Data Retention Means at Fireworks
.
Announcement
Security
Inference
Training
