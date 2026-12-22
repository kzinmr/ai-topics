---
title: "Together AI adds native SkyPilot support for GPU Clusters"
url: "https://www.together.ai/blog/skypilot-gpu-clusters"
fetched_at: 2026-12-22T10:01:08.598751+00:00
source: "Together AI Blog"
tags: [blog, raw]
---

# Together AI adds native SkyPilot support for GPU Clusters

Source: https://www.together.ai/blog/skypilot-gpu-clusters

We're excited to announce native
SkyPilot
support on Together GPU Clusters. Frontier AI teams can now connect a Together cluster to SkyPilot with one command and run training, RL, batch inference, and serving on it in minutes.
SkyPilot
is the AI platform that brings fragmented compute together into one unified resource pool with advanced scheduling, observability and governance. It is used by top AI teams to manage their training and serving infrastructure, with deployments scaling past 10,000 GPUs.
Together AI is the AI Native Cloud: a full-stack platform for inference, model shaping, and pre-training, built by the research team behind FlashAttention and the Together Kernel Collection. Together GPU Clusters provide managed and self-serve frontier GPU compute, offering NVIDIA H100 through B300 with InfiniBand, managed Kubernetes or Slurm, and on-demand, reserved, or preemptible capacity from 8 to 4,000+ GPUs.
Together AI and SkyPilot give frontier AI teams GPU capacity that provisions in minutes and one interface to run it across every cluster and cloud they use.
Why SkyPilot + Together AI
AI teams take capacity wherever they can get it: many clusters, across hyperscalers and neoclouds, each with its own setup. Researchers lose time to per-cluster setup, and reserved GPUs sit idle between jobs.
Why SkyPilot users run on Together AI
Together GPU Clusters are self-serve from the console, CLI, API, or Terraform, and give SkyPilot workloads:
Validated, frontier GPUs.
Every node passes acceptance tests before the cluster is handed over, so the first SkyPilot job lands on validated hardware. Together GPU clusters offer NVIDIA H100 through B300 with InfiniBand and shared storage. Continuous health checks catch failing nodes, and automatic node remediation repairs or replaces them, keeping multi-day training on track.
Managed orchestration and add-ons.
Each cluster comes with managed Kubernetes or Slurm, with GPU and InfiniBand drivers already installed. You can turn on add-ons as needed: autoscaling, ingress for serving endpoints, Together Storage Accelerator (TSA) for cached models and datasets, built-in Grafana dashboards for observability, and OIDC sign-in with your identity provider.
Flexible capacity in one cluster.
Mix standard and preemptible nodes (preemptible at a 50% discount) in the same cluster, or reserve capacity for up to 90 days at a lower price for steady work.
Why Together AI customers use SkyPilot
Higher GPU utilization.
Team quotas, queueing and priorities keep reserved GPUs busy, and autostop returns idle GPUs to the next job in the queue. You can also share one cluster across teams and across training and inference. Interruption-tolerant jobs such as sweeps, evals, and batch inference can run on Together's preemptible nodes at half the standard rate, while critical work stays on standard nodes.
Faster time-to-value, with no Kubernetes or Slurm learning curve.
A new Together cluster runs its first job minutes after it is provisioned. The same SkyPilot YAML scales from one GPU to multi-node InfiniBand training, with no Kubernetes manifests to write.
One platform for all your compute.
Teams with Together clusters in several regions use them as one pool. SkyPilot sends each job to a cluster with free GPUs and falls back to another region when one is full. Together clusters are also managed alongside every other cluster and cloud your organization holds, through one interface. SkyPilot is BYOC: workloads, code, and data stay in your own clusters.
How it works
SkyPilot reaches a Together GPU Cluster through its kubeconfig context. Together's CLI writes that context into
~/.kube/config
, and SkyPilot schedules pods against it.
uv pip install "skypilot[kubernetes]"
tg clusters get-credentials [CLUSTER_ID] --set-default-context
sky check k8s
From there, a task's
infra
field decides where it runs:
k8s
uses the current kubeconfig context, and
k8s/my-together-context
pins a specific cluster. Nothing else in the task changes between providers, which is what makes the
examples library
portable across them. A team already using SkyPilot elsewhere can move a workload to Together without changing it.
Example 1: InfiniBand in one line
Together clusters come with InfiniBand ready for Kubernetes: the NVIDIA network operator and RDMA device plugin are preinstalled, and the fabric is validated before the cluster is handed over. SkyPilot exposes it through the same field it uses on every provider:
resources:
  accelerators: H100:8
  image_id: docker:nvcr.io/nvidia/pytorch:24.07-py3
  network_tier: best

