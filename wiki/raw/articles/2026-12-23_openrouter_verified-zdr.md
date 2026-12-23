---
title: "OpenRouter Verified ZDR"
type: raw-article
source: https://openrouter.ai/blog/announcements/verified-zdr/
collected: 2026-12-23
sha256: 71f415d6b57e665af080c9e1d4d4f53ed79d543b82cf3ef4ea5fb137c62f3389
---
Verified ZDR audit program What you will see on OpenRouter For providers: how to qualify by audit Introducing Verified ZDR Abhinav Pola &middot; 12/21/2026 Why we are doing this Why we are doing this Who qualifies The Verified ZDR audit program What you will see on OpenRouter For providers: how to qualify by audit Starting today, OpenRouter is launching Verified ZDR , a new tier of Zero Data Retention for providers that meet a higher bar than our standard ZDR requirements. Turn it on, and your requests only go to those providers, across 127 models on day one. 
 ZDR providers on OpenRouter give us contractual commitments not to keep your data. Agreements matter, but they only tell you what a provider promised, not what systems do. Verified ZDR adds requirements on top of the ZDR agreement, and every endpoint shows exactly which ones it meets. 
 Why we are doing this 
 When you send a prompt through OpenRouter, it passes through a provider’s load balancers, gateways, proxies, inference engines, and monitoring stack before a response comes back. Any one of those can keep a copy: an access log left on, a debug mode, a crash dump, a cache that never expires, a mirroring feature. A provider can attest to ZDR in good faith and still retain data by accident. 
 We want to raise the ZDR bar for everyone, and give every customer a simple way to ask more of the providers that handle their data: not just “do you promise ZDR?” but “what stands behind it?” 
 Who qualifies 

 Independently audited providers. Any provider that wants to join Verified ZDR passes a quarterly independent audit against OpenRouter’s ZDR definition. Modal is the first. The full program is below. 
 Providers that pass Stripe’s stringent vendor security assessment. Major cloud platforms and first-party labs can also qualify by passing Stripe’s stringent vendor security assessment like Google Vertex, Amazon Bedrock, and OpenAI. These providers run their own infrastructure and generally don’t open their serving code to outside audits. 

 Either way, every Verified provider also gets our continuous canary and fingerprinting tests, and publishes its security details on the providers page . 
 The Verified ZDR audit program 
 How the audit works 

 Independent auditors only. Audits are done by a short list of approved security firms that partner with OpenRouter. New firms are added only with OpenRouter security approval. 
 Every quarter. An audit is a snapshot of a system at a point in time, and systems change. Providers must be re-audited every three months to keep the flag. 
 One definition for everyone. Every engagement tests against OpenRouter’s ZDR definition (below), so an audit means the same thing no matter which auditor did the work. 
 Providers pay the auditor directly. OpenRouter collects no audit or listing fee. You cannot buy Verified status from us. 
 OpenRouter sees the full report. The auditor sends the full report to OpenRouter at the same time it goes to the provider, so findings reach us unedited. 
 No conflicts of interest. Auditors must disclose any other paid relationship with the provider, such as consulting or penetration testing, in the previous 24 months. 
 Optional, and on top of ZDR agreements. Providers keep their Standard ZDR label without an audit. 

 What “Zero Data Retention” means 
 For traffic routed by OpenRouter, a provider meets our ZDR definition when: 

 Prompts, completions, images, files, and tool inputs and outputs are not written to persistent storage, including disk, object storage, databases, data warehouses, and backups. 
 Content is not written to logs, traces, metrics, error reports, crash dumps, or observability tools, including third-party ones. 
 Content held in memory or caches, including prompt and KV caches, lives only as long as needed to serve the request. 
 Content is not used for training, evaluation, fine-tuning, or human review. 
 Content is not sent to any party that has not been disclosed to OpenRouter. 
 Any allowed exception, such as legally required abuse retention, is listed explicitly with its retention period and shown on the endpoint. 

 What auditors check 
 An audit engagement is an evidence-based review of the provider’s full inference request path, primarily through source code review, backed by a review of infrastructure and live cloud configuration. At minimum, it covers: 

 Scoping and policy review. The auditor starts from the provider’s ZDR commitments, architecture diagrams, retention policies, and documented exceptions (for example, opt-in data collection), and agrees the in-scope endpoints and the exact code release under review. 
 End-to-end data flow mapping. Each request is traced from the edge through load balancers, gateways, proxies, and internal services to the inference engine and back. The auditor inventories every component that sees user data and records where it is visible in plaintext, only passed through, or buffered, transformed, or copied. 
 Component-level source code review. For every component, the auditor identifies every path by which user data, or anything derived from it, could leave process memory:

 application, access, and debug logging, including log levels, fields, and error messages; 
 error and crash reporting, such as exception trackers and core dumps; 
 databases, caches, queues, and object storage, including schemas and expiry settings; 
 metrics, traces, and telemetry, including labels that could carry user content; 
 copies to other services, such as mirroring, replay, analytics, evaluation, or training pipelines; 
 derived data, such as hashes, fingerprints, embeddings, and token counts that could be linked back to content; 
 runtime features that can persist memory or disk state, such as memory snapshots, swap, and tracing modes. 

 Configuration and infrastructure review. Deployment manifests, infrastructure-as-code, and feature flags are reviewed to confirm the real production behavior: log destinations and retention, storage lifecycle rules, backups, time-to-live settings, sampling rates, and when debugging or data collection can be switched on. With read-only cloud access, the auditor confirms the deployed state matches the code, including load balancer and gateway logging, flow logs, traffic mirroring, and storage policies. No customer data is accessed. 
 Evidence requests and verification. Where code alone can’t settle a question, such as settings held in third-party services or launch parameters in production, the auditor requests targeted evidence like configuration exports, startup logs, or written confirmation. Where agreed, the auditor can also send unique, non-sensitive canary values through the system and search for them afterward. 
 Classification and reporting. Every component is rated Compliant , Non-Compliant , or Not Determined , with the evidence for the rating and, where needed, a recommended fix. 

 What auditors deliver 

 A full report to OpenRouter and the provider, including the component-by-component results table. 
 A public summary of what was tested, the methodology, any findings, and the status of fixes. 
 A signed attestation of pass or fail against OpenRouter’s ZDR definition, with the audit period and the systems in scope. 

 Audits plus our own continuous testing 
 Audits are only one layer. OpenRouter also runs its own continuous canary testing against every endpoint, ZDR or not: we send unique marker values through live traffic and watch for any sign they were kept or leaked. Audits tell us how a system is built; canaries tell us how it behaves between audits. For workloads that need hardware-level isolation, :tee endpoints run inside hardware enclaves. Our launch post covers how these layers fit together. 
 Where Verified ZDR fits 

 Level What it means Provisional New or unverified provider. Never ZDR, and off unless you opt in. Safety Retention A provider that may keep prompts and responses, but only to detect, investigate, and prevent abuse. Never used for training. You choose whether your ZDR requests can use it. Standard ZDR Self attested, where the provider has attested to not retain or train on your prompts and outputs, tested continuously with canaries and fingerprinting. Verified ZDR Standard ZDR, plus a quarterly independent audit. 
 Verified ZDR confirms that a provider’s Zero Data Retention commitments have been independently verified. Safety Retention determines what data a provider may retain for abuse prevention. These settings are independent. Some model labs and hyperscalers use Safety Retention, and OpenRouter only routes requests to those endpoints if you explicitly allow it. 
 What you will see on OpenRouter 
 Each Verified ZDR endpoint shows the Verified ZDR badge and why it qualifies. For audited providers, that means the date of the last audit and a link to the public summary. 
 Every customer can turn it on, and enterprise admins can enforce it across their organization. 

 In settings: turn on the “
