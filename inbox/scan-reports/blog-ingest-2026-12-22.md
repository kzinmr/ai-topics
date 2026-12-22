# Blog Ingest Scan Report — 2026-12-22

**Job**: `blog-ingest` (no_agent script + agent recovery stage)
**Run ID**: 20261222T100053Z
**Scanned**: 67 total_new / 20 candidate blog articles
**Saved by script**: 19 · **Recovered by agent**: 1 · **Remaining unsaved**: 0

> Note: `scan.blogs_scanned=0` with a populated article list is the known blogwatcher reporting quirk — not a failed scan.

## High AI-relevance items (script-saved → for blog-triage)

| Title | Blog | Raw path (tail) |
|---|---|---|
| Claude 5.6 Sonnet and Opus, provided Anthropic will let them work for you | simonwillison.net | `simonwillison.net--2026-dec-21-claude-5-6--43fee926.md` |
| A quote from Artificial Analysis | simonwillison.net | `simonwillison.net--2026-dec-21-artificial-analysis--bbe03a00.md` |
| Pay me nine figures and nobody gets hurt | garymarcus.substack.com | `garymarcus.substack.com--p-pay-me-nine-figures-and-nobody-gets--eaabd7fa.md` |
| Together AI adds native SkyPilot support for GPU Clusters | Together AI Blog | `together.ai--blog-skypilot-gpu-clusters--9eca01a1.md` |
| Alleged ShinyHunters Members Indicted as Murder-for-Hire Details Emerge | krebsonsecurity.com | `krebsonsecurity.com--2026-12-alleged-shinyhunters-members-indicted-as-murder-for---e7069175.md` |
| 2026 was another great year for this blog | seangoedecke.com | `seangoedecke.com--2026-wrapup--86a60dc1.md` |
| Weekly Update 535: Live From Oslo With Stefán | troyhunt.com | `troyhunt.com--weekly-update-535--06676dce.md` |

## Recovered by agent (1)

| Title | Blog | Outcome |
|---|---|---|
| Datasette Files (Datasette Advent Day 21) | simonwillison.net | Saved. Short link-blog (script drops non-`<article>` link beats). `datasette-files` plugin: file storage in BLOB table / filesystem / S3 via `datasette-files-s3`; attach files to rows or auto-populate a table per uploaded batch; Datasette Lite preview. AI-adjacent (Datasette tooling). `recovered_by_agent: True`. |

## Low-relevance / noise (script-saved, safe to archive raw-only)

- 4× Raymond Chen Old New Thing posts (point clustering, MMC snap-in XML, native font control, top-level keyboard interception) — Windows internals, no AI relevance.
- Shape vs Position (johndcook.com) — math.
- What's that file on your computer? (idiallo.com) — general tech.
- Gadget Review: Cheap ZigBee Presence Detector (shkspr.mobi) — hardware.
- The biggest CRT ever made: Sony's PVM-4300 (dfarq.homeip.net) — retro hardware.
- A Link To Links About Links (blog.jim-nielsen.com) — link post.
- Queue: Your New Contacts App (daringfireball sponsor) + @atrupar Bluesky Newsmax clip — DF link posts, no AI relevance.
- Did Google Just Find The Limits Of Its Power? (tedium.co) — Google/FTC antitrust history, weak AI relevance.

## Downstream handoff to blog-triage

- Checkpoint `latest.json` now has 20 saved / 0 unsaved; recovered file marked `recovered_by_agent: True`. Archive mirrored.
- Coverage-check suggestions for triage:
  - **Claude 5.6 / Opus 5.6 release + Anthropic pretraining-research block** (the lead story): likely warrants a new `events/claude-opus-5-6-sonnet-5-6-release-dec-2026.md` (compare with existing `events/claude-opus-5-5-gpt-6-release-sep-2026.md`) and an enrichment of `entities/anthropic.md` (McCandlish RSI / compute-multiplier rationale, MITNC-1.0 "MIT + NO CLAUDE" license backlash, Chenyan Xiong academic boycott).
  - **Artificial Analysis quote**: Opus 5.6 (max) = 65 Intelligence Index (+3 vs Fable 5.2, +10 vs Opus 5.5), <half the Cost-per-Task of Fable 5.2 — feeds `concepts/ai-benchmarks/artificial-analysis-intelligence-index` (verify slug) and the event page.
  - **Gary Marcus** companion piece on the same Anthropic block (secondary source).
  - **Together AI × SkyPilot**: enrich `entities/together-ai.md` + `entities/skypilot.md` if present (native SkyPilot support, H100→B300, InfiniBand, managed k8s/Slurm, preemptible 50% discount).
  - **ShinyHunters indictment**: security news; consider `entities/shinyhunters.md` if one exists, else reference-only.
  - **Sean Goedecke 2026 wrapup**: author-year recap; minor enrichment to `entities/sean-goedecke.md` if it exists (top-5 posts, "LLMs reward expertise", left-wing-case-for-AI series).
