# Dreaming wiki-ingest — 2026-12-08: buried-header downstream + never-archived sitemap gap

## Situation
- Pre-run: `{"ok": false, "error": "failed to parse JSON response from dreaming-group output", "output_path": ".../2026-12-08_18-16-42.md"}`
- The dreaming-group (job c4a9e8d2f671, run 20261208T180030Z) DID render a full saturation report in its output file and committed it (`d6675033d`, log.md entry only) — but it triaged ONLY the 3-article checkpoint pool (OpenAI+Anthropic crypto joint statement, Datasette Agent Day4, LWN errata — all skip).
- It claimed "245 recent raws all triaged by siblings" — this is the classic Pitfall #21 mirror: the upstream saturation pass only evaluated the checkpoint pool, never the sitemap batch.

## Decisive step (do this, do not trust the saturation claim)
`python3 config/hermes/skills/_custom/dreaming/scripts/check_archive_index_absence.py`
→ 31 never-archived raws from the 06:00 sitemap + 10:00 blog batches (87 recent files, 3658 index URLs).
Then `grep -niE "<topic>" wiki/log.md` to strip already-applied items (Gemini 4 Live, mid-conversation, llm-ui-smells, Step-5, Cohere Transcribe-2, datasette-llm v0.2a0, ElevenLabs Audio Effects were all same-day covered by trending-topics/active-crawl/blog-wiki-ingest/prior dreaming).

## Genuine gaps found (2 reference enrichments, both → entities/harvey.md)
1. `2026-12-08_harvey_building-excel-understanding-for-harveys-agents.md` — sandboxed spreadsheet SUBAGENT (workbook helper CLI, 2×-cost prototype → cheap dedicated subagent; +6% completeness / −7% cost) + Review Tables PER-CELL agentic loop (read-only tools, per-read output budget, ~8% more faithful). Eng trade-offs: 33% latency cut, 60% token cut, blank-cell skip 12GB→0.7GB.
2. `2026-12-08_harvey_building-differentiation-on-harvey.md` — Harvey APIs headless platform ("anything you can do in Harvey, via APIs"), Salesforce headless-360 template, governance-inherited agents, build spectrum, A&O Shearman ContractMatrix.
Both were absent from the 1143-line entity page (grep `excel|differentiation` = 0 hits) despite heavy Harvey coverage — confirms "rich page ≠ this content".

## Skips (archived, 9 rows)
ElevenLabs *AI in Payments* (marketing guide; Razorpay 35k Hinglish + PCI DSS — entity page already holds voice-agent/Razorpay metrics), Parallel Web Systems ×2 (brotli 0-char stubs — defer re-fetch to active-crawl), Willison ×3 (transcribe-2/llm/datasette-llm covered today), Nesbitt lockfiles (non-AI), Gary Marcus Huang-Trump (thesis at gary-marcus.md L584), + 1 non-AI batch row.

## log.md was BURIED-SINGLE-HEADER (header at L22, sibling entries above it)
- DO NOT run `repair_log_md_header.py` — it DELETES the sibling entries sitting above the buried header (12-08 pitfall).
- Use anchored italic-insert: `log.replace("_Log of all wiki changes. Newest entries at top._\n", italic + entry + "\n", 1)` with a unique-subject guard. Leave the burial to the nightly watchdog.
- Verify: header at L21 (0-idx), italic at L23, my entry at L25, exactly one header.

## Commit
4-file selective staging: `git add wiki/entities/harvey.md wiki/log.md wiki/raw/archived/triage/archive_index.json wiki/raw/archived/triage/dreaming/2026-12-08_20261208T180030Z.json` → commit `503c2d578`, both hooks green (tag validation 2 files, no `--no-verify`), pushed `d6675033d..503c2d578`.

## Reusable triage builder pattern
CJK-safe builder via write_file → terminal (see cron-builder-script-cjk-pitfalls): `make()` helper with `stars` int (never None), `"*" * stars` ASCII, empty-`url` batch-skip row (archives as file, not URL-index), `source: "dreaming"`. 11 decisions → archive 11 candidates / 11 new / total 3658→3668.
