# Trending-batch clean run — 2026-12-04 (weekday noon)

~55 calls, 1 commit (fb26b287a, 19 files), BOTH hooks green after ONE 3-tag swap, index parity exact (Concepts 2450 / Entities 988), log H1 count 1. Push clean, no rebase needed despite ~20 concurrent unstaged sibling skill files (scoped `git add` of own files only).

## Call skeleton (reusable)

1. State probe: git log -15, `ls -t inbox/rss-scans/ | head`, cron-data `latest.json` timestamps (blog_ingest/newsletter/newsletter-triage — the newsletter-triage latest.json was STALE from 2026-05-11; the same-day triage narrative came from `git log` commits + the per-run `newsletter/newsletter_<run_id>.json` `processed_messages` subjects instead).
2. `hn_algolia_supplement.py --days 2 --min-points 20` backgrounded with notify_on_complete (foreground 60s clamp holds).
3. `mine_1204.py`: 15 stories, Algolia `/items/<oid>` read(3_000_000), depth<=2, cap 14, min-len 90 — 15/15 in one run.
4. `fetch_1204.py`: 10 primaries, Chrome UA + gzip sniff + strip_html — 9/10 OK, 1 THIN (raschka nav-heavy but the tail beyond nav carried the full body — CHECK THE TAIL before declaring THIN contentless; the 2980-char "THIN" file had the complete article after the menu). eugenrochko.com FAIL → saved HN comment tree as `type: hn-discussion` raw + built the page from it with `confidence: medium` + an explicit "second-hand, needs re-ingest" note in the page body.
5. Coverage greps BEFORE authoring: per-topic `find concepts entities -iname` + `grep -il "<topic>" concepts entities -r`. Dwarkesh 870p "no internal-external gap" was already fully ingested (entity + ai-pacing-framework section) → report mentions only, zero duplicate creation.
6. ONE idempotent batch script: SCHEMA mints (anchor-checked) → raw copy + two-pass sha256 → staged page copies → heading-anchored appends (`## Related Pages` → `## Related` → `## Sources` → `## References` → `## Related Wiki Pages` fallback chain — the Raschka entity page's anchor was `## Related Wiki Pages`, not `## Related`) → section-bounded alphabetical index insert + count bump → log prepend with strip()-based H1 dedupe. Re-run after the tag fix was a full no-op (all "skip" lines) — idempotency guards earned their keep again.

## 15th-instance class: grep -cw FALSE PASS via compound superstrings

Pre-commit hook rejected three tags that `grep -cw SCHEMA.md` had PASSED:

| rejected tag | why -cw false-passed | recovery |
|---|---|---|
| `deskilling` | matches inside `sre-deskilling` / `cognitive-deskilling` | swapped to `cognitive-deskilling` |
| `ui` | matches inside `gui` / `generative-ui` | swapped to `gui` |
| `language-model` | matches inside `small-language-model` | swapped to `small-language-model` |

Key insight sharpening the existing 11-27 / 11-26 compound-tag pitfalls: **`grep -cw` is NOT authoritative at all** — it counts any line where the token appears anywhere, including embedded in compounds. Treat it as necessary-but-not-sufficient. On a hook fire: `grep -o '[a-z0-9-]*<stem>[a-z0-9-]*' wiki/SCHEMA.md | sort -u` → swap to the real compound token (MAP), mint only when the page is the genuine first carrier. The hook's own report (`⚠️ TAGS NOT IN SCHEMA.md TAXONOMY` + per-file lines) is the only ground truth; you can run `.githooks/pre-commit` directly before committing to preview it.

Related: `llm-limitations` was a genuine miss (minted, correct). But the in-script mint helper produced malformed spacing (`coordination,human-ai-interaction, llm-failure,  game-theory`) and the batched mint silently didn't land the third token — after any SCHEMA mint, re-`grep -cw` EVERY planned token and eyeball comma spacing on the category line. Recovery: one targeted replace() fix script.

## JP-report pre-delivery gate caught the Hangul class again

`検査だけ 통과` (Hangul 통과 for 通過) + a broken word-boundary typo `再 inges ト待ち` slipped into the report. The existing Hangul grep caught the first; the NEW sub-class is the **split-latin token** (`inges ト` — Latin fragment + kana where the whole katakana word belongs). Gate inside the write_report.py itself before writing: hangul count == 0, `「`==`」` counts, Han-eyeball list. Fix typos in the SOURCE script (or sed on the report — hook-exempt outside wiki/) and re-run.

## Misc confirmations (no action needed)

- Vendor fetch class extended positively: openeurollm.eu, superlogical.com, blog.google, thedrive.com, github.com README (abstract lives after ~2500 chars of nav chrome), dwarkesh.com (full Substack body+comments), futurism.com, noemamag.com all fetch fine with Chrome UA + gzip sniff. cloudflare.com needs the marker-slice (tag-cloud chrome is enormous — slice from the post-title+authors string `Project Quantum Leap: Cloudflare will be fully post-quantum in 2027 JP Aumasson`).
- HN item IDs cited from the script's `hn :` lines (pitfall #17 discipline held).
- Sibling-job dedup via `git log --oneline -15` + per-topic grep worked: all four 12-03/12-04 ingests (newsletter, blog, active-crawl, hot-post) identified, zero page duplication.
