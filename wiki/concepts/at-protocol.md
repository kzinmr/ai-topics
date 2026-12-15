---
title: "AT Protocol"
type: concept
aliases:
  - at-protocol
  - atproto
created: 2026-04-25
updated: 2026-12-15
tags:
  - concept
  - protocol
  - distributed-systems
sources:
  - raw/articles/simonwillison.net--2026-dec-9-dbshare-town--7016ac87.md
  - raw/articles/simonwillison.net--2026-dec-1-at-protocol-spaces--cb064910.md
related:
  - "[[concepts/datasette-llm]]"
  - "[[entities/simon-willison]]"
status: enriched
---

# AT Protocol

**AT Protocol** (Authenticated Transfer Protocol) is the open standard and decentralized network underlying Bluesky. It is mostly used for social-media posts, images, and videos, but its underlying **PDS (Personal Data Server)** mechanism can host arbitrary file types, and the protocol actively supports experimentation with new formats. This makes it a general-purpose, content-addressed data-publication substrate rather than only a social graph — an angle that has become more interesting as the protocol gained private-data capabilities.

## Data model: PDS, blobs, DIDs, CIDs

Data lives on your own PDS (`bsky.social` being the most popular host). Files are addressed by a stable, content-addressed URL built from three parts:

- **`did=`** — your decentralized identity (`did:plc:...`),
- **`cid=`** — a content hash of the blob (immutable, stable),
- **`name=`** — an optional filename hint.

A blob is retrieved via an XRPC endpoint such as `com.atproto.sync.getBlob`. Because the address is content-hashed, a published file is stable and mirrorable across the network.

## Spaces (public beta, Dec 1, 2026): private / selectively-shared data

Until late 2026 everything published on AT Protocol was public and extensively mirrored. The **Spaces** public beta (entered Dec 1, 2026) introduces private and selectively-shared data: data still lives on your PDS but can be attached to a "space" — a group other users can join, which then grants them read permission. Willison read Spaces as "more of a platform to build things on than an end-user feature."

## dbshare.town: SQLite databases on AT Protocol (Dec 9, 2026)

**dbshare.town** by Alex Garcia is a platform that stores **public SQLite database files directly on your PDS**, with private databases supported through Spaces. A shared database exposes an "Open in Datasette Lite" link that points Datasette at the PDS blob URL — so a SQLite dataset published via AT Protocol becomes queryable through Datasette without any central hosting. Willison's own example shared the NYC squirrel census as a SQLite DB (decoded blob URL stored under his own DID/CID). This is the concrete demonstration that AT Protocol is emerging as a decentralized publishing substrate for structured data, not just social posts — and it stitches together two recurring Willison threads (Datasette, see [[concepts/datasette-llm]]; decentralized protocols).

## AI Dublin Protocol: safety artifacts + AT-Proto auth (Dec 12, 2026)

OpenAI and Anthropic announced the **AI Dublin Protocol**, an open standard for publishing signed, verifiable AI-safety/transparency artifacts on AT-Protocol infrastructure — see [[concepts/ai-dublin-protocol]]. Willison's contemporaneous Datasette Advent posts show the same identity substrate from the developer side: **datasette-auth-atproto** implements "Sign in with Bluesky" (AT-Proto handle as the login identifier, "a lot like OpenAI" per Willison, and **zero setup** versus GitHub/Google OAuth dashboard configuration). Together the two threads mark AT Protocol's expansion from social publishing (Spaces, dbshare.town) into *verifiable institutional attestation* and *commodity authentication*.

## Related Pages

- [[concepts/datasette-llm]] — the SQLite/Datasette side of the dbshare.town integration
- [[entities/simon-willison]] — primary chronicler of both Spaces and dbshare.town
- [[concepts/webmcp-protocol]] — adjacent decentralized/agent protocol standardization thread

## Sources

- https://simonwillison.net/2026/Dec/9/dbshare-town/ (raw: `raw/articles/simonwillison.net--2026-dec-9-dbshare-town--7016ac87.md`)
- https://simonwillison.net/2026/Dec/1/at-protocol-spaces/ (Spaces public beta)
