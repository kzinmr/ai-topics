---
title: "OpenFace - The Unstoppable Archive for Open-Source AI"
type: article
source: https://openface.co/
published: 2026-12-11
retrieved: 2026-12-11
sha256: a7737bd947110aafe0649ebe6972ef5c71391c95a0cabb1c1e25272e21f9477b
hn: https://news.ycombinator.com/item?id=50850418
---

OpenFace — The Unstoppable Archive for Open-Source AI 

 BEP-52 Merkle Verified · P2P + WebSeed · 0 Central Storage 

 The permanent archive for open-source AI. 

 Open models and datasets archived across BitTorrent v2 swarms, direct HTTP WebSeeds, and drop-in HF_ENDPOINT mirrors.

 Not a company, commercial product, or HF rival — an MIT-licensed open archive nobody controls and anyone can mirror.

 Seed Storage 
 Seed HF Cache 
 Install CLI 
 Pull & Seed 
 HF Proxy 

 docker run -d --name openface-seeder --restart unless-stopped -v openface-data:/data -p 6881:6881/tcp -p 6881:6881/udp -e STORAGE_BUDGET=250GB ghcr.io/openface-ai/openface-seeder:latest 
 Copy 

 Verified Archives 

 — 
 Real .torrent & SHA-256 

 Noah's Ark Catalog 

 — 
 Loading... 

 Live Swarm Seeders 

 — 
 Loading swarm... 

 Tier-0 Indexed Progress 
 — 

 × 
 / 

 Loading catalog... 
 Reset filters 

 All 
 Verified Ready 
 Needs Index 

 All Types 
 Models 
 Datasets 

 All Tiers 
 Tier 0 · Noah's Ark 
 Tier 1 · Ecosystem 
 Tier 2 · On-Demand 

 All Licenses 

 All Health 
 Endangered (<3) 
 Vulnerable (3–9) 
 Immortal (10+) 

 Sort: Priority & Verified 
 Sort: Search Relevance 
 Sort: Largest First 
 Sort: Smallest First 
 Sort: Most Seeded 
 Sort: Recently Updated 
 Sort: Name (A–Z) 

 Loading OpenFace Catalog... 

 — 

 Per page 

 25 
 50 
 100 

 SELF-HEALING STORAGE NETWORK 
 Swarm Health & Volunteer Seeding 
 Volunteer nodes continuously monitor which archived models have the fewest active copies and replicate them automatically within each operator's disk budget. 

 Storage Pledge Planner 
 Pick how much spare storage you want to allocate. Your node immediately seeds verified archives that fit and automatically grows into upcoming Tier-0 releases up to your disk cap. 

 50 GB 
 100 GB 
 500 GB 
 2 TB 
 20 TB (Full Ark) 

 Custom Budget 

 Region 

 global 
 us-east 
 us-west 
 eu-central 
 eu-north 
 ap-east 

 Calculating models matching your budget... 

 Docker (Recommended) 
 Native Binary 
 Existing Torrent Client 

 Auto-Healing Docker Seeder 
 Copy 

 Prefer automated setup? 
 Have your AI agent configure this node → 

 Priority Catalog Slice for Your Pledge 
 0 GB / 500 GB 

 FAST BY DEFAULT 
 Why Downloads Stay Fast — Even on Day 1 

 Hybrid BitTorrent v2 + HTTP WebSeeds + Exact File Alignment 

 WebSeed Floor on Day 1 
 Direct HTTP Fallback 
 Every archive embeds HTTP WebSeeds (upstream hubs and mirrors) so downloads run at full link speed even before P2P peers join. 

 Multi-Source Swarming 
 Scales with Demand 
 As developers, homelabs, and universities join a popular release, BitTorrent splits pieces across peers instead of bottlenecking one server. 

 Exact Per-File Alignment 
 Selective Downloads 
 BEP-52 piece alignment lets clients fetch config.json or a single shard immediately without pulling unrelated files. 

 Block-Level Integrity 
 SHA-256 Merkle Trees 
 Every 16 KiB block is cryptographically verified against upstream commits and signed witness manifests before touching disk. 

 DISTRIBUTED ARCHIVAL QUEUE 
 Archive Any Hugging Face Repository 
 Submit any public model or dataset URL. Volunteer openface worker nodes stream-hash every file through RAM (zero disk storage), verify upstream LFS SHA-256 digests, sign with Ed25519 witness keys, and publish the canonical .torrent . 

 Submit Repository 

 Hugging Face URL or Repository ID 

 Asset Type 

 Model 
 Dataset 

 Commit SHA or Branch 

 Enqueue for Permanent Archival 

 Run a Zero-Disk Witness Worker 
 Donate bandwidth without storing weights — hashes files in RAM and signs manifests with Ed25519. 

 Start Witness Worker 
 Copy 

 openface keygen --out witness.key
