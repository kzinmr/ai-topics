# X Accounts Scan — Pre-Commit Verification (new pages)

Two verification steps that the x-accounts-scan -> wiki ingest pass must run before `git add`/`commit`, learned live 2026-11-30. They complement the commit/staging pitfalls in `x-scan-pitfalls.md`.

## 1. Wikilink targets are NOT validated by the pre-commit hook — grep them yourself

The pre-commit hook validates `index.md` consistency and the tag taxonomy (against `wiki/SCHEMA.md`), but it does **NOT** validate `[[...]]` wikilink targets. A dangling link commits silently and leaves an orphan reference.

After authoring any NEW concept/entity page from a scan post, extract every `[[target]]` and check the file exists:

```bash
cd ~/ai-topics
# paste the wiki/ paths you referenced in the new page's Related / body:
for t in concepts/pedagogical-rl concepts/multi-teacher-on-policy-distillation \
         entities/omar-khattab entities/late-interaction; do
  [ -f "wiki/$t.md" ] && echo "OK   $t" || echo "MISS $t"
done
```

Common miss: inventing `[[concepts/grpo]]` (no such page) or `[[concepts/self-improvement]]` when the real page is `[[concepts/agents-self-improvement-learning]]`. Fixes: either point at the real existing page, or drop the wikilink to plain prose ("GRPO"). Grep sibling `concepts/`/`entities/` listings before coining a target:

```bash
ls ~/ai-topics/wiki/concepts/ | grep -iE "grpo|self-improv|self-distill"
```

## 2. `patch` rejects identical old/new — the insert-a-section shape

When inserting a new section (e.g. `## Recent X Activity`) into an entity page after reading it back with `read_file` offset/limit pagination, it is easy to paste the same block into both `old_string` and `new_string`. `patch` then errors `old_string and new_string are identical` and makes no edit.

Reliable insert shape: anchor `old_string` on the **existing trailing structure you want to split** (the last list bullet joined directly to the next `## Heading` with no blank line between them), and put **the new section plus that same trailing structure** in `new_string`. Never read the slice back and submit it unchanged. Re-read the whole file (not a paginated slice) when the slice is what confused the copy.

## Tag check is still required first

Before committing a NEW page, grep every frontmatter tag against `wiki/SCHEMA.md` (the hook blocks unknown tags). Verified-valid RL/distillation tags this session: `concept`, `reinforcement-learning`, `on-policy-distillation`, `self-distillation`, `training`, `model-training`. See `x-scan-pitfalls.md` for the full tag-taxonomy blocker rule.
