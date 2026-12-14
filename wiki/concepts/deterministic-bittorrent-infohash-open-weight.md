---
title: "Deterministic BitTorrent Infohashes for Open-Weight Models"
created: 2026-12-14
updated: 2026-12-14
type: concept
tags: [open-weight, model-distribution, p2p, distributed-systems, model-supply-chain, digital-preservation]
sources:
  - raw/articles/2026-12-14_github_pirateface-bittorrent-infohash-spec--316501aaaab55994.md
  - https://github.com/pirateface/pirateface_cli/blob/main/docs/PACKING_SPEC.md
  - "HN: https://news.ycombinator.com/item?id=50876782 (302p/42c, 2026-12-13)"
confidence: medium-high
---

# Deterministic BitTorrent Infohashes for Open-Weight Models

**Pirateface** is a small open-source tool (`uv tool install pirateface`, seed with `pirateface seed --budget 10GiB`) and, more importantly, a **packing standard** that makes *independent* tools produce the *byte-identical* BitTorrent torrent — and therefore the same infohash — from the same model folder. It reached wide attention via a 302-point HN thread on 2026-12-13. Its purpose is to fix a concrete failure mode in P2P distribution of open-weight models: **swarm fragmentation**.

## The problem it solves

A torrent is identified by its **infohash** — a hash of the torrent's `info` dictionary. BitTorrent Enhancement Proposals **BEP 47** (padding files) and **BEP 52** (BitTorrent v2) deliberately leave room for implementation choices inside `info`: piece size, file order, pad-file names, and layout. Two fully BEP-compliant packers can therefore turn the *same* model folder into *different* infohashes. Because **peers on one infohash never discover peers on another**, the swarm silently splits and each half ends up with fewer seeders — exactly the seeder scarcity that makes multi-terabyte model downloads slow or unavailable.

This is the coordination problem that makes [[concepts/openface-open-source-ai-archive]]-style P2P archives fragile: without canonical packing, everyone seeds a *different* torrent and no single swarm gets critical mass. Pirateface attacks the root cause by making the infohash deterministic.

## What the standard fixes

The spec pins every choice that feeds into `info`, so conformance is testable — the `info` dictionary must be **byte-identical** to the reference hybrid builder (`seed/hybrid.py @ e1c7dcc`):

- **Layout**: always a multi-file **hybrid torrent (v1 + v2)**, even for a single file.
- **File order**: paths sorted by raw UTF-8 bytes, one path component at a time.
- **Piece size**: computed from total size alone, ranging **256 KiB → 256 MiB**.
- **Padding**: with ≥2 files, BEP 47 zero-padding makes every file end on a piece edge.
- **v2 hashes**: each non-empty file gets a BEP 52 Merkle root built from 16 KiB blocks.
- **`info` dictionary**: exactly **six keys** — `file tree`, `files`, `meta version` (=`2`), `name`, `piece length`, `pieces` — in sorted order.

### Canonical bencoding & infohashes

Bencoding is canonicalized (integers with no leading zeros, dictionary keys sorted by raw UTF-8 bytes). The infohashes are computed over `bencode(info)` alone:

- **v1 (`btih`)**: `SHA-1(bencode(info))` — 40 lowercase hex.
- **v2 (`btmh`)**: `SHA-256(bencode(info))` — 64 lowercase hex; magnet URI uses `urn:btmh:1220<v2>`.

Crucially, fields *outside* `info` (`announce`, `announce-list`, `piece layers`, `url-list`) **never affect either infohash** — so trackers, webseeds, and announce URLs can differ per seeder without splitting the swarm. This is what lets many independent seeders cooperate on one canonical torrent while advertising different mirrors.

## Why it matters

- **Swarm consolidation.** One folder → one infohash → one swarm → maximal seeder count. For the open-weight ecosystem, where bandwidth and seeders are the bottleneck, this is a direct availability improvement.
- **Verifiable provenance anchor.** A deterministic infohash is a stable, content-derived identifier a catalog can pin: "this `btmh` *is* this model," auditable by any independent packer. Complements the SHA-256/Ed25519 verification chain in [[concepts/openface-open-source-ai-archive]] and the [[concepts/ai-supply-chain-security]] provenance problem.
- **Ecosystem alignment.** A reference implementation + conformance target is the prerequisite for HF-mirror and `HF_ENDPOINT`-drop-in designs to share a common identifier space.

## Caveats

- **Confidence: medium-high on spec, low on adoption.** Capture is the first-party `PACKING_SPEC.md` only; real-world uptake, the `pirateface` CLI's maturity, and whether OpenFace or HF tooling adopt `btmh` as the canonical id are unverified. The HN thread (42 comments) is not captured here.
- **v1 SHA-1 dependence.** Conformance still requires the SHA-1 `btih` for v1 compatibility; the security-critical anchor should be treated as the SHA-256 `btmh`, not the legacy `btih`.
- **`name` is inside `info`.** The root folder name changes both infohashes, so two seeders must agree on the folder name too — a small but real coordination footgun the standard mitigates by fixing naming rules.
- Determinism solves *fragmentation*, not *supply*: it does not add seeders, only ensures existing ones coalesce.

## Related

- [[concepts/openface-open-source-ai-archive]] — the P2P archive this kind of canonical packing underpins
- [[concepts/ai-supply-chain-security]] — provenance / tamper-evidence for distributed weights
- [[concepts/ai-slop]] — contrast: this strengthens the open-weight commons vs. quality degradation