openface worker --api https://openface.co --sign-key witness.key --witness-id my-node 

 Live Archival Queue 
 Claimed atomically via POST /api/v1/archive/jobs/claim 

 0 jobs 

 Queue is clear. Submit any public Hugging Face repo on the left to enqueue it. 

 COMMUNITY INFRASTRUCTURE 
 Keep Open-Source AI Alive Forever 
 OpenFace hosts zero model binaries centrally so anyone can run a mirror, donate spare disk space, or share models they already have cached locally. 

 RECOMMENDED · 1-COMMAND AUTO-SEEDER 
 Contribute Spare Disk Space in 10 Seconds 
 Automatically adopts the most endangered Tier-0 models and datasets up to your strict STORAGE_BUDGET cap, seeds via built-in BitTorrent v2 + DHT + WebSeeds, and self-heals as the catalog grows. 

 Preview Models for Budget → 

 100 GB 
 250 GB 
 500 GB 
 2 TB 

 Docker (1 Command) 
 Native Binary (No Docker) 
 Existing Torrent Client 

 Auto-Healing Docker Seeder (Multi-Arch amd64/arm64) 
 Copy 

 AUTOMATED AGENT SETUP 
 Have Your AI Agent Set Up a Node for You 
 Using Hermes, Antigravity, Cursor, Codex, or any terminal agent? Copy this prompt—your agent will fetch the full setup guide at /agent-setup.txt , inspect your machine (Docker, disk budget, or existing Hugging Face cache), and configure the best contributor setup automatically. 

 Copy Agent Prompt 
 View /agent-setup.txt 

 Universal Prompt for Any AI Agent 
 Copy 

 Read https://openface.co/agent-setup.txt and set up an OpenFace contributor node on this machine. First inspect my OS, free disk space, Docker availability, and ~/.cache/huggingface/hub, recommend the best path and a safe STORAGE_BUDGET, confirm with me once, then install and verify it is actively seeding. 

 01 
 Seed Your Existing HF Cache 
 Already downloaded open weights via Hugging Face across one or multiple disks? Seed them via zero-copy symlinks using zero extra disk space — verifies LFS blob SHA-256s, matches both full and partial from_pretrained() caches into canonical swarms, and auto-submits healthy unindexed repos to the witness queue. 

 Live Zero-Copy Seed 
 Multiple Caches 
 Dry-Run Scan 

 Zero-Copy Live HF Cache Seeder 
 Copy 

 openface seed-hf-cache --seed 

 02 
 Launch an Independent Mirror 
 openface.co is completely forkable. Continuously mirror the full catalog JSONL and cryptographically verified .torrent blobs on any domain, university host, or Tor .onion . 

 Docker (1 Command) 
 Native Binary 

 Auto-Syncing Docker Mirror 
 Copy 

 docker run -d --name openface-mirror --restart unless-stopped \
 --security-opt no-new-privileges:true \
 -p 8080:8080 -v openface-mirror:/data \
 -e OPENFACE_UPSTREAM_MIRROR=https://openface.co \
 ghcr.io/openface-ai/openface-api:latest 

 03 
 Install the OpenFace CLI 
 SHA-256 verified static binaries for macOS, Linux, and Windows with parallel WebSeed pulls, native BitTorrent P2P/DHT, opt-in zero-copy auto-seeding ( openface seed on|off|status ), drop-in HF_ENDPOINT proxy, and HF cache seeding. 

 CLI Only 
 Full Suite (CLI + Seeder + API) 

 SHA-256 Verified Install Script 
 Copy 

 curl -fsSL https://openface.co/install.sh | sh 

 REFERENCE SELF-HOSTING FOOTPRINT 
 Why the Catalog Costs Almost Nothing to Run 
 Because openface.co stores only kilobyte-scale manifests and .torrent metadata, anyone can mirror the entire hub on a single modest VPS. 

 Catalog API + Web Gateway (single 4 vCPU VPS) ~$25–$35 / mo 
 Optional Public BEP-15 UDP Tracker ~$15 / mo 
 Petabyte Model Weight Storage & Egress $0 / mo (P2P + WebSeeds) 
 Core Gateway Baseline ~$40–$50 / mo 

 SUPPORT & PARTNERSHIPS 
 Contribute Infrastructure or Funding 
 No paywalls on open weights and no speculative tokens. Support OpenFace by seeding storage, mirroring on university networks, or funding core bandwidth. 

 MODEL · TIER 0 
 Repository
