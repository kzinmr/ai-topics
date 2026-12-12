---
title: "What Zero Data Retention means at Fireworks"
source: "Fireworks AI Blog"
url: "https://fireworks.ai/blog/what-zero-data-retention-means-at-fireworks"
scraped: "2026-12-12T06:00:42.144634+00:00"
lastmod: "2026-12-12T00:16:26.000Z"
type: "sitemap"
---

# What Zero Data Retention means at Fireworks

**Source**: [https://fireworks.ai/blog/what-zero-data-retention-means-at-fireworks](https://fireworks.ai/blog/what-zero-data-retention-means-at-fireworks)

Introduction
As AI has become part of everyday work, prompts can include sensitive information such as code, customer data, and even credentials by mistake. The model only needs that content for the duration of the request. When a system retains it afterward in logs, traces, or otherwise, every copy adds risk of data exposure.
Under a Zero Data Retention (ZDR) policy, content that is never stored can’t be exposed. In practice, though, the term is defined differently across providers, and few publish exactly what they keep. ZDR should be a clear commitment. This post explains what ZDR means at Fireworks and how it applies to each product.
ZDR at Fireworks starts with three simple promises:
We don’t keep your prompts or the model’s outputs after a request completes; the one exception is a prompt cache that only your account uses, deleted within 24 hours.
No one at Fireworks reviews your content.
Customer inference content is not used to train any model shared with other customers by default.
ZDR is the default for serverless inference, dedicated deployments, and Fireworks Nexus. On the Training API, requests and responses, including training data, are covered by ZDR. These policies apply to every account; they require no configuration and no Enterprise agreement. A limited set of exceptions for opt-in features exists so specific services can operate. Each one is documented below with its retention period and the controls available to the customer.
Data lifecycle management: the two standard patterns
Data processing systems, in AI and elsewhere, generally follow one of two patterns. Under both, the customer controls its data. The difference is where the data’s lifecycle is managed.
Customer-managed retention: upload, use, delete.
The customer asks the platform to keep data for later use, such as a stored conversation or a trained model. The platform keeps it until the customer deletes it or it expires, because the platform has no other way to know when the data is no longer needed. Job-based fine-tuning services such as
AWS Bedrock model customization
and
Gemini tuning on Google Cloud
work this way. Once the customer requests deletion, the data is removed, and we keep no copy. When an account is closed, backup copies are purged within 35 days.
Ephemeral processing: send, compute, return.
The platform processes the data during the request and returns the result without keeping the content. The customer’s application owns its history and stores whatever it needs, so the platform has nothing to clean up. This is Zero Data Retention.
OpenAI Chat Completions
,
AWS Bedrock Converse
,
Gemini text generation
, and
Fireworks Chat Completions
all follow this pattern.
Open in lightbox
The difference is like the one between saving a spreadsheet to a cloud drive and entering its figures into a calculator. The first asks a service to keep something for later. The second asks it to compute a result and hand it back.
We use ephemeral processing wherever the workflow permits. It leaves no dataset to be forgotten and no deletion call to be missed.
How ZDR applies across Fireworks
Open in lightbox
Inference: nothing retained after the response
When you call a model on Fireworks, we process the prompt, return the output, and retain neither. This covers every model we serve, including open models, partner models, and models you have fine-tuned unless explicitly disclosed.
Requests that share a prefix reuse a cached computation of it. The cache holds hashed prompt prefixes and their key-value caches, not raw text; serves only your account’s requests; can be separated further with an isolation key; and is deleted no later than 24 hours after it is written.
Fireworks Nexus: nothing retained on Fireworks systems
Requests and responses routed through Nexus are not retained on Fireworks systems. When Nexus routes a request to a third-party model provider, that provider’s terms govern its handling of the request. Nexus records routing metadata, such as routing scores and model-selection signals. That metadata excludes prompts, outputs, system prompts, and tool-call content.
Training: datasets never stored, API requests and responses are ZDR by default
On the Training API, requests and responses are ZDR by default. Your code sends each batch with its training step, so we never store a training dataset. Trainer inputs, and the prompts and responses on rollout and serving deployments, are kept only as long as it takes to produce a response.
Training does produce data that has to persist: checkpoints, trained models and, when a rollout deployment is set to save its output, working data passed between training steps. This data is encrypted at rest and expires on a set schedule. The details of our guarantees around encryption and lifetime controls will be covered in a forthcoming whitepaper.
Trained models: retained for your use only
A training run produces one artifact you want us to keep: the model. We retain checkpoints and trained weights so that you can evaluate and serve them. They are not covered by ZDR. They are subject to separate commitments:
The model is yours, and only your account can use it unless you share it.
It is encrypted, and customer-managed keys (CMEK) are available.
Checkpoints follow a 30-day lifecycle. Trained models are kept for you and deleted on request through your account team.
Customer-managed retention: features that store content
Responses API.
The Responses API can store conversations so that you do not have to resend them with each request. Setting
store: false
disables storage. Stored conversations are deleted after 30 days, or earlier through the DELETE endpoint. Storage is on by default today. We are changing the default to off and will notify current users before the change.
Serving optimization.
FireOptimizer and speed-up model training tune serving speed for your workload using copies of your prompts and generations. Both are off by default and run only with your explicit opt-in or written agreement.
Scope: API products only.
ZDR applies to the content of requests and responses on Fireworks API products. We keep operational metadata that contains no content, such as token counts, timestamps, and model identifiers, to bill for, secure, and operate the service. ZDR does not extend to Fireworks websites and interactive tools, including the web console, chatbot, and playground, which generate browser telemetry. For sensitive production data, use the API rather than the playground. ZDR also does not extend to Fireworks Labs research engagements, which operate under their own controls.
Services and Data Retention Policies
Open in lightbox
Open in lightbox
Further reading
The
Fireworks Security, Privacy and Compliance Whitepaper
covers our controls in detail. It addresses platform architecture, encryption, data retention by type, and the independent audits behind each claim, and maps each control to NIST CSF 2.0, the NIST AI RMF, and Google SAIF. The Trust Center also holds a ZDR attestation, our ISO/IEC certificates, and our SOC 2 Type II report.
For a full security review of your workload, contact your account team to arrange a session with a Fireworks field engineer.
Security
Inference
Training
