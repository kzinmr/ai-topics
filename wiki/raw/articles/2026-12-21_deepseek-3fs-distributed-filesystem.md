---
title: "3FS: High Performance Distributed Filesystem (deepseek-ai, vnext with erasure coding + KVCache client)"
date: 2026-12-20
type: article
source: https://github.com/deepseek-ai/3fs
fetched: 2026-12-21
sha256: f5c8ebea93505456a7c90cacf3789889247c802e179e5b6cc9d933b975e0f6f7
---

# 3FS: High Performance Distributed Filesystem (deepseek-ai)

Source: https://github.com/deepseek-ai/3fs (HN 50979897, 285 pts, Dec 20 2026; 11.3k stars, 1.2k forks, MIT license)

Fire-Flyer File System (3FS) is a high-performance distributed file system designed to address the challenges of AI training and inference workloads. It leverages modern SSDs and RDMA networks to provide a shared storage layer.

## vnext branch (new in this HN cycle)

"Compared with main, this vnext branch adds erasure coding (EC) support and a dedicated KVCache client. Whereas KVCache was previously stored as regular files, the new client accesses the storage service directly via its chunk API." Repo topics: ai-infra, distributed-file-system, erasure-coding, kvcache, rdma.

## Architecture highlights (README)

- Disaggregated Architecture: combines the throughput of thousands of SSDs and the network bandwidth of hundreds of storage nodes; locality-oblivious access to storage resources.
- Strong Consistency: Chain Replication with Apportioned Queries (CRAQ).
- File Interfaces: stateless metadata services backed by a transactional key-value store (e.g. FoundationDB); standard POSIX-style file interface.
- High-Performance I/O: FUSE and USRBIO (user-space ring-based I/O), plus native filesystem and blob clients without a FUSE mount.

## Workloads

- Data Preparation: hierarchical directory structures for analytics pipeline outputs.
- Dataloaders: eliminates prefetching/shuffling by enabling random access to training samples across compute nodes.
- Checkpointing: high-throughput parallel checkpointing for large-scale training.
- KVCache for Inference: cost-effective alternative to DRAM-based caching, high throughput and much larger capacity.

## HN discussion (item 50979897, 285 pts)

Thread: 33 substantive comments mined — general enthusiasm about DeepSeek open-sourcing its AI-infra storage stack alongside its model releases.
