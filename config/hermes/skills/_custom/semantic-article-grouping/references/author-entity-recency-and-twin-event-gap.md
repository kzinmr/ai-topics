# Author-entity recency probe & twin-event gap (blog triage, 2026-11-27)

Validated in blog-triage run `20261127T100017Z` (17 candidates + 3 unsaved -> 3 takes, 1 reference, 16 skips).

## 1. Author entity page: check the LAST SECTION HEADING, not page size or updated date

`entities/seangoedecke-com.md` is ~640 lines with a `## Recent Articles` block of dated
`### <Title> (Mon YYYY)` subsections. Naive coverage checks ("page exists, has AI-detection
content, grep hit for pangram") said COVERED. They were wrong on both counts:

- The single `pangram` grep hit was inside an **Aug 2026** watermarking section with a totally
  different argument ("AI text is already stylistically detectable, so watermarks are marginal").
- The newest section was `### When in Doubt, Flail About (Nov 2026)` — the day's article
  ("Who gets to decide if something is written by AI?") was simply absent.

Probe for accumulating author pages (pages that collect one dated subsection per essay —
seangoedecke.com, dynomight, simon-willison, george-hotz):

```bash
grep -n "^### " entities/<author>.md | tail -8   # newest installment
grep -n "updated:" entities/<author>.md
grep -ci "<article title fragment>" entities/<author>.md
```

If the last `###` heading predates the candidate's date AND the title fragment is absent, the essay
is a genuine installment gap -> take as existing-page update, even when the page is 600+ lines and
the topic keyword appears once somewhere in an OLDER section. A keyword hit in an older subsection
is a different argument by the same author, not coverage (extends the existing "opposing thesis from
same author" variant).

## 2. Twin-event pages: same broad theme is not the same gap

`events/ai-peer-review-study-2026.md` (King & Worthington: AI reviews beat human reviews) is a rich
existing page. The day's Database Architects essay ("Can we save VLDB and SIGMOD?", Thomas Neumann)
is ALSO AI x peer review — but its claims are about **submission-volume collapse**: 500+ VLDB bids in
a non-peak month, ~2,000 SIGMOD submissions, 5,000+ combined, ~1,000 accepted; driver = China
science investment x AI research automation; "AI writes well at the sentence level but not at the
level of an entire paper"; the author's own confession that agents gave him 6 publishable results in
a few days; conclusion = raise the publication bar.

Decisive check: `grep -c "VLDB\|SIGMOD" events/ai-peer-review-study-2026.md` -> 0, and the
vocabulary was absent wiki-wide. Two adjacent-but-distinct axes (review QUALITY vs review SYSTEM
viability) = greenfield, not duplicate. Route to the sibling concept page sharing the author's own
framing (`concepts/benchmarking-crisis.md`, same author's Oct 27 ClickBench Goodhart essay) and
cross-link the twin event page rather than merging.

Generalized test: before skipping a "research-crisis / eval-crisis / publishing-crisis" article
because a similar page exists, grep the article's SPECIFIC institutional nouns and numbers in that
page. Zero hits -> take as existing-page update, not skip.

## 3. Builder-script mechanics that worked cleanly (cron mode)

- Single `write_file` to `/tmp/build_blog_triage_<runid>.py`, then `terminal` with an
  `python3 -c ast.parse` gate, then `terminal python3 <script>`. No homoglyph/quote SyntaxErrors
  with Japanese reason_ja / summary_ja / body_excerpt: no heredoc, ASCII quotes only inside English
  fragments, star rating built inside a `make()` helper whose `stars` param always received an int.
- Batch-skip helper loop: for LWN-style multi-item skips, emit ONE full batch entry describing the
  group, then loop over `(item_id, title, url, raw_path)` tuples emitting thin per-item skips whose
  `body_excerpt` is a short "included in batch entry" marker. Keeps every item_id present for
  downstream dedup without paying 4 full reason_ja strings.
- Pass `body_excerpt` as a POSITIONAL arg in `make()` — never default it to the empty string, or a
  forgotten argument silently yields a decision failing the field-completeness check. Assert before
  saving:

```python
for d in D:
    assert d["body_excerpt"], d["item_id"]
    assert d["reason_ja"], d["item_id"]
```

- Dedup by `item_id` (not URL) before sorting take -> reference -> skip, since batch skips share URLs.
- After `python3 ~/ai-topics/scripts/archive_triage.py blog --keep-reference`, stage ONLY
  `wiki/raw/archived/triage/blog/<file>.json` and `wiki/raw/archived/triage/archive_index.json`.
  The untracked `raw/articles/*` files from the same blog-ingest run must NOT be swept in —
  blog-ingest commits those itself.

## 4. Skip / reference classification shortcuts confirmed this batch

- LWN "Security updates for <weekday>" = AlmaLinux/CVE package tables (14KB of chrome, zero prose)
  or, at ~500B, only the "under high scraper load" comment-suppression notice -> skip.
- Company-blog "N <thing> platforms to consider in <year>" listicles from a vendor whose entity page
  already carries a prior same-series listicle -> skip; check
  `grep -c "<series phrase>" entities/<vendor>.md` plus the dated section list first.
- Hardware/homelab hack article whose only AI touchpoint is "a little research with Claude" -> skip
  (a search-behavior mention, not AI content).
- A ~800B Simon Willison quote-post can still be a REFERENCE (not skip) when the quoted phrase is
  absent wiki-wide (here "de-individualization" / Jack Despain Zhou). File size is not the filter —
  the wiki-wide grep is.
