---
title: "Brendan Hogan (@brendanh0gan) — Prime Intellect applied researcher, nanoGPT speedrun record holder"
type: concept
created: 2026-04-25
updated: 2026-12-17
tags:
  - person
  - open-source
  - nanogpt-speedrun
  - ml-research
  - reinforcement-learning
aliases:
  - brendanh0gan
  - Brendan Hogan
  - brendanhogan
sources:
  - https://x.com/brendanh0gan
  - https://github.com/brendanhogan
  - https://github.com/KellerJordan/modded-nanogpt
  - wiki/entities/grad.md
---

# Brendan Hogan (@brendanh0gan)

> **Identity resolved 2026-12-17.** `@brendanh0gan` on X is **"Brendan Hogan"** (X display name), applied researcher at **Prime Intellect**, previously **Morgan Stanley** and **Cornell**. GitHub: [`brendanhogan`](https://github.com/brendanhogan) (bio: "Applied Research @ Prime Intellect / PhD Cornell University", location NYC, links to X `@brendanh0gan`). The "Brendan Rappazzo" name in the modded-nanogpt BibTeX citation is most likely a **citation-entry error** for Brendan Hogan — the same handle appears in both places, and no independent "Brendan Rappazzo" profile exists (see Identity Status below).

**brendanh0gan** is a contributor to the **nanoGPT speedrun** (KellerJordan/modded-nanogpt)
credited with one of the largest single architectural jumps in the record history: the
**U-net pattern skip connections + double learning rate** record.

## Identity / Profiles

| | |
|---|---|
| **X/Twitter** | [@brendanh0gan](https://x.com/brendanh0gan) — "applied research @primeintellect // prev @morganstanley +@cornell", location NYC; ~4.9k followers (verified via X API, 2026-12-17) |
| **GitHub** | [brendanhogan](https://github.com/brendanhogan) — bio "Applied Research @ Prime Intellect / PhD Cornell University"; 36 public repos |
| **Employer** | Prime Intellect (applied research) — same team as fellow speedrun contributor [[entities/grad\|Fares Obeid / @Grad62304977]] |
| **Prior** | Morgan Stanley; Cornell (PhD per GitHub bio) |

## Credited Records

From the official modded-nanogpt record table (track 1 short, 8×H100, target val loss 3.28):

| Record | Time | Change | Date | Credits |
|--------|------|--------|------|---------|
| **#11** | **7.2 min** (from 7.8) | [U-net pattern skip connections & double lr](https://x.com/kellerjordan0/status/1856053121103093922) | 2024-11-10 | **@brendanh0gan** |
| #20 | 2.992 min (first sub-3-minute run) | Merged QKV weights, long-short attention, attention scale, lower Adam epsilon, batched Muon | 2025-01-16 | @leloykun, @fernbear, @YouJiacheng, **@brendanh0gan**, @scottjmaddox, @Grad62304977 |

Keller Jordan's record-#11 announcement tweet (fetched via X API, 2026-12-17) states
verbatim: *"New NanoGPT training speed record: 3.28 FineWeb val loss in 7.23 minutes on
8xH100 ... Added U-net-like connectivity pattern; Doubled learning rate. This record is
by @brendanh0gan."*

The U-net trick — adding skip connections from early layers to later layers in a U-net
pattern — was later extended by others (record #15: "U-net pattern value embeddings",
@leloykun/@YouJiacheng, 3.95 min), making it one of the most reproduced ideas in the
run's history.

He is also listed among the ten authors of the formal citation for the project:
"Keller Jordan, Jeremy Bernstein, **Brendan Rappazzo**, @fernbear.bsky.social, Boza
Vlado, Jiacheng You, Franz Cesista, Braden Koszarsky, and @Grad62304977.
modded-nanogpt: Speedrunning the NanoGPT baseline. 2024."

## Identity Status

- **Confirmed**: X `@brendanh0gan` (display name "Brendan Hogan") ↔ GitHub
  `brendanhogan` cross-link each other; both state Prime Intellect / Cornell /
  Morgan Stanley. Checked 2026-12-17 via X API v2 (`/2/users/by/username/brendanh0gan`)
  and GitHub API.
- **"Brendan Rappazzo" (modded-nanogpt citation)**: no independent public profile
  confirms this name↔handle mapping. Given the identical handle and near-identical
  first name, the leading hypothesis is a stale/incorrect BibTeX author field. Treat
  "Brendan Hogan" as the verified identity and "Rappazzo" as an unresolved citation
  artifact.
- GitHub handle `brendanh0gan` returns **404** (confirmed again 2026-12-17) — the
  speedrun handle was never a GitHub account; `brendanhogan` is his GitHub.

## Open Questions

- Dissertation topic / publications at Cornell (no publication list found under this
  name from wiki sources; check DBLP/Scholar when a search tool is available).
- Individual technical notes behind the double-LR discovery — see the record #11 log
  in `records/track_1_short/2024-11-10_UNetDoubleLr/`.

## Related Pages

- [[concepts/jxbz]] — Jeremy Bernstein, Muon co-creator, fellow contributor
- [[concepts/bozavlado]] — Vlado Boza, fellow contributor (identity also resolved 2026-12-17)
- [[entities/grad]] — Fares Obeid, fellow contributor and Prime Intellect colleague
- [[concepts/aurora-optimizer]] — downstream Muon follow-up
