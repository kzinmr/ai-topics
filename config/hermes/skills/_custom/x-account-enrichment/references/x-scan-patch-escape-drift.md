# `patch` escape-drift on quote-heavy insertions (2026-12-02 x-accounts scan)

Scan ingest often inserts a new markdown block whose body contains literal double-quote
characters (link titles like `**["Article Title"](url)**`, verbatim English quotes inside
Japanese prose). When the tool-call serializes those quotes with a backslash, `patch`
rejects the edit with:

    Escape-drift detected: old_string and new_string contain the literal sequence
    backslash-quote but the matched region of the file does not. This is almost always a
    tool-call serialization artifact where an apostrophe or quote got prefixed with a
    spurious backslash. Re-read with read_file and pass old_string/new_string without
    backslash-escaping the double-quote characters.

## Fixes, in order

1. **Re-type without backslash-escaping.** The file content uses plain double quotes. Pass
   the link title literally, not with backslashes before each quote. The drift check fires
   on the literal backslash-quote sequence appearing in your args, not on the file.
2. **When old_string still will not match after de-escaping** (common: the heading you
   anchored on, e.g. `## Technical Focus`, repeats, or the body you included drifted),
   shrink old_string to the minimal unique region — drop the bold/link body and keep only
   plain prose lines plus the heading line. The fuzzy matcher needs uniqueness, not full
   surrounding context.
3. **A bare-domain line like `- https://raw.works/` in a YAML `sources:` list is NOT
   unique** — appending a new source entry by anchoring on it loops "Could not find a
   match". Anchor instead on the LAST unique source line (the dated
   `raw/articles/...md` one) plus the trailing `---`, and insert between them.

## Other notes confirmed this run

- The `patch` warning about a file "last read with offset/limit pagination (partial view)"
  is routine after a read_file slice — the edit still applies; no need to full-rewind-read.
- After all patches, `grep -n "^updated:" <files>` to confirm sibling jobs didn't clobber
  the `updated:` bump (the post-patch YAML one-liner from the report-template ref).
- `sed -i 's/^updated: OLD$/updated: NEW/'` is a clean way to bump frontmatter `updated:`
  when the patch tool is being finicky about the YAML block — no CJK in the substitution
  so no tirith confusable-text block.
- Rule 7a (check raw-file dates before scraping) paid off cleanly here: the reshared
  raw.works essay was dated 2026-02-11 but no prior raw existed for that exact slug, so a
  full scrape WAS warranted (not a reaction-layer-only post). Distinguish "topic already
  covered" (reaction layer) from "author has many related posts but THIS one absent"
  (scrape + index).
