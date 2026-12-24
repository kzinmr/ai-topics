# Post-commit archive re-run DESTROYS the dated archive JSON (merge-fix does not prevent it)

**Validated 2026-12-24 (dreaming-group, run `20261224T180037Z`).**

## Rule

**Run `scripts/archive_triage.py dreaming --keep-reference` exactly ONCE per cycle,
immediately before `git add`.** Never call it a second time to "verify" or "confirm" the
result — including after the commit has already landed.

## What happens

The 2026-08-23 merge fix (commit `171e037c`) makes a same-`triage_run_id` re-run **rewrite the
dated JSON in place** rather than clobber it. That fixed the original pre-commit clobber but
created a post-commit failure mode: on a re-run every decision URL is already in
`archive_index.json`, so the merge recomputes a near-empty delta and writes it back over the
committed file.

Concrete 2026-12-24 sequence:

1. `archive_triage.py dreaming --keep-reference` → `candidates: 5, new_archived: 5,
   dedup_skipped: 0, total_archive_urls: 3983 → 3988`. Dated file = 85 lines / 5 decisions.
2. Stage explicitly (`git add wiki/raw/archived/triage/dreaming/2026-12-24_20261224T180037Z.json
   wiki/raw/archived/triage/archive_index.json` + the 3 content pages + `log.md`), commit
   `7dce19673`, push. ✅ 8 files, both hooks green.
3. **Verification re-run of the same archive command** → same stdout (`new_archived: 5`,
   because it re-reads the on-disk triage JSON, which still holds the same 5 skip/reference
   items). But `git diff --stat wiki/raw/archived/triage/` then showed:

```
 wiki/raw/archived/triage/archive_index.json                    |  2 +-
 .../dreaming/2026-12-24_20261224T180037Z.json                  | 42 +---------------
 2 files changed, 2 insertions(+), 42 deletions(-)
```

`grep '^+'` on that diff returns **only** two lines — `"updated"` and `"archived_at"`
timestamps. i.e. the permanent "why dismissed" record for 5 decisions was wiped in the
worktree, leaving pure timestamp churn.

## Detection

Right after any archive invocation, before `git add`:

```bash
cd ~/ai-topics && git diff --stat wiki/raw/archived/triage/
# large DELETIONS on the dated file you just committed = clobber
git diff wiki/raw/archived/triage/ | grep '^+' | grep -v '^+++' | cut -c1-160
# if the only additions are "archived_at"/"updated", it is timestamp churn + a clobber
```

Cheaper post-commit sanity check (read instead of re-run):

```bash
python3 -c "import json;print(len(json.load(open(
'/opt/data/ai-topics/wiki/raw/archived/triage/dreaming/2026-12-24_20261224T180037Z.json'))['decisions']))"
# must equal the number reported as new_archived
```

## Recovery

```bash
cd ~/ai-topics && git checkout -- \
  wiki/raw/archived/triage/archive_index.json \
  wiki/raw/archived/triage/dreaming/<date>_<run_id>.json
```

No index repair is needed — the *committed* `archive_index.json` is the monotonic superset, and
`git checkout` restores it. The URL index never shrinks; only the dated decisions array is
fragile.

## Correct ordering for the whole cycle

1. Triage decisions finalized (including filesystem-scan discoveries) → write `triage_latest.json`.
2. **Apply enrichments to pages** (this is what took longest, and where new candidates surface).
3. **Then** run `archive_triage.py` once.
4. Stage explicitly: 3 content pages + `log.md` + dated archive JSON + `archive_index.json`
   (+ any raw articles your takes newly committed).
5. `git commit -m …` → hooks → `git push`.
6. Verify by **reading** committed files (`git show --stat HEAD`, `grep -c`, json decision count),
   never by re-invoking the archive script.

## Related

- Pitfall #22 (pre-commit same-run-id clobber, the original; merge fix `171e037c`),
  Pitfall #20 (`git pull --rebase` after uncommitted archive),
  Pitfall #23 ("All items already archived (dedup)" absolute-saturation signal).
- Sibling trap: `archive_triage.py` prints `archive_path` under the `/opt/data/.hermes/home/…`
  symlink prefix. That IS the canonical path (`readlink -f /opt/data/.hermes/home/ai-topics` →
  `/opt/data/ai-topics`). Never `mv` it. Seen again 2026-12-24.
