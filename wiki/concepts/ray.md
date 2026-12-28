---
title: "Ray (distributed computing framework)"
created: 2026-07-19
updated: 2026-12-28
type: concept
tags:
  - architecture
  - infrastructure
  - developer-tooling
sources:
  - raw/articles/anyscale.com--blog-building-highly-available-and-scalable-online-applicati--7faef8c2.md
  - raw/articles/anyscale.com--blog-online-resource-allocation-with-ray-at-ant-group--487de159.md
  - raw/articles/anyscale.com--blog-end-to-end-llm-workflows-guide--80bcda55.md
  - raw/articles/anyscale.com--blog-ray-1-13-large-scale-dataset-shuffle-ray-serve-deployme--5e0d09c3.md
  - raw/articles/anyscale.com--blog-multi-model-composition-with-ray-serve-deployment-graph--ed7cae4f.md
related:
  - entities/anyscale
  - concepts/ml-training-infrastructure
---

# Ray

Ray is an open-source distributed computing framework for Python, originally developed at UC Berkeley's RISELab. It provides a simple API for scaling Python applications from a laptop to a cluster.

## Core Abstractions

### Tasks (Stateless)
```python
@ray.remote
def compute(x):
    return x * x

futures = [compute.remote(i) for i in range(100)]
results = ray.get(futures)
```

### Actors (Stateful)
```python
@ray.remote
class Counter:
    def __init__(self):
        self.value = 0
    def increment(self):
        self.value += 1
        return self.value
```

### Placement Groups
Resource-aware scheduling for co-locating related tasks on specific node types (e.g., GPU machines for LP solvers).

## Key Components

| Component | Purpose |
|-----------|---------|
| **Ray Core** | Task/actor API, distributed scheduler |
| **Ray Serve** | Model serving with batching, composition |
| **Ray Train** | Distributed training (PyTorch, TensorFlow) |
| **Ray Tune** | Hyperparameter optimization |
| **Ray Data** | Distributed data processing |
| **RLlib** | Reinforcement learning at scale |

## Production Scale: Ant Group

[[entities/anyscale|Anyscale]] and Ant Group demonstrated Ray at massive scale:
- **Ant Ray Serving**: 60,000 cores, 5,000 nodes
- **Online resource allocation**: 6,000+ cores for LP-based optimization
- **SLA**: 99.99% availability
- **Event**: Double Eleven (11.11) — world's largest online shopping event

### Architecture Pattern
The Ant Group deployment uses a three-tier computation model:
1. **Online**: Synchronous RPC, ms-level latency (user-facing)
2. **Nearline**: Real-time planning, seconds-level (LP solving)
3. **Offline**: Flow estimation, minutes-level (historical data)

This pattern enables real-time decision-making with LP duality — dual variables computed offline/nearline serve as fast parameters for online reranking.

## Ray 1.13 (August 2026)

Anyscale released **Ray 1.13** with:

- **Scalable shuffle in Ray Datasets (alpha)**: improved support for shuffling terabyte-scale and larger datasets (`random_shuffle`/`sort` via a new shuffle algorithm)
- **Ray Serve Deployment Graph API**: performance fixes and enhancements, approaching beta
- **KubeRay autoscaling**: stabilization (alpha)
- **Usage stats data collection**: now on by default

### Ray Serve Deployment Graph API

The Deployment Graph API (alpha) allows developers to build scalable inference serving pipelines as **directed acyclic graphs (DAGs)** defined Python-natively (vs. handwritten YAML in other frameworks). Supports:

- **Model chains** — sequential pipelines of models
- **Fan-out / ensemble** — parallel model composition
- **Dynamic dispatch** — request-routing between models
- Node-independent scaling (each graph node scales separately)
- Ray 2.0 plans a unified DAG API

## Why Ray for ML Infrastructure

- **Unified API**: Same framework for training, serving, and data processing
- **Python-native**: No need to learn new languages or DSLs
- **Heterogeneous**: CPU, GPU, mixed workloads on same cluster
- **Fault tolerance**: Automatic task retry, actor reconstruction
- **Ecosystem**: Deep integration with PyTorch, HuggingFace, scikit-learn

## End-to-end LLM Workflows on Ray (Dec 2026)

Anyscale's 1,464-line practical guide (Dec 2026) is a code-complete recipe for running the full LLM lifecycle on Ray + Anyscale: **data preprocessing → fine-tuning → evaluation → serving**, executed entirely on free Anyscale credits (~90 min total). The four-workload pipeline:

- **Data preprocessing**: load a dataset (e.g. a celebrity corpus) as a **Ray Dataset**, map a prompt-formatting function across partitions for **distributed preprocessing**, write train/val splits to cloud storage for reuse downstream.
- **Fine-tuning**: **LoRA or full-parameter** tuning with distributed-training optimizations via a Ray Foundation config (model, train/val paths, context length, GPU count, epochs; `max_length` padding for worst-case profiling), submitted as a Ray Job with a compute config YAML. Anyscale Endpoints offers an OpenAI-compatible finetuning API path as well.
- **Evaluation**: **batch inference** with the tuned adapters to generate outputs for eval — the same Ray Dataset map pattern reused for offline scoring.
- **Serving**: production serving with **autoscaling and hot LoRA-adapter swapping** — multiple fine-tuned variants behind one deployment.

The guide's value for this wiki is as the **textbook reference for Ray-based fine-tuning pipelines** — the previously documented Ray material here covers distributed APIs, RL substrate, and production deployments (Ant Group, Coinbase, Grab) but not the fine-tune lifecycle as a composable workflow. Companion: [[entities/anyscale]] (Made With ML course, same-day launch).

Source: [[raw/articles/anyscale.com--blog-end-to-end-llm-workflows-guide--80bcda55.md]] (anyscale.com, Dec 2026)

## Sources

- "Building Highly Available and Scalable Online Applications on Ray at Ant Group" — [[raw/articles/anyscale.com--blog-building-highly-available-and-scalable-online-applicati--7faef8c2.md]]
- "Online Resource Allocation with Ray at Ant Group" — [[raw/articles/anyscale.com--blog-online-resource-allocation-with-ray-at-ant-group--487de159.md]]
