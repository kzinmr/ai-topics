# newsletter-wiki-ingest — 2026-11-26 (run 20261126T101133Z)

Single-take run: SemiAnalysis "Evaluating Recent Model Releases on GDPx". Patterns worth reusing.

## 1. pre-run script `ok:false` parse failure → read the checkpoint directly (re-confirmed)

The job's `## Script Output` block reported:
```json
{"ok": false, "error": "failed to parse JSON response from newsletter-triage output",
 "output_path": ".../cron/output/<triage-job-id>/<ts>.md"}
```
This was a **false alarm** — the triage agent's markdown output wrapper confused the script's JSON extractor, but the canonical checkpoint `~/.hermes/cron/data/newsletter/triage_latest.json` parsed cleanly. FIRST action on any ingest-side parse failure: `python3 -c "import json;d=json.load(open('<pipeline>/triage_latest.json'));print(d['checkpoint_run_id'],len(d['decisions']))"`. Only if THAT fails do you fall back to the `cron/output/.../<ts>.md` `## Response` block.

**Verify freshness before trusting the checkpoint**: compare `d['checkpoint_run_id']` to the run_id embedded in the current newsletter `latest.json` `_checkpoint.run_id`. Match ⇒ fresh, proceed. (Same rule as the triage-side "pre-run parse false alarm".)

## 2. Dual-source coverage gap: existing page records the EVENT, not the OFFICIAL DATA

`concepts/semianalysis-gdpx.md` (created 11-10) carried only the launch-day fact "Opus 5.5 = 12%". The 11-26 newsletter is the **first official leaderboard update** with a completely different dataset (GPT-6.2 Astra 19.3% #1, Fable 5.2 16.4%, classifier-excluded variant, per-domain + cost tables). The page existed AND was on-topic but had **zero coverage of the article's specific numbers** ⇒ genuine ★★★★☆ existing-page update, NOT a skip.

Test that decided it: does the existing page enumerate the SPECIFIC items/numbers the article introduces? The page title/topic matching is irrelevant. `grep` the version/figure strings across the WHOLE wiki first; if they only appear incidentally, it's a real gap even though a rich page "about the same thing" exists.

## 3. raw file may be a LINK-DIGEST stub — re-fetch the article body for the take

The `raw_path` for a Substack/SemiAnalysis candidate is often **only the extracted tracking/redirect URL list** (here 20 lines, all `substack.com/redirect/...` + `app-link/post?...`), no body. Do NOT triage/edit from `source_name` + the raw stub. For a `take`, curl the canonical publication URL (`newsletter.semianalysis.com/p/<slug>` for SemiAnalysis — the `newsletter.` subdomain is curleable) and extract `<p>` paragraphs. SemiAnalysis intermittently returns full body despite paywall; always test the HTML.

## 4. Persist the recovered body as a durable raw source — the triage `body_excerpt` is not enough

The triage JSON's `body_excerpt` is 200-300 chars — insufficient to audit or re-edit the page later. Save the FULL fetched body as `raw/newsletters/<date>-<slug>-full-body.md` with frontmatter (`title`, `source`, `publisher`, `publication_id`, `access`, `tags:[newsletter,raw]`), reference it from the page's `sources:` frontmatter AND the Sources section. Verify every number in the page against this file, not against the triage summary.

## 5. Dangling-wikilink sweep before commit (hooks do NOT check `[[links]]`)

pre-commit runs validate_index + tag validator only — **it never verifies `[[wikilinks]]` resolve**. This run fixed three dead links created/legacy in the edited page. Cheap sweep to run before `git add wiki/` (a `python3 -c` one-liner over the edited files, no pipe-to-interpreter):

```python
import re,os
for p in <edited_files>:
    for l in set(re.findall(r'\[\[([^\]|#]+)', open(p).read())):
        if not os.path.exists('wiki/'+l.strip()+'.md'): print(p,'DANGLING:',l)
```
Distinguish NEW dangling links you introduced (must fix) from PRE-EXISTING repo-wide ones (e.g. `[[entities/metr]]`, `[[raw/articles/...]]` appear dangling across many pages — leave them). Fixes seen: `[[concepts/ai-evals]]`→`[[concepts/evaluation/ai-evals]]`, `[[concepts/benchmark-integrity]]`→`[[concepts/ai-benchmarks/benchmaxxing]]`, and DE-LINK any `[[entities/<x>]]` where no such page exists (plain text, not a new page).

## 6. Sibling-write `_warning` on patch is usually STALE — but always re-read the section

`patch` returned `_warning: ... modified by sibling subagent '<uuid>' but this agent never read it` on several pages, yet `git status` showed only my edits and `sed -n` showed content intact with no sibling commits in `git log`. The warning fired on files I *had* just read; treat it as noise **only after** re-reading the exact section you're about to overwrite and confirming `git log --oneline -3` has no unexpected sibling commit. If a sibling commit DOES exist, re-read the whole file before the next patch.

## 7. log.md prepend with NO H1 title line

`wiki/log.md` has no `# ` heading — but its first line IS a literal `# Wiki Log` H1 in this repo's current state, plus an italic subtitle. Anchoring a prepend script on a line starting with `# ` would bury or destroy an entry heading. Safe recipe (used here): `head -3 log.md > new; echo >> new; cat /tmp/entry.md >> new; tail -n +4 log.md >> new; mv new log.md`, then `head -8` + `tail -3` to verify the previous newest entry survived intact.

## 8. archive_triage.py dedup is idempotent

`archive_triage.py newsletter --keep-reference` printed `"All items already archived (dedup)"` / `archived: 0` because the **triage** step already archived the skip+reference subset. This is expected — archiving lives at the triage stage for newsletter/blog (dreaming archives at ingest). Re-running at ingest is a harmless confirmation, not a failure.
