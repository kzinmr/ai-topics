---
title: "Powering 800B tokens of synthetic data generation in just 14 days with Modal"
url: "https://modal.com/customers/datology-synthetic-data-generation"
fetched_at: 2026-12-24T10:01:10.180649+00:00
source: "Modal Blog"
tags: [blog, raw]
---

# Powering 800B tokens of synthetic data generation in just 14 days with Modal

Source: https://modal.com/customers/datology-synthetic-data-generation

DatologyAI is a data curation platform that specializes in identifying high-quality data points and generating synthetic data to help customers pre- and mid-train their own models. Their newly launched
Curation Studio
makes it easy for any customer to use the platform to curate their own data within their own datacenter.
The Curation Studio guides customers through four steps: cleaning existing data, tailoring it to a specific task, generating synthetic data to maximize task relevance and data diversity, and mixing data sources to produce the final training sets.
Datology engaged Modal to help with the third step, generating synthetic data based on publicly available datasets like NVIDIA’s latest Nemotron releases.
Generating synthetic data is a batch inference job, requiring high volumes of compute power and inference optimized for throughput rather than TTFT because of the sheer amount of tokens required. Modal provided the on-demand compute resources required to run inference and generate the large quantities of data in a very short period of time.
Ultimately, Datology created over 800 billion tokens of synthetic data with Modal Inference, allowing them to confirm the performance of Curation Studio and build out the public proof points that anchored the launch moment.
On-demand resources let Datology go to market 3-4 weeks faster
When initially reaching out to inference providers, on-demand capacity was a core decision criteria. While other providers quoted weeks or months to access enough compute power to complete Datology’s batch job, Modal was able to serve the workload immediately.
“Other providers wanted to start in 3-4 weeks, scope down the project, or couldn’t provide any guarantees. Modal had capacity available on day-zero and didn’t once suggest scoping the project down to meet our timeline”
Bogdan Gaza
CTO
Because Datology’s synthetic data generation was an offline batch workload, their priority was throughput rather than latency. Having access to Modal’s deep global capacity pool allowed their work to complete faster, parallelizing work across thousands of GPUs as needed.
Flexibly serving any model, not just the most popular
A major component of synthetic data generation is rephrasing: creating new text documents based on existing source data. These documents introduce greater diversity in style and expand the training data available for high-value domains where source material is less plentiful.
One of Datology’s value-adds with synthetic data generation is diversity, which requires using a large palette of models. Their workload skews towards mid-sized models rather than massive frontier systems.
When choosing an inference provider, Datology needed a platform that could support all the models they used. In their evaluation, they found that many inference providers focused on optimizing and devoting serving capacity for only the most popular models.
Modal was uniquely able to serve all two dozen models and made it easy for the Datology team to optimize their serving recipes themselves.
“We have a large model palette, using models like GPT-OSS 120B or other MOEs around that scale. Modal let us set up our own vLLM to serve models at the scale we needed. Having more ownership of our inference setup also gave us confidence that we can bring in new models as needed and keep serving old models even after other providers may deprecate them.”
Bogdan Gaza
CTO
Choosing a deployment model for Datology’s batch inference workload
Modal offers two ways of serving open-weight models, each with a different pricing model.
Model APIs
— billed based on tokens — are multi-tenant endpoints for popular models maintained and optimized by the Modal team.
Dedicated inference endpoints
— billed based on GPU-hours — are single-tenant and let you deploy open models with custom weights or serving configurations with one-click.
GPU-hour pricing meant that every efficiency gain the Datology team made in their configuration resulted in real cost-savings. As they tuned the engine configs and increased throughput, they could generate the same volume of data in fewer GPU-hours, lowering their total spend.
Per-hour pricing also ended up being simpler to estimate for their batch workload. Per-token pricing would have required calculating the pricing for input, cache, and output tokens for each individual model. Modal, in contrast, only required an estimate of total throughput to predict spend.
“The hourly pricing resonated for us. It was easier to predict than token pricing, and it significantly lowered the costs for our workload. It was counterintuitive for our team that pricing by hour would end up saving us over a hundred thousand dollars”
Bogdan Gaza
CTO
Optimizing inference with the help of Modal’s team
From the start, Modal’s team worked very closely with Datology. Modal ran internal benchmarks on a similar batch workload, giving the team an optimized starting point for performance. Datology then fine-tuned the configurations for their own workloads, accounting for differences in the inputs and token lengths.
Modal also suggested and helped implement specific optimizations like caching model weights on Modal Volumes to speed up model loading and vLLM version upgrades.
One specific moment that resonated with the team was a recommendation to switch to serving on B300s instead of H100s. While the Datology team had initially opted against using the more expensive GPUs, after benchmarking they found that the faster hardware let the work run faster, lowering total cost-per-token.
“The Modal team guided us towards the most efficient ways to run our workload. It felt like we were working as one team and that we had partners to help troubleshoot issues and get the project done on time.”
Parth Suresh
Member of Technical Staff
Demonstrating a 6x compute multiplier
The Curation Studio launch was anchored by a demonstrated 6x compute multiplier in training efficiency. The team used the synthetic data generated in Modal to train a model with Curation Studio recipes. The newly trained model matched the results of the leading baseline but used 6x fewer GPU-hours.
“When we started this project, we were torn between going low-level and managing compute resources ourselves or working with turnkey inference providers who weren’t optimized for batch workloads. Modal struck the ideal balance, giving us the flexibility of self-managed serving with the platform support for scaling and orchestration.”
Luke Merrick
Member of Technical Staff, Project Lead
