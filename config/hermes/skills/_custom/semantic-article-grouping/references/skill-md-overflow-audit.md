# SKILL.md overflow audit — semantic-article-grouping (2026-12-22)

`SKILL.md` measured **100,620 chars** against `skill_manage`'s hard **100,000 limit**. Any
`action='patch'` that adds net characters is rejected outright:

```
SKILL.md content is 101,808 characters (limit: 100,000).
Consider splitting into a smaller SKILL.md with supporting files in references/ or templates/.
```

So **new knowledge cannot be added to SKILL.md at all** until ~700+ chars are removed. The skill's
own rule — "add new dated patterns ONLY as `references/` files" — is the only viable path. Future
agents find them via the existing glob instruction
("`references/newsletter-triage-2026-*.md` … glob them; do not enumerate here"), so a self-explanatory
filename is enough; a SKILL.md pointer is a nice-to-have, not a requirement.

## Root cause

The "Key Patterns to Recognize" pointer block has accumulated **40+ per-dated-file parentheticals**
(one per `newsletter-triage-2026-MM-DD-patterns.md` / `blog-triage-*` / `blog-wiki-ingest-*`). Each
parenthetical restates what its reference file already contains, so its marginal value is routing —
which the glob line already provides.

## Prepared compaction (net-negative; apply one patch at a time)

1. **Collapse the dated pointer block** to the glob line + ≤5 canonical files
   (`blog-triage-2026-11-23`, `blog-triage-2026-12-02`, `blog-triage-2026-12-03`,
   `blog-triage-2026-12-06`, `newsletter-triage-2026-12-09`). Est. saving 3–4 KB. Safe: every
   dropped detail lives in its own `references/` file.
2. **Deduplicate pitfall prose** that also exists in a reference:
   - cron `execute_code`-blocked guidance appears ≥3× (Cron Job Context, Output Structure Option B,
     the 12-06 pointer) — keep one.
   - `log.md` prepend `## [` anchor rule — inline section + 2 dated pointers; keep the inline one.
   - "search_files target='files' is a content regex, not a glob" — stated twice in Coverage Gap
     Analysis.
3. **Delete superseded pointers**, e.g. the 12-06 `newsletter-triage` pointer (0-hits topic +
   1-line intro → reference), subsumed by `newsletter-triage-2026-12-22-patterns.md` §4.

Observed compounding descent as edits landed: 101,808 → 101,388 → 100,826 → 100,744 → 100,733 →
100,620. Each rejection reports the new would-be total — use it as the budget readout.

## How skill_manage behaves here (worth knowing before retrying)

- `patch` validates the **resulting** file length, not the diff. Delete-only patches always succeed;
  a patch that adds text must delete at least as much in the same call.
- A rejected patch still reports the would-be total — read it instead of probing repeatedly.
- Omitting `name` yields `Skill '' not found in active profile 'default'`, which looks like a
  missing-skill error but is a missing-argument error.
- `action='write_file'` into `references/` is **not** subject to the SKILL.md cap — that is the
  overflow target.
