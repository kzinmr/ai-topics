# Dreaming wiki-ingest — stale-pool group + fresh sitemap batch (validated 2026-12-04)

## Scenario
- Pre-run script returns `{"ok": false, "error": "failed to parse JSON response from dreaming-group output", "output_path": .../<ts>.md}`.
- The dreaming-group DID complete and persisted its analysis: `grouped_themes_latest.json` (mtime ~18:14, current `checkpoint_run_id`) + the cron output file (5,602 lines) both carry a full triage.
- That triage's verdict: the checkpoint pool is a **stale repeat** (all 10 articles dated Nov-29, already triaged on 11-29/12-01/12-02) → **Takes=0 / Refs=0 saturation**, "no new items in today's pool".
- `triage_latest.json` is stale (prior run, e.g. 12-01).

## Why the saturation claim is structurally incomplete (NOT just "sometimes wrong")
The dreaming-group is a **grouping stage that works only from the injected checkpoint pool** (its cron prompt: "Work only from the injected data"). It therefore has NO visibility into today's 06:00 sitemap-monitor batch or 10:00 blog-ingest batch that no pipeline triaged. The checkpoint pool and the fresh same-day raw batches are **disjoint sets**. A correct verdict on a stale pool still misses a greenfield sitemap article. This is the 2026-08-14 DataBench / 2026-08-11 pattern, re-confirmed on a clean stale-pool day.

## Decisive move: run the absence probe anyway, do NOT trust Takes=0
```
python3 config/hermes/skills/_custom/dreaming/scripts/check_archive_index_absence.py
```
It lists recent raw files whose normalized URL is ABSENT from the umbrella `wiki/raw/archived/triage/archive_index.json` (3,569 URLs by this run) = never decided by any pipeline. Read ONLY the never-archived AI files; ignore the already-covered pool the group analyzed.

## This run's clean take-rate (36 raw files in last 24h → 5 takes + 1 ref + batch-skips)
High-value NEVER-TRIAGED company-blog candidates (each a genuine gap — verified the target page's BODY lacked the article's specific claims, not just a keyword hit):
- **Decagon Arcus** (2 raws, `decagon.ai/blog/{arcus-and-adherence-bench,how-we-built-arcus}`) → new section in `entities/decagon.md`: in-house **>500B RL post-trained** orchestration model, **adherence-bench 75.6% > GPT-6.2 Sol 74% / Claude Opus 5.5 69%**, median 1.5s / 2-3x faster; Dr.GRPO + DAPO + OPSD, group-RL 8 rollouts, deterministic+LLM-rubric rewards, stateful simulated tool worlds. (Decagon had only Flow-DPO/Flow-GRPO TTS + Alto — no frontier-text orchestration model coverage.)
- **Fireworks SII expansion** → append to existing `## SII ... (November 2026)` section in `entities/fireworks-ai.md`: Index doubled to **134 evals / 87 partners**; LiveQA DeepSeek V4.1 Flash within 0.3pt of Opus 5.5 at ~90% lower cost; Rapidbench 48%→92%.
- **Sierra "Evolving Pinecone"** → `entities/sierra.md`: 95% weekly adoption, Campsites 520 ppl/23 depts/month, Open Enrollment via Campsite, Agency sandboxes + MCP Gateway, Teammates (prior page had the July 75K-sessions version, NOT these).
- **Sean Goedecke "AI mathematics does not rely on brute force"** → `entities/seangoedecke-com.md`: OpenAI/Anthropic proofs-drops + Buzzard testimony ⇒ "human-like proof, Lean formalization later" camp. The author page had the *opposing* "Elegance and intelligence are anticorrelated" brute-force angle — a same-author complement, a genuine gap.
- **Harvey "Fine-Tuning Retrieval Models for Legal Research"** → reference subsection in `entities/harvey.md` (extends Applied Compute into the embed/rerank layer; ties to Voyage AI).

Batch-skips (archived, not enriched): ElevenLabs marketing trio (NerdWallet/MatrixCloud/sentiment stub 452B), Harvey value-prop marketing, OpenAI customer stories (Intuit/Pillsbury) + how-we-measure-alignment stub, non-AI batch (Doctorow, Construction Physics, shkspr, dfarq, johndcook×2, Old New Thing, evanhahn, borretti LessWrong, entropicthoughts, LWN, nesbitt Dec-3 purl).

## Local orchestration that worked (no subagents — parent held all article bodies + page contents)
5 enrichment targets → **direct `patch`/batch-script**, not `delegate_task`. One Python script to `/tmp/` via `write_file`, run via `terminal`:
- `append_before(path, section_title, text, anchors=("\n## Related","\n## Sources","\n## Links","\n## References","\n## Significance"))` — try anchors in order, insert before first hit, else EOF. Idempotency guard `if section_title in s: skip`.
- `add_source(path, raw)` — insert `- raw/...` after the LAST existing `- raw/...` line INSIDE frontmatter (scope to first `---` block).
- `bump_updated(path)` — `re.sub(r"^updated: .*$", ...)` scoped to that page's content only (never a whole multi-entry file).
- Unicode kept out of shell: section bodies authored as `/tmp/*.md` via `write_file`, script does `open().read()`.

## Post-write wikilink gate caught 2 guessed ghosts
`[[concepts/agent-benchmarks]]` and `[[concepts/agent-evaluation]]` (both guessed from generic topic nouns) do NOT exist. `[ -f ]` sweep after writing found them. Real targets found via `find concepts -iname`: `concepts/evaluation/agent-evaluation-methodology.md`. Rule (already in skill, re-confirmed): the singular/generic concept noun you'd never doubt is still a guess until `[ -f ]`-verified.

## Commit pattern (dirty sibling tree)
Selective staging, NOT `git add wiki/`: `git add wiki/entities/<5 pages> wiki/log.md wiki/raw/archived/triage/dreaming/<date>_<runid>.json wiki/raw/archived/triage/archive_index.json` → 8 files, commit `62cd80980` passed tag validation clean. Log prepended via script anchoring on the italic line (`_Log of all wiki changes. Newest entries at top._\n`), asserted exactly ONE line-start `# Wiki Log` at index 0, guarded duplicate. Pushed directly (no pull --rebase — sibling tree is permanently dirty).
- **Separate reconciliation commit**: a sibling left Concepts header 2450 vs actual 2451 — fixed in its OWN tiny commit (`0807f655c`), NOT mixed into the enrichment commit, and NOT `git add wiki/` (which would have swept sibling artifacts). The batch script's own count is correct for its inserts; re-`grep -c` both headers after the final commit and fix the stale one.

## Verdict
A fully-covered checkpoint pool is a legitimate Takes=0 for the GROUP, but the downstream MUST independently probe the same-day sitemap/blog batch. "Takes=0 from the group" ≠ "nothing to do". Do not manufacture an enrichment for the stale pool; find the real gap in the un-triaged batch instead.
