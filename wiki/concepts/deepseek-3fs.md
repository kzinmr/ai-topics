---
title: "DeepSeek 3FS (Fire-Flyer File System)"
type: concept
created: 2026-12-21
updated: 2026-12-21
confidence: high
tags:
  - deepseek
  - ai-infrastructure
  - storage
  - object-storage
  - kv-cache
  - distributed-systems
  - open-source
  - hn-popular
sources:
  - raw/articles/2026-12-21_deepseek-3fs-distributed-filesystem.md
related:
  - "[[concepts/kv-cache]]"
  - "[[entities/deepseek]]"
---

# DeepSeek 3FS (Fire-Flyer File System)

DeepSeek open-sourced its AI-workload storage layer: **3FS is a high-performance distributed file system built for training and inference**, leveraging fleets of SSDs over RDMA networks (MIT license, 11.3k stars; HN 50979897, 285 pts, Dec 20 2026).

## Architecture

- **Disaggregated design** combines the aggregate throughput of thousands of SSDs and the network bandwidth of hundreds of storage nodes, accessed locality-obliviously.
- **Strong consistency** via Chain Replication with Apportioned Queries (CRAQ).
- **Stateless metadata service** over a transactional KV store (e.g. FoundationDB); a plain POSIX-style file interface plus FUSE and USRBIO (user-space ring-based I/O), and native filesystem/blob clients that skip FUSE entirely.

## AI-specific workloads

| Workload | What 3FS removes |
|---|---|
| Data preparation | directory-structure management for pipeline intermediates |
| Dataloaders | prefetching/shuffling — random access to samples across compute nodes |
| Checkpointing | throughput ceiling on parallel checkpoint writes |
| **KVCache for inference** | DRAM-based caching cost — a capacity-cheaper, higher-throughput store |

## vnext: erasure coding + dedicated KVCache client

The vnext branch (the HN trigger) adds **erasure coding** and a **dedicated KVCache client** that talks to the storage service directly through its chunk API instead of storing cache blocks as regular files — the storage side of the [[concepts/kv-cache]] memory-wall problem, and a signal that DeepSeek is packaging its Fire-Flyer training-infra stack piecewise as open source.

## Related

- [[concepts/kv-cache]] — the inference caching layer 3FS targets
- [[entities/deepseek]] — the lab's open-sourcing pattern (models → infra)
- [[concepts/infrastructure-noise]] — the AI-infra reliability context 3FS operates in

## Sources

- raw/articles/2026-12-21_deepseek-3fs-distributed-filesystem.md (github.com/deepseek-ai/3fs, Dec 2026)
- HN: https://news.ycombinator.com/item?id=50979897
