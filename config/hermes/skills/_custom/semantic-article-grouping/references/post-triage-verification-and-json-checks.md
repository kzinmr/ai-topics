# Post-triage JSON verification and builder-field checks

Companion to the short "Post-Triage Verification" section in SKILL.md.

## Canonical verification snippets

Interactive (execute_code available):

```python
import json
path = "/opt/data/.hermes/cron/data/newsletter/triage_latest.json"  # or blog_ingest/ or dreaming/
with open(path) as f:
    data = json.load(f)
acts = [d['recommended_action'] for d in data['decisions']]
print(len(acts), acts.count('take'), acts.count('reference'), acts.count('skip'))
```

Cron (execute_code blocked - no pipes, no stdin redirect):

```bash
python3 -c "import json;d=json.load(open('/opt/data/.hermes/cron/data/blog_ingest/triage_latest.json'));a=[x['recommended_action'] for x in d['decisions']];print(d['checkpoint_run_id'],len(a),'T',a.count('take'),'R',a.count('reference'),'S',a.count('skip'))"
```

Blocked forms (security scanner): `cat file | python3 -c ...`, `python3 -c ... < file`,
`execute_code` containing `subprocess`.

## Field-completeness check (run every time, not just on failure)

Every decision — including `skip` and `unsaved_articles` batch entries — must carry `body_excerpt`
and `reason_ja`. Missing fields leave downstream wiki-ingest blind on re-fetch and make the archive
file useless for later re-evaluation. Verify the WRITTEN file by reopening it, not the in-memory
dict — that catches a builder helper that silently dropped a key.

```bash
python3 -c "
import json
d=json.load(open('/opt/data/.hermes/cron/data/blog_ingest/triage_latest.json'))
bad=[x['item_id'] for x in d['decisions'] if not x.get('body_excerpt') or not x.get('reason_ja')]
print('missing_fields:',bad)
print('missing_run_id:','checkpoint_run_id' not in d)
"
```

If fields are missing, enrich the JSON in place before the downstream job runs; do not let it
consume a partial file. For `unsaved_articles` positions set `body_excerpt` to the
"（unsaved_articles — 抽出不可）" marker rather than omitting the field.

Also print the `checkpoint_run_id` alongside the counts: it is how you prove the file you wrote is
the one the downstream will read (stale same-day files are a recurring false-progress signal).

## Builder-script field pitfalls (root causes of the above)

* `make()` / `d()` helper called with `stars=None` raises
  `TypeError: can't multiply sequence by non-int of type 'NoneType'`. Ints only:
  1=skip, 3=reference, 4=existing-page update, 5=new page. Build the rating as `"*" * stars`
  (ASCII asterisks — ★ glyphs inside CJK literals are themselves a SyntaxError).
* JS-isms: `null` instead of `None` → `NameError`. Usual offenders: `candidate_wiki_path`,
  `raw_path`.
* Duplicate decisions from multi-pass array building (an item added as `reference` in pass 1 is
  re-added as `skip` in pass 2). Dedup by `item_id`, NOT by `url` — topics sharing one newsletter
  post URL collapse into a single entry under URL dedup.
* Gate every builder with `python3 -c "import ast;ast.parse(open(p).read());print('AST OK')"` via
  terminal BEFORE executing it. CJK literal pitfalls (embedded ASCII double quotes, homoglyph
  scanner blocks, hardline-keyword rejections) are catalogued in
  `references/cron-builder-script-cjk-pitfalls.md`,
  `references/blog-triage-2026-11-17-patterns.md`, and
  `references/triage-builder-path-and-quote-pitfalls.md`.
