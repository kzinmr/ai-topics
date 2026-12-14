# Ingest-side: orphaned `reference` decisions (validated 2026-12-02)

Applies to **all** ingest pipelines that consume a triage JSON (`dreaming-wiki-ingest`, `blog-wiki-ingest`, `newsletter-wiki-ingest`). The dreaming case is clearest, but the same commit-boundary race exists anywhere the upstream agent commits its checkpoint before finishing enrichment.

## Why it happens

`dreaming-group` (and sibling triage agents) commit `triage_latest.json` + the dated archive JSON + `archive_index.json` and *then* attempt the cron response render. The commit boundary lands **after archiving but before enrichment**. When the render dies, the downstream sees a valid triage JSON whose `reference` items were never written to their pages. The next cycle re-decides the same item as `reference`, archives it again, drops it again.

Observed 2026-12-02: one Nesbitt "This Week in Package Management: 28 Nov" reference sat unapplied across the **11-29, 12-01 and 12-02** cycles while the raw article collected dust in `raw/articles/` for 3 days.

## Diagnostic — never skip a reference on archive evidence alone

```bash
cd /opt/data/ai-topics
# 1. Was the candidate page EVER modified since the reference was first raised?
git log --since="<triage date>" -- wiki/<candidate_wiki_path>     # empty => never applied
# 2. Did the upstream commit touch any content page?
git show --stat <upstream-sha>                                    # archive-only => not applied
# 3. Is the article's SPECIFIC claim (CVE, number, product name) in the page BODY?
grep -c "<specific claim>" wiki/<candidate_wiki_path>             # 0 => body never enriched
# 4. Did any prior cycle claim to apply it?
grep -n "<item title>" wiki/log.md | head
```

**`archive_triage.py` returning `{"ok": true, "message": "All items already archived (dedup)", "archived": 0}` is NOT coverage evidence.** Archive state and enrichment state are independent axes — upstream can archive 10/10 URLs while enriching 0 pages. Only the page-body grep settles it.

Also separate **stale-but-covered** (a sibling pipeline got it later that day) from **orphaned** (nobody ever got it): grep `wiki/log.md` for the item title across several days of pipeline entries, not just today's.

## Applying a single orphaned reference

Patch directly in the parent (no subagent) when you already hold the raw article body and the full target page in context. Notes for large entity pages (650+ lines):

- A raw-article basename often appears **twice** — in the frontmatter `sources: [...]` list and again in the trailing `## References` bullet list. Disambiguate on the delimiter *after* the basename: `]` → frontmatter, `\n- ` → References. Anchor frontmatter edits on the `]` plus the following `created:` line.
- Insert a new series instalment by anchoring `old_string` on the **next sibling `###` heading** (unique) and re-emitting it after the new block. Never anchor on a table header/separator row.
- Bump the bare `updated:` scalar via a unique-literal patch, never a whole-file `re.sub(r"^updated: .*$", ...)` (it hits whichever block comes first).
- `[ -f ]`-verify every new `[[wikilink]]` target; don't link a `status: stub` page as if it were authority.
- Index restraint: when the entity's `index.md` summary line already describes a recurring-series pattern, do NOT append each instalment to it — balloon without navigational signal. Log the no-change decision instead.

Stage only your content files + `log.md` (`git add wiki/<page>.md wiki/log.md`) — the archive is already on `main`, and `git add wiki/` sweeps sibling-job artifacts. Then `git push` without `git pull --rebase` (the sibling tree is permanently dirty).

Full session detail: dreaming skill `references/dreaming-wiki-ingest-2026-12-02-carried-forward-reference.md`.