num_nodes: 2
‍
network_tier: best
asks each provider for its high-performance network. On Together, that means the InfiniBand devices and matching NCCL settings, so the same task file gets the right network on any cluster. The full example is in
Using InfiniBand in Together AI with SkyPilot
.
sky launch -c infiniband nccl_network_tier.yaml
NCCL all-reduce across two nodes of 8×H100 (as of 17th Dec 2026):
Size (B)
Time (us)
algbw (GB/s)
busbw (GB/s)
536870912
2407.5
222.99
418.12
1073741824
4524.3
237.33
444.99
2147483648
8787.5
244.38
458.21
4294967296
17327
247.88
464.77
8589934592
34462
249.26
467.36
Average bus bandwidth is 451 GB/s. The example also includes
nccl_no_ib.yaml
, which runs the same test over Ethernet for comparison.
Example 2: Fine-tune gpt-oss
The
gpt-oss fine-tuning recipes
run on a Together cluster as is:
git clone https://github.com/skypilot-org/skypilot.git
cd skypilot/llm/gpt-oss-finetuning
LoRA on gpt-oss-20b is the smallest configuration, on two H100s:
sky launch -c gpt-oss-20b-lora gpt-oss-20b-lora.yaml --infra k8s
The same directory scales to a full fine-tune of gpt-oss-120b across four 8×H200 nodes:
sky launch -c gpt-oss-120b-sft gpt-oss-120b-sft.yaml --infra k8s
Four configurations ship in the recipe:
gpt-oss-20b-lora.yaml
(1 node, 2× H100)
gpt-oss-20b-sft.yaml
(1 node, 8× H100)
gpt-oss-120b-lora.yaml
(1 node, 8× H100)
gpt-oss-120b-sft.yaml
(4 nodes, 8× H200)
These recipes download weights from Hugging Face on every node. On Together GPU Clusters, Together Storage Accelerator (TSA) can cache model downloads inside the cluster, so repeat downloads don't go back to Hugging Face. See the
TSA docs
for setup.
Each recipe writes checkpoints to
/checkpoints
and resumes from them. To keep checkpoints after the cluster is gone, mount a bucket or a Together shared volume at that path, as described in the
SkyPilot volumes docs
.
Monitor a run with
sky status
and
sky logs <cluster-name>
, and release the GPUs with
sky down <cluster-name>
.
Example 3: Batch inference with SkyPilot Pools
Batch jobs such as offline inference, evals, and data processing often spend as much time setting up as computing. A
SkyPilot Pool
keeps a set of workers ready, with libraries installed and the model downloaded, and hands them jobs from a queue. There is no container image to build, and no setup to repeat for every job.
This example
classifies IMDB movie reviews with gpt-oss-20b on vLLM. Create a pool of two H100 workers:
cd skypilot/examples/pools_batch_inference
sky jobs pool apply -p text-classify pool.yaml
Then split the dataset into 10 jobs. SkyPilot runs them on the warm workers two at a time and queues the rest:
sky jobs launch -p text-classify --num-jobs 10 classify.yaml
sky jobs queue
Note that the example saves results to a cloud bucket by default. To keep them on the workers instead, follow the "no bucket" steps in its README. The same pool definition runs on any other cluster, and
sky jobs queue
shows jobs from all of them in one place. On Together GPU Clusters, Together Storage Accelerator (TSA) can cache model downloads inside the cluster, so new workers don’t download it from Hugging Face again.
Release the GPUs with
sky jobs pool down text-classify
.
Get started in minutes
For teams running large GPU fleets,
SkyPilot Platform
adds a managed control plane with team and quota management, SSO and RBAC, and high availability.
Documentation
