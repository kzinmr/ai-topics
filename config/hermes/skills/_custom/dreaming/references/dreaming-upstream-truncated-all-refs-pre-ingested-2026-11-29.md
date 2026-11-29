# Upstream-truncated dreaming, all references already ingested by blog-wiki-ingest (validated 2026-11-29)

## Symptom
Pre-run reports `ok:false, "failed to parse JSON response from dreaming-group output"` with an
`output_path`. The cron output file is large (5,578 lines) — the dreaming-group COMPLETED its
grouping before the render failed (Pitfall #12 variant). Its `## Response` is at the file tail
(`grep -n '^## Response' <file>` → line 5544; `sed -n '5544,5580p'`). Upstream saved
`grouped_themes_latest.json` with the real clusters even though the response render failed.

## Key signal: upstream references == a prior sibling job's takes
Upstream reported 0 takes / 3 references / 5 skips from a 10-RSS checkpoint. But
`cron/data/blog_ingest/triage_latest.json` (today 10:20) already listed those SAME 3 articles as
`take`, and `git log` showed the 11:00 watchdog recovery commit `539a07476` ("recover failed
blog-wiki-ingest 20261129T100002Z (5 takes)") had ALREADY enriched the target pages.

**Discriminator (cheap, decisive)**: for each reference's raw-article hash suffix, `grep -rl "<hash>"
wiki/`. If the hash already appears in the candidate wiki page BODY (not just frontmatter sources),
AND `git show --stat <that commit>` shows the page gained +N lines, the content is already captured →
**verified-already-covered reference, no edit**. Here all 3 (DQwcuXgA→llm-as-judge.md L244;
5hhlNHRV→workday.md + system-one-models.md; 8798b1ad→seangoedecke-com.md L624) had dedicated
sections with real content. Do NOT re-enrich.

## Pattern E probe still required (the upstream saturation view only covers today's RSS)
`check_archive_index_absence.py` returned 41 never-archived. Categorize before enriching:
- **Cohere ×8 localized marketing (fr/ko/de, 06:00 sitemap batch)** — batch-skip. The
  `entities/cohere.md` 35KB page covers Command/Embed/Rerank5/North/Compass/Aya/Model-Vault/DSD;
  localized SEO/how-to variants add zero durable facts. Read the 2 largest bodies to confirm
  (search-cohere-langchain = LangChain how-to; ai-readiness-assessment = maturity checklist).
- **AI-relevant backlog (4)** all rich-coverage existing: dwarkesh Kokotajlo/Erdil (dedicated
  entities), martinalderson "agent tax" (4 concept pages), minimaxir opus-fable (claude/fable-5
  cluster), the-decoder Noam Brown (entity). `grep -rl "<topic-keyword>" wiki/concepts wiki/entities`.
- **Non-AI ×28** — batch-skip (johndcook math ×5, jart.dev systems ×4, dfarq retro ×4, etc).

## Why archive when everything is covered
Yesterday's (11-28) triage already batch-skipped Cohere + 11-27/28 non-AI, but the probe still
flags them: **URL-less batch-skip rows count in `new_archived` but never enter `archive_index.json`**
(same root cause as Pitfall #22 / the archive-dedup-URL-keyed note). The dated archive JSON is the
permanent "why dismissed" record; `total_archive_urls` moving +1 (the 3 URL-bearing references) is
expected, not a bug.

## Outcome shape (legitimate Takes=0)
Takes=0 / Pages created 0 / Pages updated 0. Still: persist `triage_latest.json` (run `20261129T180328Z`,
3 reference + 2 batch-skip, source `dreaming`), run `archive_triage.py dreaming --keep-reference`
(5 candidates / 5 new / 0 dedup), prepend log.md via `repair_log_md_header.py`, then SELECTIVE staging
only (`git add wiki/log.md wiki/raw/archived/triage/dreaming/<file>.json .../archive_index.json` — 46-file
dirty sibling tree present). Commit `442cfcf43`, hooks green without --no-verify.
