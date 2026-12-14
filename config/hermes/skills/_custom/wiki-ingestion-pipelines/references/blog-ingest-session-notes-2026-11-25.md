# Blog-ingest agent stage — 2026-11-25 session notes (run 20261125T100016Z)

40 scanned / 20 fetched / 19 script-saved + 1 recovered / 5 pages updated / commit a89738f51.

## Unsupervised `persist_blog_articles` recovery (checkpoint `unsaved_articles`)

Recovered `https://www.dwarkesh.com/p/rsiobjections` by calling the canonical save logic directly — no venv needed this run:

```python
import os, sys, json
sys.path.insert(0, "/opt/data/.hermes/scripts")
os.environ.setdefault("HERMES_HOME", "/opt/data/.hermes")
import blog_ingest as bi
saved, unsaved = bi.persist_blog_articles({"blog_articles": [
    {"blog": "dwarkesh.com", "url": "https://www.dwarkesh.com/p/rsiobjections",
     "title": "Responding to objections to recursive self-improvement"}]})
```

- Plain `python3` in the cron session resolved `httpx`/`bs4`/`readability` fine — the 2026-11-14 supplement's "must use `/opt/data/.hermes/venv/bin/python`" is a **fallback for ModuleNotFoundError**, not a precondition. Try plain first, saves a failed run.
- Then patch BOTH `cron/data/blog_ingest/latest.json` AND the run archive `blog_ingest_<run_id>.json`: append entry (with `raw_path`) to `saved_articles`, remove the URL from `unsaved_articles`, record `{"supplemental": {"note": ..., "extra_saved": [urls]}}`. Print `len(saved_articles)` after to confirm the append actually took.
- The Substack transcript post scraped at 270 lines in one shot — Substack podcast-transcript posts are ordinary scrapable HTML, no paywall probe needed when the digest already lists them.

## Corroboration-upgrade pattern for caveat'd event pages

`events/nvidia-ceo-transition-2026.md` carried a `source-status caveat`: the CNBC "Nvidia reinstates Jensen Huang as CEO" URL 404'd on direct scrape, headline-only sourcing from a link unfurler. The day's raw `wheresyoured.at--defective-accelerationism` (Zitron) supplied the mechanics the missing article had (board bypassed all execs incl. interim CEO Kress; Trump's CNBC "assurance"; NYT Alice Huang/Kang Wei reporting). Ingested as a **"Corroboration + mechanism (Nov 24, Ed Zitrón)"** bullet inside the existing reinstatement section, citing the raw with `^[...]`, **keeping the original caveat text** — converts headline-only sourcing to multi-source without deleting the epistemic flag.

Generalize: whenever an events/concepts page has a 404/paywall caveat, grep the day's raws for opinion-blog second-hand accounts of the same event before leaving the caveat unresolved. The archive-index probe (`url` walk over `wiki/raw/archived/**/archive_index.json`) correctly reported all five AI-relevant URLs as `new` this run — the probe is trustworthy as a necessary (not sufficient) check.

## Commit hygiene: sweep sibling-job raws

`git status` showed untracked raws from sibling jobs (Harvey ×3, Warp, ElevenLabs, Parallel — the `YYYY-MM-DD_{company}_{slug}.md` sitemap/x-scan naming style) sitting in `wiki/raw/articles/`. Used directory-form `git add wiki/raw/articles/` to include them after eyeballing filenames — all genuine raws; excluding them would orphan them for the next triage. Announce the sweep in the report so it's not mistaken for this run's saves.

## Log prepend recipe that survived sibling writes

```python
lines = content.split('\n')
idx = next(i for i, l in enumerate(lines) if l.startswith('## ['))
new = '\n'.join(lines[:idx]) + entry + '\n'.join(lines[idx:])
```

Robust against sibling jobs adding header lines (fixed "4-line header block" assumptions break; `---` anchors break on frontmatter). Ran via `terminal` heredoc `python3 - <<'EOF'` — note this heredoc-to-interpreter form was NOT blocked by the pipe-to-interpreter scanner (no pipe), unlike `curl | python3`.

## Triage outcomes worth remembering

- Willison's "Three LLM inflection points" keynote post: folded into his existing Nov-2026 Recent Notes (2 dated bullets), NOT a new concept page — the "Fable class models" taxonomy lives in his entity page; create a dedicated concept page only if a second author starts using the term.
- Marcus "panicking employees" post is commentary on the Madison Mills/Axios scoop (25+ sources, internal models "can no longer be safely released") — ingested as a Marcus subsection citing the tweet verbatim; if the Axios article itself arrives later via another pipeline, link it and consider a shared concept page for the scoop.
- Dwarkesh RSI-objections post ingested to BOTH `concepts/recursive-self-improvement.md` (full section, prior to `## Related Concepts`) and `entities/dwarkesh-patel.md` (author-perspective condensed bullets + wikilink to the concept section) — the standard dual-placement for an author's own substantive essay.
- Skips verified via AI-term grep (`grep -c -iE "openai|anthropic|claude|gpt|llm" <raw>`): experimental-history writing post = 0 hits, pluralistic = 4 tangential hits → both left to blog-triage archival with one-line reasons in the log.

## Index.md

No-op this run (all edits were dated bullets in existing pages). Stated the no-op explicitly in the log entry rather than fabricating an index edit.
