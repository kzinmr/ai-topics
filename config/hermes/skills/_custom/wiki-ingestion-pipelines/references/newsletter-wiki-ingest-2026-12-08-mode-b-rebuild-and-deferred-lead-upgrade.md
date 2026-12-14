# Mode B rebuild on 2026-12-08: 4-newsletter batch, deferred-lead re-verification, page-routing decisions

Validated run: checkpoint `20261208T101020Z` (4 newsletters), triage job 4e8b0d92c6a1 died on
`RuntimeError: HTTP 503: Local LLM server is busy` at 10:30 UTC. Ingest rebuilt the triage itself
(Mode B, per `newsletter-wiki-ingest-2026-12-01-triage-503-rebuild.md`). Yield: 2 takes / 2 refs / 2 skips
from 4 newsletters — matches the "small batch" expectation; do not inflate.

## What went right (repeat verbatim)

1. **Diagnosed Mode B before acting**: `grep -c recommended_action` on the triage output file (~0 real
   hits, only echoed INPUT candidates) + stale `triage_latest.json` run_id vs fresh `latest.json` run_id.
   The triage output file's tail carried the 503 RuntimeError — the tell.
2. **Beehiiv one-link test**: uid=979 batch → curl'd Link 1 and Link 2, both HTTP 403 stay-on-tracking-URL
   (one even rendered Cloudflare "Just a moment..."). Two-sample 403 verdict → declared batch expired,
   did NOT retry all 20. No inbox summary for today (latest was 20261206T101026Z) → degraded path:
   subject-line cross-reference against existing coverage (METR assessment section in
   `concepts/recursive-self-improvement.md` + `concepts/ai-progress-dynamics.md` already cover the
   "training data / AI speeding up" topic) → skip all 20 as ONE batch decision row, not 20 rows.
3. **Substack custom-domain curl worked first try** for all three Substack posts
   (`importai.substack.com`, `www.lennysnewsletter.com`, `open.substack.com/pub/robotic/p/...`), full
   `<article>`/`<p>` bodies (Import AI 484 ~13KB, Interconnects ~8.4KB, Lenny's 16 paras). No
   JSON-LD needed. Save each substantive body as `raw/newsletters/2026-12-07-<slug>-FULL.md` with
   frontmatter (title/author/url/date/source_label/tags:[newsletter,raw]) — the ingest's own raws.

## New lessons this run

### 1. Re-verify yesterday's "Reference → deferred" leads during a same-week rebuild
Yesterday's applied run (20261206T101026Z, log.md) had deferred **CellGemma**: "0 wiki hits, but the
newsletter carried only a one-line intro and blog.google primary was not fetched. Logged as a durable
lead for active-crawl." Today's Import AI 484 body fetch recovered the FULL numeric record (564M cell
profiles / 500B tokens, 49% vs 33% signal, 146/146 splits, CAR-T GPNMB lab validation). Grep log.md for
"deferred" when rebuilding — a deferral is a pending decision, not a closed one. The richer second
source upgrades it.

### 2. Deferred-lead routing: no host concept page → author-entity subsection, not greenfield page
There was no `concepts/ai-for-science.md` to host a CellGemma section (checked via `ls concepts/ai-for-science.md`).
Correct routing was a `### Import AI 484 (Dec 7, 2026)` subsection under `entities/jack-clark.md`'s
issue-history area (the page already has per-issue subsections like Import AI 477), with wikilinks to
where the OTHER stories landed (`[[concepts/ai-voice-fraud]]`, `[[concepts/recursive-self-improvement]]`).
Do NOT create a greenfield concept page for one newsletter mention just because numbers arrived —
keep the active-crawl lead alive for the blog.google primary, note that in the log entry.

### 3. Take-target freshness probe: section headings + last `updated:` date beat filename existence
- `concepts/ai-voice-fraud.md` (92 lines) existed but `updated: 2026-07-17` and section headings showed
  attack-vectors-only, zero benchmark content → genuine take (new "Measuring Voice Cloning Capability"
  section), confirmed by `grep -ril higgs-multilingual|boson concepts entities` = 0.
- `concepts/recursive-self-improvement.md` (574 lines, updated 2026-12-03) — grep "Horizon" = 0 despite
  rich adjacent content (METR, Patel essays) → greenfield section, not skip-on-umbrella-existence.
The 574-line page is a REMINDER that page richness never substitutes for grepping the article's SPECIFIC
entity/claim string.

### 4. Pure-podcast skip confirmed without deep reads
Lenny's "How I AI" (basketball coaches / Hoopsalytics via Claude Code): 16 `<p>` paragraphs fetched
sufficient to confirm ChatPRD-linked workflow-podcast format below SCHEMA threshold → skip with the
fetched paragraphs as body_excerpt evidence. Do not skip pure-podcast pubs without ANY body read when
the fetch is already done — the 16-para read cost nothing and produces a defensible skip row.

### 5. patch frontmatter trap: multi-field old_string can silently delete a line
Replacing `updated: 2026-07-17\ntype: concept` with just `updated: 2026-12-08` (intending only the date
bump) DELETED the `type: concept` line — the diff showed it. Always replace field-for-field: include
every line of old_string verbatim in new_string except the one actually changing. Verify frontmatter
with `grep -n "^type:\|^updated:"` after frontmatter patches.

### 6. Sibling-modification warnings: `git diff --stat` after patch confirms YOUR delta survived
Three patch calls returned `_warning: file was modified by sibling subagent ... but this agent never
read it`. In all three cases `git diff --cached --stat` showed exactly the expected +N insertions and
no foreign content — the warnings were stale-mtime artifacts from parallel pipeline stages, not lost
work. Check the diff; don't re-patch blindly.

### 7. Archive & commit hygiene
archive_triage.py dedup caught one URL (beehiiv batch row already archived by a watchdog probe),
3 new of 4 skip+ref candidates, total 3658. Targeted `git add` of only my 9 files (skills/ dir had ~20
dirty sibling files — leave them unstaged; a broad `git add wiki/` is fine, `git add -A` is not).

## Cost/throughput
Single-session, no delegate_task needed at 2 takes. Full pipeline (diagnose → fetch 4 → 2 grep-verified
takes → 4 patches → log prepend → archive → commit+push) completed in ~25 tool calls.
