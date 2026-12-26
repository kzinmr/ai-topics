# Blog Triage Patterns — 2026-12-25 (run_id 20261225T100046Z)

Batch: 18 candidates + 2 unsaved_articles. Result: 5 takes, 4 references, 11 skips. Archive 15 items.

## Modal Blog case-study cluster (8 articles, one source)

Blog-ingest pulled a full run of Modal customer case studies at `modal.com/customers/*`.
Treat Modal case studies as a cluster and evaluate each against `entities/modal-labs.md`,
which accumulates case studies as dated `##` sections (Sakana Namazu, Kepler, Decagon, etc.).

Key decisions:
- **Sakana Namazu** (`modal.com/customers/sakana-case-study`) → **reference**, NOT take.
  `entities/modal-labs.md` already has a full `## Sakana Namazu case study — NVFP4 + custom speculators (Oct 29, 2026)`
  section capturing every headline number (NVFP4 selective expert quantization, 23,040 experts,
  DFlash/DFlash2, acceptance length 3.51→5.01 +43%, p99 68s→52s, KV-aware router).
  `entities/sakana-ai.md` §13 also covers it. This is the "fresh/`sources`-rich page already captures it" case —
  grep the modal-labs section headings first; the 8.8KB raw is fully consumed. Downgrade to reference (bump updated + add source).
- **Physical Intelligence** (`...physical-intelligence...`) → **take** (`entities/physical-intelligence`).
  `concepts/vla-models.md` wikilinks `[[entities/physical-intelligence]]` but the file does NOT exist — RED LINK.
  Concrete new data: QUIC-over-UDP portal + STUN/NAT hole-punching (Rust), ~10-15ms overhead, Modal Volumes
  checkpoint load <30s, region-pinned inference. Red link in an authoritative concept page = greenfield take.
- **Runway Characters** (`...runway-chooses-modal...`) → **take** (`entities/runwayml`). Red link + zero coverage
  of GWM-1 / Runway Characters / Modal pairing. Official announcement, 30-day PoC→prod, RDMA multi-node in one line.
- **Legora** (2,000 parallel agent evals) → **take** (`concepts/agentic-evaluation`). Agent-harness hill-climbing,
  BAR benchmark, 30% cost cut via smarter compaction. Zero "legora" hits wiki-wide.
- **Applied Compute** (RL) → **take** (`entities/applied-compute`). NOTE: distinct from existing
  `entities/applied-intuition.md` (similar name, different company). "Specific Intelligence" thesis, DoorDash/Cognition.
- **TypeSafe AI / Jev** → **reference** (`entities/typesafe-ai` is L3, only launch-scale ops facts missing).
- **Botika**, **Markov Robotics** → **reference** (modal-labs adjacent; not entity-page-worthy yet).

## Red-link discovery recipe

When a concept page wikilinks an entity that may not exist, ALWAYS `find entities -iname "*name*"` —
`search_files target=files` returns 0 for both "absent" AND "exists but keyword not in content".
Here `[[entities/physical-intelligence]]` and `[[entities/runwayml]]` were referenced by
`concepts/vla-models.md` / others but the files were absent → reliable greenfield take signal.
Beware `entities/pi.md` (pi-coding-agent) is a DIFFERENT entity from Physical Intelligence.

## Thin Gary Marcus raw → skip

`garymarcus.substack.com--p-watch-the-watch` raw is 21 lines / 837B — only the intro survives
(Claude-generated double-sided-watch teardown shared by Daniela Amodei; Self/Popov spotted errors).
No substantive claim/data in the body → not enough to enrich `entities/gary-marcus.md` (L3, updated 12-23).
Skip despite Marcus being a tracked critic. Title-only decisions are forbidden, but body-read confirmed
the raw has no enrichable content.

## Unsaved articles

Both unsaved items (Simon Willison dbshare.town Datasette Advent; LWN [$] 7.5 merge window) → skip,
`body_excerpt: "（unsaved_articles — 本文抽出不可）"`. Neither is on a plain curleable path worth rescuing
(the LWN one is paywalled/[$]; the Willison one is a lightweight tool intro). Do not force a take.
