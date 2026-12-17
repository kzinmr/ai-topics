# newsletter-wiki-ingest — 2026-12-16: GENUINE triage 503 (rebuild) + Substack fetch recipes

Validated 2026-12-16, run 20261216T101830Z (5 newsletters, uid=1004-1009).

## 1. Genuine triage failure ≠ pre-run parse false alarm

The pre-run `{"ok": false, "error": "failed to parse JSON response from newsletter-triage output"}` was REAL this time (contrast: `ingest-pre-run-parse-false-alarm.md`, 11/25, 12/02/03/15 — prompt-echo-padded but valid). Determination sequence that worked (simpler than the 12-10 rebuild ref's grep recipe):

1. `tail -c 3000` the triage output file at `/opt/data/.hermes/cron/output/<job-id>/<ts>.md`.
   - GENUINE death marker: a `## Error` section with `RuntimeError: HTTP 503: Local LLM server is busy; Hermes should fall back to the external provider.` at the very END of the file (after the echoed prompt + injected checkpoint JSON — the file is mostly prompt echo, do not be fooled by the JSON in it).
   - FALSE ALARM marker: a complete `## Response` JSON block with `recommended_action` fields (`grep -n '"recommended_action"'` hits on real decision objects, not just the schema example around the skill echo — check line context).
2. Check `triage_latest.json` freshness: `checkpoint_run_id` == current `run_id` → triage ran, use directly. Yesterday's run_id → triage never ran, REBUILD.
3. Rebuild source: the checkpoint `latest.json` here had NO `candidates` key — only `processed_messages` (5 items, each with `message_id`, `subject`, `source_label: uid=NNNN`, `raw_path`, `articles[]` of 20 wrapper links). This checkpoint shape recurred (also in 12-10 ref).

## 2. Publication identification from raw newsletter digests (fast path)

Raw digest files in `wiki/raw/newsletters/` contain only wrapper links, but two fields ID the publication instantly:
- `grep -o 'publication_id=[0-9]*&post_id=[0-9]*' <file> | sort -u` — app-link URLs embed the IDs.
- `grep -o 'substack.com/@[a-zA-Z0-9_]*'` — author handle (@natolambert, @lenny, @bensbites, @simonw).

Confirmed pub IDs this run: Interconnects=48206, Lenny's=10845, Ben's Bites=4379299, Simon Willison=1173386.

## 3. Substack body fetch: two-tier fallback that worked same-session

- **Tier 1: custom domain** (`www.bensbites.com/p/{slug}`, `simonwillison.net/...`, `simonw.substack.com`) → curl + `<article>`/`<p>` extraction works (40-121 paras).
- **Tier 2 (when custom domain AND open.substack.com return SPA shells):** `https://substack.com/home/post/p-{post_id}?utm_campaign=post&utm_medium=web` — returned 15-16 substantive `<p>` for Interconnects and the full Lenny's shownotes block when natolambert.substack.com, open.substack.com, AND lennysnewsletter.com/p/{slug} all returned 250KB JS-only shells with zero `<p>` and no JSON-LD. The post_id comes from the app-link grep in §2.
- SPA-shell signature: html_len 150-330KB, `page_title: None`, `n_paras: 0`, `preload found: False`, `pumbaa tags: 0`, only `og:description` with generic publication blurb.

## 4. Raw-save hygiene

When extracting `<p>` from the home/post endpoint, the FIRST paragraph often glues the JSON-LD script content into text (`Subscribe Sign in {"@context":"schema.org"...`). Post-save, strip to the first sentence of real body (`content.find('<headline phrase> + ...')` then rewrite). Do NOT leave the JSON-LD blob in raw files.

## 5. Fresh-`updated:` date re-validated (take side)

`concepts/openai/gpt-6-3-astra.md` had `updated: 2026-12-15` (yesterday) yet grepped 0 for C++/zero-likes/pelican/3D — the Simon Willison Substack re-post was a greenfield section, not a dup. Always grep the SPECIFIC mechanism terms, not the product name, before downgrading a take to reference (extends `fresh-updated-date-not-full-coverage.md` to the ingest-side verification step).

## 6. Ben's Bites editorial character

Ben's Bites main posts are single-topic essays (not link digests) — full body fetchable, low novel-claim density vs same-day concept pages (Skydive claims already in `concepts/openai/skydive.md` → reference at most, route the quotable anecdote — Lütke "insufficiently ambitious prompting" 10x→6x — to the quoted person's entity page Sources).
