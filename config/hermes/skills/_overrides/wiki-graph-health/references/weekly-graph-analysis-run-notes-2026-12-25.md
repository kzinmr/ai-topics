# Weekly graph analysis run notes — 2026-12-25

WoW row (vs 2026-12-18): pages 3,697→3,768 (+71); genuine orphans 0→1→0 (fixed); genuine dup
forks 0→0; real broken refs 2,377→3,282 (+905, sibling WIP churn — monitor, not alarming);
stale 2,521→2,534 (flat baseline); tag violations 0→0.

## Verified false positives this run
- Raw orphans 512 → **1 genuine** (`entities/runwayml`, 52L, referenced only in PROSE by
  `entities/elevenlabs.md` line 202, never as a wikilink). FIXED by adding reciprocal
  `[[entities/runwayml]]` to elevenlabs' `## Related` section. The other 511 = basename-collision
  refs + redirect stubs + hub/log/schema (`log-2026-05-13`, `log-2026-05-previous`, `log-2026-11`).
- Dup groups: report says 19, resolver basename-grouping found 74 — ALL benign, 3 families:
  (1) redirect stubs (`concepts/openai`→entities/openai, `concepts/llama-cpp`→local-llm,
  `concepts/local-llm/vllm` status:redirect, `concepts/linear-walkthroughs` stub);
  (2) entity↔concept namespace splits (`cline`, `omnara`) — legit, do NOT merge;
  (3) topic-tree relocations (vllm, llama-cpp, managed-agents, cognitive-debt, deep-research,
  agentic-engineering, model-quantization, symphony, whisper, js-runtime) — move-leftovers under
  harness-engineering/**, inference/, local-llm/, post-training/, anthropic/, browser-agent/, speech/.
  Richer side this session: vllm→`inference/`(127L), managed-agents→`anthropic/`(298L),
  agentic-engineering→top-level(388L), model-quantization→top-level(434L status:L1). Re-measure before merging.
- Stale index entries 29→7 real (all rotated weekly reports). Generator rotation `D`-deleted 9
  prior report files (11-20, 11-27, 12-04, 12-11, 12-15, 12-18 + annotations) → restored via
  `git checkout -- wiki/queries/`. ALWAYS do this before finishing.
- Not-indexed 20→1 real: `entities/physical-intelligence` (64L, created TODAY 2026-12-25 by sibling
  pipeline, well-formed) → DEFERRED its index commit to that pipeline.

## Genuine action queue (unchanged from prior weeks, still open)
- Missing pages (8+ refs, no resolvable target): `entities/swyx`, `entities/sourcegraph`,
  `entities/paraform`, `concepts/mythos-agent`, `concepts/autonomous-agents`, `concepts/training-efficiency`.
- Alias-redirect queue: `[[reasoning]]`, `[[reward-models]]`, `[[concepts/autonomous-agents]]` → watchdog alias flow.
- Mechanical link-form bugs (~16% of broken): `[[entities/_index]]`, `[[concepts/context-engineering]]`→/index, `[[concepts/local-llm/_index]]`.
- Resolved-not-missing: github-copilot→concepts/github-copilot-agent-platform, video-generation→ai-video-generation-2026,
  reward-models→process-reward-models-agent-eval, agi→agi-economics, agent-runtime→harness-engineering/agent-runtime.
- Empty `[[]]`: resolver counted 10 = count artifact (template text `[[:space:]]`, `[[wikilinks]]`), NOT a regression.

## Notes
- Resolver `/tmp/wga_20261225.py` (date-stamped per 2026-12-18 pitfall). DISK_PAGES 3,768.
- Committed 5 files (report, annotations, elevenlabs, index, log), commit 785519226, pushed clean.
- Tag audit `config/hermes/skills/_overrides/wiki-graph-health/scripts/tag_audit.py` → 0 violations.
- physical-intelligence left untracked (sibling WIP) — do NOT git add it.
