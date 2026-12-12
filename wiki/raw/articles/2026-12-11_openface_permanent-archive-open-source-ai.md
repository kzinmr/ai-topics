---
source_url: https://openface.co/
title: "OpenFace — The Permanent Archive for Open-Source AI"
date: unknown (site; HN 2026-12-11)
date_ingested: 2026-12-12
type: product-landing
license: MIT, non-commercial
hn: https://news.ycombinator.com/item?id=50850418 (957p/196c, 2026-12-11)
---

# OpenFace — The Permanent Archive for Open-Source AI

Tagline: *"The permanent archive for open-source AI."* MIT-licensed, non-commercial, zero central storage — anyone can mirror it.

## What it is

A decentralized, P2P preservation layer for open models and open datasets. Models/datasets are preserved across:
- **BitTorrent v2 swarms** (with real `.torrent` files + SHA-256 verification)
- **HTTP WebSeeds**
- **drop-in `HF_ENDPOINT` mirrors** (so existing Hugging Face tooling can pull from OpenFace transparently)

No central storage of model binaries. Only metadata is centrally hosted (~$40–50/mo VPS baseline; $0/mo weight storage via P2P + WebSeeds). No paywalls, no tokens.

## Key features (from landing page)

- **Browse catalog**: Models, Datasets, Multimodal, GGUF Quants, Endangered Tier-0, Verified Archives. Catalog is a downloadable JSONL snapshot + `.torrent` index.
- **Pull & verify**: `openface pull Qwen/Qwen3-0.6B-FP8 --seed` — SHA-256 verified multi-source downloads via BitTorrent + HTTP WebSeeds.
- **Seed spare disk or HF cache**: `openface seed-hf-cache --seed` — auto-adopt endangered Tier-0 archives up to your disk cap, or seed existing HF weights with zero extra disk.
- **Run an independent mirror**: `openface-api --upstream-mirror https://openface.co` — sync the full catalog on any small VPS or Tor `.onion`.
- **Archive a Hugging Face repository**: paste a public model/dataset URL; "witness workers" stream-hash files in RAM (zero disk), verify upstream SHA-256s, sign with Ed25519, and publish the canonical `.torrent`.

## Priority & health tiers

- **Priority tiers**: Tier 0 · Noah's Ark, Tier 1 · Ecosystem, Tier 2 · Community.
- **Swarm health** by active-copy count: Endangered (<3), Vulnerable (3–9), Immortal (10+).
- Volunteer nodes monitor replication across the catalog and automatically seed the most endangered archives within their disk cap ("Endangered Tier-0" / "Storage Pledge Simulator" / "Auto-Healing Docker Seeder").
- Formats tracked: Safetensors, GGUF, Parquet, Multimodal. Archive size buckets: <10 GB, 10–50 GB, 50–250 GB, 250 GB+.

## Infrastructure / mirrors

- Primary (Helsinki): `openface.co`
- Mirrors: `us.mirror.openface.co` (Chicago), `nl.mirror.openface.co` (Amsterdam), `se.mirror.openface.co` (Stockholm)
- Tor v3 mirror (EU) — zero-DNS access
- UDP tracker (BEP-15): `udp://tracker.openface.co:6969/announce`
- GitHub repo + Donate/Sponsor + Takedown + API + Snapshot pages
- Participation modes: pull client, volunteer seeder, independent mirror, witness worker, AI Agent Setup

## Caveats

- Landing-page capture only; catalog, swarm telemetry, and live stats load via JS and were NOT captured. No provenance info on who operates OpenFace (no operator/author name visible on the landing page).
- Confidence: medium on feature set (first-party landing copy); low on operational durability (who funds the VPS, governance of the "Archive a HF repository" witness pipeline, abuse/takedown policy) — these are not disclosed on the page.
- HN (957p, 2026-12-11) signals strong community interest; the centralization/durability/trustworthiness of an HF-replacement archive and the legal status of redistributing weights are the obvious open questions the thread likely raised (not captured here).
