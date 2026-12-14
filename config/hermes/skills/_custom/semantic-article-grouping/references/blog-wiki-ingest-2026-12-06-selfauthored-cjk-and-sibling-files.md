# blog-wiki-ingest downstream — 2026-12-06 (run 20261206T100044Z)

Triage-side state was clean (valid `triage_latest.json`, 4 take / 2 reference / 14 skip, consumed
directly despite a pre-run `ok:false` parse-failure report — the documented false-alarm pattern).
The downstream `blog-wiki-ingest` agent hit three git/CJK walls the ingest skills don't yet carry.
These are ingest-side, recorded here because `wiki-ingestion-pipelines/SKILL.md` is over its 100k
cap and cannot accept the pointer this run.

## 1. The CJK pre-commit gate fires on SELF-AUTHORED prose, not only copied triage fields

The existing "Pitfall 4: Japanese/CJK content gate" framing says: triage JSON has `reason_ja`,
translate before copying into `log.md`. That is the *copying* case and it was NOT what fired here.
The actual block:

```
❌ BLOCKED: Japanese content introduced to previously clean files:
   NEW FILE with Japanese content: wiki/entities/stepfun-step-5.md
   NEW Japanese introduced to clean file: wiki/index.md
   To skip this check: git commit --no-verify
```

Nothing was copied from the triage JSON into either file. Trigger: a native-script company-name
gloss added for precision — `**StepFun** (阶跃星辰)` — in the new entity page, echoed into the
`index.md` summary bullet. So a brand-new page AND a single appended index bullet both tripped it.

**Rule: non-`raw/` wiki content is ASCII-only English from the first draft, including company /
product / person names.** Native-script glosses are tempting on Chinese/Japanese lab pages but are
defects here. Legitimate non-ASCII is limited to typography (— – '' "" → × · …) and math (≥ ≤ ² ≈).

**Fix, never `--no-verify`:** the hook prints the skip suggestion, but this gate is real policy
("All non-raw/ wiki content must be in English"). Delete the CJK with `patch`, re-`git add wiki/`,
re-commit — the other two validators (index validate, tag taxonomy) pass unchanged. Reserve
`--no-verify` for tag-taxonomy noise you truly cannot register in SCHEMA.md.

**Pre-flight before the first commit** (avoids the blocked round-trip):
```bash
cd ~/ai-topics && git diff --cached -- wiki/ | grep -nP '[^\x00-\x7F]' \
  | grep -vP '(—|–|‘|’|“|”|→|≥|≤|×|·|…|²|³|≈|∈|∞)'
```
Whatever survives the second grep is a likely gate trigger.

## 2. Sibling subagents edit the same hot pages mid-session — verify, don't blindly re-read

Three `patch` calls returned sibling-modified warnings on `entities/openai.md`,
`concepts/ai-regulation-2026.md`, `wiki/index.md` (parallel 07:00–07:50 UTC pipeline window; these
two — `openai.md` and `index.md` — are the repo's highest-contention files). `patch` had already
applied the change, so the right response is a cheap survival probe, not a full re-read of an
800-line page:

```bash
wc -l wiki/entities/openai.md                    # pre-edit count + your delta (812 -> 822)
grep -c "January 30, 2027" wiki/entities/openai.md   # your unique inserted string
```
Count grew by the expected delta AND your string is present ⇒ edit survived, sibling intact,
continue. Full re-read only if the delta is wrong (sibling rewrote underneath you). Extend the
post-run verify loop the same way: grep your unique fact in the BODY of every non-skip
`candidate_wiki_path`, not the tool's success flag — a sibling can drop an edit between patch and
commit. This refines the existing "sibling-write warning ⇒ re-read then re-patch" guidance, which
is really about the delete-restore case.

## 3. `git pull --rebase` blocked by sibling-uncommitted files → push directly, never stash them

AGENTS.md's push recipe (`pull --rebase && add && commit && push`) aborted:
```
error: cannot pull with rebase: You have unstaged changes.
```
The dirty files were a **sibling agent's** in-flight edits under `config/hermes/skills/_custom/**`.
Do NOT `git stash` / `git checkout --` them — that reverts another agent's work-in-progress. Once
your own commit exists: `git status --short` to confirm the dirty paths aren't yours, then `git
push` directly. On non-fast-forward, `git fetch && git rebase origin/main` still works with a dirty
tree as long as inbound commits don't touch those exact paths.

## Also re-confirmed (already documented, noted so next run doesn't re-derive)
- Pre-run `{"ok": false, "error": "failed to parse JSON..."}` with a 110 KB output file = false
  alarm; validate `triage_latest.json` (`checkpoint_run_id` vs `latest.json` `run_id`) BEFORE
  considering a rebuild. It was valid; consumed directly.
- `archive_triage.py blog --keep-reference` is idempotent — triage stage had already archived the
  16 skip+reference items, so the ingest re-run returned `already archived (dedup), archived: 0`.
  Verify the archive FILE (`d['decisions']`, `body_excerpt` on every item), not the stdout verdict.
