# Tag Audit — Independent Cross-Check & Clean-Run Commit (2026-12-21)

Weekly `tag-audit-weekly` cron run. Audit came back fully clean (0 composites, 0 non-SCHEMA, 3782 pages / 1142 unique tags / 1238 SCHEMA tags). Session produced these durable lessons.

## 1. Independent frontmatter scan MUST reuse tag_audit.py's parser

The watchdog guidance says to run an independent PyYAML-based scan (catches classes `tag_audit.py` misses: non-string tags, string-typed `tags:`, YAML parse errors). But a **homemade SCHEMA tag-set parser false-positives massively** — a first attempt reported 1,705 "BAD" hits, dominated by `concept` / `entity` / `coding-agent`, because it only parsed the bold-comma category lines (`- **Category**: a, b, c`) and skipped the **Core Types backtick line** (`- `concept`, `entity`, ...` under "### Core Types").

**Correct recipe** — import the canonical loader instead of reimplementing:

```python
import importlib.util
spec = importlib.util.spec_from_file_location('ta', 'scripts/tag_audit.py')
ta = importlib.util.module_from_spec(spec); spec.loader.exec_module(ta)
valid = ta.load_valid_tags()   # handles BOTH backtick + bold-comma formats
```

Then walk `wiki/{entities,concepts,comparisons,queries,events}` with `yaml.safe_load(fm)`, skipping files whose basename starts with `log`, `_archive/`, `raw/`. Report classes: BAD (not in valid), NONSTR, STR (tags is a plain string), TYPE, YAML-ERR. Clean run = 0 hits across all classes.

## 2. Composite-tag grep false positives

A naive grep `^\s{2}- ([a-z0-9]+-){5,}[a-z0-9]+$` finds many "composite" tags the canonical audit reports as 0. These are **page-title-equal tags already registered in SCHEMA.md** (e.g. `clojure-for-the-brave-and-true`, `anti-ai-arguments-are-conservative-arguments`, `crawl-2026-04-22-agentic-web-ricmac` — the tag mirrors the concept page's filename). They are legitimate. Also note `tag_audit.py`'s `is_composite_kebab_tag` requires `all(w.isalpha())` — tags with digits (date-prefixed crawl tags) are never flagged as composites by design. Trust the canonical audit, not the grep.

## 3. --no-verify is CONDITIONAL, not unconditional

The cron prompt says to commit with `--no-verify` (chicken-and-egg during normalization). **On a 0-violation clean run there is no chicken-and-egg** — commit the log entry normally and let the pre-commit tag validator pass (verified: "Tag validation passed"). Reserve `--no-verify` for runs where normalization actually changed tags and the hook would block mid-fix state.

## 4. Clean-run bookkeeping (no page changes)

Even a clean run commits exactly one thing: a `## [YYYY-MM-DD] tag-audit-weekly | CLEAN — 0 violations` entry prepended to `wiki/log.md` (via write_file to /tmp script then python3, insert after the header block before the first `## [`, never patch on `---`). Also verify `git config core.hooksPath` = `.githooks`. Scope-stage ONLY `wiki/log.md` — the worktree typically carries unrelated dirty files from concurrent pipelines (skill edits, stray root-level scratch files); do not sweep them.

## 5. Dry-run refusal (repeat of 2026-08-10 lesson, confirmed again)

`tag_normalization.py --dry-run` listed 855 pages on a fully clean wiki. Zero of those were violations — all preference rewrites of valid tags. Never run wholesale normalization when `tag_audit.py` reports 0 non-SCHEMA tags, regardless of dry-run page count.
