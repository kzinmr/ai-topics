# Weekly graph analysis run notes — 2027-01-01

WoW row (vs 2026-12-25): pages 3,768→3,833 (+65); genuine orphans 1→1 (both sibling-WIP, deferred);
genuine dup forks 0→0; real broken refs 3,282→3,217 (−65); stale 2,534→2,542 (+8, flat baseline);
tag violations 0→1 (all on the same sibling-WIP file, deferred).

## Verified false positives this run
- Raw orphans 519 → **1 genuine** (`concepts/cache-aware-compaction`, 100L, created 2026-12-29/01-01 by
  sibling newsletter pipeline, still UNTRACKED in git, well-formed 4 out-links). **DEFERRED** to owning
  pipeline (do NOT git add — sibling WIP). The other 518 = basename-collision refs + redirect stubs + hub/log/schema.
- Dup groups: report 19, resolver basename-grouping 86 — ALL benign, 4 families: (1) redirect stubs
  (eugene-yan/giles-thomas/lilian-weng/martin-fowler/samuelcolvin each ~12-18L → rich 200-397L twin;
  anthropic/openai concepts 16L → entities; dspyrlm 19L→dspy-rlm 700L); (2) entity↔concept namespace
  splits (cline/omnara/qwen); (3) concept↔comparison (agent-harnesses concepts157↔comparisons412,
  llm-integration-patterns); (4) topic-tree relocations (~50). 0 merges.
- **Person trap reconfirmed:** `deliberate-coder`(131L)=Ben Ilegbodu/benmvp vs `deliberatecoder`(140L)=
  Steve Shogren/Deliberate Software — DIFFERENT PEOPLE. Read titles before merge; both look "rich".
- Stale index entries 29→0 actionable (resolver misses = `concepts/gpt/_archive/...` [excluded] +
  `_meta/rss-scans/...` [out of index scope]). Not-indexed 18→1 real (cache-aware-compaction, deferred).
- Generator rotation `D`-deleted 11 prior report files → restored via `git checkout -- wiki/queries/`. ALWAYS before finishing.

## Genuine action queue (unchanged from prior weeks, still open)
- Missing pages (≥8 refs, no resolvable target): `entities/swyx`(11), `concepts/autonomous-agents`(11),
  `entities/sourcegraph`(9), `entities/paraform`(8), `concepts/mythos-agent`(7), `concepts/training-efficiency`(5).
- Alias-redirect queue: `[[reasoning]]`→reasoning-models, `[[reward-models]]`→evaluation/process-reward-models-agent-eval,
  `[[concepts/agi]]`→agi-economics, `[[concepts/video-generation]]`→ai-video-generation-2026,
  `[[concepts/github-copilot]]`→github-copilot-agent-platform, `[[concepts/lora]]`→peft-lora-and-qlora.
- Mechanical link-form bugs (~16% of broken): `[[entities/_index]]`, `[[concepts/context-engineering]]`→/index, `[[concepts/local-llm/_index]]`.
- NEW cross-ref LOW: `concepts/agentic-engineering`(388L) ↔ `harness-engineering/agentic-engineering`(237L)
  have 0/0 cross-links — add See-Also (only relocation-twin pair lacking it; all others cross-link).

## Notes
- Resolver `/tmp/wga_20270101.py` (date-stamped per 2026-12-18 pitfall). DISK_PAGES 3,833 (excl. raw/transcripts/_meta).
- Committed 4 files (report, annotations, index, log), commit edd69e9df, pushed clean (no sibling-dirt rebase needed).
- Tag audit `tag_audit.py` → 1 violation = `agent-harnesses` (plural, canonical `agent-harness`) on sibling-WIP
  cache-aware-compaction.md → deferred (do NOT fix a file you don't own; owning pipeline commits it).
- `git add` only explicit paths after `git reset -q` — 9 sibling-WIP dirty files (concepts/ai-agent-infrastructure-layers,
  cache-aware-compaction, local-agent-vm-isolation-macos, + newsletter raws) left untouched.
