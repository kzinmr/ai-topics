# Missing-Page Escalation Queue: Close by Aliasing (+ the log.md Bulk-Rewrite Trap)

Session: 2026-11-30 wiki-watchdog-fix. Closed the 5-item HIGH queue that the
2026-11-27 weekly graph analysis escalated and that had sat untouched for 3 days.

## The core lesson: most "missing page" escalations are NOT missing pages

All 5 escalated items resolved to **existing canonical targets** — not genuinely
missing content requiring stubs. Before creating any stub, run this triage:

```bash
# 1. Does a fuzzy/canonical counterpart already exist?
ls wiki/entities/ | grep -i <keyword>
ls wiki/concepts/  | grep -i <keyword>
# 2. Is the target a subdir page mislinked as a flat concept?
ls wiki/concepts/<family>/ | grep -i <keyword>
# 3. Does the "missing" slug appear in some page's aliases: block?
grep -rn '<slug>' wiki/entities/*.md | grep -i alias
```

**Skill rule being applied** (see `missing-target-hub-aliasing.md`): alias to the
canonical page or dir-hub slug — do NOT create a stub.

## The 5 mappings (reusable canonical-target facts)

| Dangling link | Refs | Canonical target | Class |
|---|---|---|---|
| `[[entities/cursor]]` | 19 (16 bare + 3 display) | `[[entities/cursor-ai]]` | slug drift, `aliases: ["Cursor"]` existed |
| `[[entities/huggingface]]`, `[[concepts/huggingface]]` | 9 | `[[entities/hugging-face]]` | hyphenation + wrong namespace |
| `[[entities/ben-clavie]]` | 9 | `[[entities/benjamin-clavie]]` | spelling variant, `aliases: [bclavie]` existed |
| `[[concepts/claude-opus-4-7]]` | 10 | `[[concepts/claude/opus-4-7]]` | **file existed** — flat-path vs subdir drift |
| `[[concepts/intelligence-explosion]]` | 8 | `[[concepts/recursive-self-improvement]]` | concept has no own page → nearest canonical concept |

Two distinct sub-classes worth remembering:
- **Subdir-drift** (`claude-opus-4-7`): the page exists at `concepts/claude/opus-4-7.md`
  but was linked flat. This is the single most common false "missing page" — always
  `ls` the family subdirectory before concluding the page is absent.
- **Nearest-canonical redirect** (`intelligence-explosion` → `recursive-self-improvement`):
  when a concept genuinely has no page, prefer redirecting to the closest existing
  concept that discusses it over minting a thin stub. Grep the candidate body for the
  term first (`grep -in 'intelligence explosion' <candidate>.md`) to justify the mapping.

## Alias additions (make old references discoverable)

After rewriting links, add the old slug to the canonical page's `aliases:` so legacy
references (in `raw/`, `queries/`, git history) still resolve in Obsidian. Handles both
frontmatter shapes:
- block form: append `  - "entities/cursor"` under `aliases:`
- inline form: `aliases: [HuggingFace, HF, entities/huggingface, concepts/huggingface]`
- no `aliases:` field at all → insert after `title:`:
  ```yaml
  title: "..."
  aliases:
    - intelligence explosion
    - concepts/intelligence-explosion
  ```
Also bump `updated:` to today on alias-only edits (see tag-audit-session-2026-08-17).

## 🛑 CRITICAL TRAP — bulk link rewrites silently mangle log.md

The rewrite script (literal `str.replace()` over `os.walk('wiki')`) hit `wiki/log.md`
because historical watchdog entries **quote the very broken links being fixed**:

```
-FIX `[[entities/huggingface]]` → `[[entities/hugging-face]]` in ...
+FIX `[[entities/hugging-face]]` → `[[entities/hugging-face]]` in ...   # nonsense
```

The fix record becomes a no-op self-reference, erasing the audit trail of what was fixed.

**Rule: exclude `log.md`, `raw/`, and `queries/` from every bulk wikilink rewrite.**

```python
SKIP_TOP = {'raw', 'queries'}          # immutable / historical
for root, dirs, files in os.walk('wiki'):
    if '_archive' in root: continue
    parts = root.split(os.sep)
    if len(parts) > 1 and parts[1] in SKIP_TOP: continue
    for f in files:
        if f == 'log.md' or f == 'log.md.bak': continue   # <- easy to forget
        ...
```

If you already mangled log.md: `git checkout -- wiki/log.md` (it was committed clean,
so revert is lossless). Then re-run only the content pages.

**Post-rewrite content-loss check** (distinguishes rewrite from deletion):
```bash
git diff -U0 -- wiki/ | grep -E '^-' | grep -v '^---' | head -20
# every removed line must have a matching + line that is just the slug substituted
git diff --stat -- wiki/   # insertions ≈ deletions for a pure rewrite
```

## Residual "dangling" hits after the fix are EXPECTED — do not chase them

After committing, a whole-wiki `grep -rl` still finds the old slugs. Verify the
distribution before worrying:
```bash
for s in entities/cursor]] entities/huggingface]]; do
  echo "--- $s"; grep -rl "\[\[$s" wiki/ | grep -v _archive | sed 's|wiki/||;s|/.*||' | sort | uniq -c
done
```
Legitimate residue lives only in:
- `log.md` / `log.md.bak` — historical records (the `.bak` is gitignored on purpose,
  see commit `16bdbafea wiki: untrack log.md.bak`; never re-track or "clean" it)
- `queries/wiki-graph-analysis-weekly-*.md` — report snapshots quoting reference counts
- `raw/articles/*` — Layer 1, immutable

If any residue appears in `entities/`, `concepts/`, `comparisons/`, or `events/`, that
is a real miss — fix it.

## Other verified-this-run facts

- **`wiki_health.py --json` exceeded 200s** and timed out in `terminal()`. The 0.28s
  figure in SKILL.md is not reliable under load. Do not block on it — run the independent
  live checks instead (index corruption greps, `validate_index.py`, no-frontmatter walk,
  tiny-file scan, `grep -rn '^|- \[\[' entities/ concepts/`, log.md H1 + orphan `###`).
  Timeout budget if you must run it: `timeout=320`.
- **Fresh prepend ALWAYS buries `# Wiki Log`** (landed at line 14). Ran
  `config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py`
  → "header restored, 336 entries preserved, 0 pipe corruption". Verified
  `grep -c '^# Wiki Log'` == 1 afterwards.
- **Stale recommendations from the 74h-old graph report must be re-verified, not executed.**
  The 11-27 report's MEDIUM "create dir-hub index.md for browser-agent/training" was
  already done upstream in `1dfe15ae9` — both `index.md` files existed and were registered
  in `index.md`. Always `[ -f wiki/concepts/<dir>/index.md ]` and grep the main index
  before acting on a report recommendation.
- **`git commit` staged-file scoping**: `git diff --name-only -- wiki/ | xargs git add --`
  staged exactly the 40 touched files; pre-commit tag validator passed all 40, so no
  `--no-verify` was needed. Unrelated dirty `config/hermes/skills/**` changes were left alone.
- **Sibling-write warnings** from `patch` on `cursor-ai.md` / `hugging-face.md` /
  `recursive-self-improvement.md` were benign — confirmed additions-only via
  `git diff -U0`. Don't blindly re-read-and-rewrite on the warning; diff-verify instead.
