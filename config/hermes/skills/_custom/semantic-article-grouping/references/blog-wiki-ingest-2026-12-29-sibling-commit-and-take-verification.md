# Blog-wiki-ingest: pre-run false-alarm recovery + distinguishing a same-day SIBLING commit (2026-12-29)

Blog-wiki-ingest run, checkpoint `20261229T100028Z` (13 candidates + 7 unsaved_articles), 2 takes / 1 reference / 17 skips. Validates and extends `references/ingest-pre-run-parse-false-alarm.md` (which carried a newsletter-only example and did not address the sibling-commit ambiguity).

## 1. Pre-run `ok:false` — confirmed again on the BLOG pipeline

The pre-run script block:
```json
{"ok": false, "error": "failed to parse JSON response from blog-triage output",
 "output_path": "/opt/data/.hermes/cron/output/58c2f4a7e1bd/2026-12-29_10-27-10.md"}
```
…was a **false alarm**. `cron/data/blog_ingest/triage_latest.json` was fresh (mtime 10:26, ~15 min before this ingest), valid, and its `checkpoint_run_id` (`20261229T100028Z`) matched `latest.json`'s `run_id`. Read it directly with the no-pipe `python3 -c` probe (print `checkpoint_run_id`, `len(decisions)`, `Counter(recommended_action)`), confirmed `2 take / 1 reference / 17 skip`, and processed normally. The wrapper parse failure says nothing about the decision set — see the parent reference for the full recovery rule and the rebase-blocked-push handling (both recurred verbatim here: `git pull --rebase` blocked by sibling `entities/you-jiacheng.md` + 2 untracked newsletter raws → targeted `git add` of only my 5 files → commit → direct `git push` → `## main...origin/main` in sync).

## 2. NEW: same-day commit that touches BOTH concepts/ AND raw/ ≠ "this batch applied"

This is the trap `git show --stat <commit>` alone does NOT resolve. The morning `f520cb511` ("blog-ingest 2026-12-29") stat showed:
- 5 page edits: `anthropic-agent-team-scaling-evidence`, `codex/codex-prompting`, `nsa-post-quantum-migration-advisory`, `gary-marcus`, `gpt-oss`
- 25 raw/article inserts, INCLUDING the exact raws this batch's takes wanted (`...completions-usage-api-readme--0e7f8792`, `...gpt-oss-fine-tuning-readme--d01947d1`, `...codex-reporting-parity-readme--69565c70`).

Naive read: "a same-day commit touched concepts/ + entities/gpt-oss.md → the batch is applied → skip." That is WRONG. The correct check: do the touched pages belong to **this batch's take targets**, or to a **different same-day cluster**? Here the 5 edited pages mapped to the *other* cluster (codex prompting refresh, gary-marcus shadow-company, openssh-10.7 PQC, anthropic agent-team) — none was `usage-and-costs-admin-api`, and `gpt-oss.md` was touched only for the *verification/ollama* guides, not fine-tuning. The 25 raw inserts are the ingest *saving* raws (raws-only = never triage). So both takes were genuine:
- TAKE-new `concepts/openai/usage-and-costs-admin-api.md` — grep `completions_usage_api` / "usage and costs" = 0 hits wiki-wide; `concepts/openai/` had agents-api/decisions-api/realtime-api but no billing/usage page.
- TAKE-enrich `entities/gpt-oss.md` — L68 was a 1-line stub (sources-registered-but-not-captured false-positive). Added a Multilingual-reasoning-SFT subsection (reasoning-language-vs-question-language, `reasoning language:` system instr, Harmony channels, TRL/LoRA r=8 alpha=16 targeting MoE expert params 7/15/23, MXFP4 dequant, plan->pilot->train->evaluate, Beeching/Gallouedec/Tunstall).
- REFERENCE `concepts/legacy-behavioral-parity.md` — page held the parity thesis; appended the reporting-parity guide's unique details (reviewed-snapshot baseline for the no-runnable-legacy case, portable 5-row/4-account synthetic example). Frontmatter `updated` + raw source bumped.

**Decision recipe for "does a same-day commit mean my takes are already applied?":**
1. `git log --since=<today> --oneline` → list candidate commits.
2. `git show --stat <commit>` → separate **page edits** from **raw inserts**. Raw inserts alone = saving, never triage.
3. For each page edit, ask: is this page my `candidate_wiki_path`, or a different cluster's topic that happens to share the date? (Compare the commit *message* topic list against your take targets — here the message named "gpt-oss cookbook guides, codex prompting refresh, anthropic shadow-company audit, openssh 10.7 pqc", which excluded usage/costs.)
4. For a page that IS your target (e.g. gpt-oss.md), grep it for THIS article's specific claims — `updated: <today>` + a sibling-edit touch != your content captured (here fine-tuning was a 1-line stub despite the page being touched same-day).
5. Only downgrade take->reference/skip when the page's BODY already carries the article's specific numbers/terms.

## 3. Tags reused, zero SCHEMA additions
All new-page tags were already in taxonomy: `api-billing` (Models), `cost`/`observability`/`monitoring`/`api`/`openai`/`developer-tooling` (Engineering/Meta), `fine-tuning`/`lora`/`peft`/`multilingual`/`model-training` (Models). Grep SCHEMA.md's `## Tag Taxonomy` buckets before authoring — no new tags needed, so no `git add wiki/SCHEMA.md` step and no `--no-verify`.
