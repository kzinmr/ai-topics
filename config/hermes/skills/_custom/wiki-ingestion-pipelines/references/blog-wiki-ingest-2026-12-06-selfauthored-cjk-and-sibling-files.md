# blog-wiki-ingest — 2026-12-06 (run 20261206T100044Z)

Three ingest-side lessons not carried by SKILL.md. Validated against a 4-take / 2-reference batch
(1 new entity page, 5 existing pages updated, commit `f7d944725`, 8 files +169/−12).

## 1. The CJK pre-commit gate fires on YOUR OWN prose, not only copied triage fields

SKILL.md's "Pitfall 4: Japanese/CJK content gate" frames the third validator as: triage JSON has
`reason_ja`/`summary_ja`, so translate before copying into `wiki/log.md`. That is the *copying*
case. The case that actually blocked this commit was **self-authored English content containing
CJK glyphs**:

```
❌ BLOCKED: Japanese content introduced to previously clean files:
   NEW FILE with Japanese content: wiki/entities/stepfun-step-5.md
   NEW Japanese introduced to clean file: wiki/index.md
```

Nothing was copied from the triage JSON into either file. The trigger was a native-script company
name I added as a parenthetical gloss — `**StepFun** (阶跃星辰)` — written into the new entity
page, and the *same* gloss echoed into the `index.md` summary line. Two files flagged, one of
which (index.md) is a file I only appended one bullet to.

**Rule: write all non-`raw/` wiki content in ASCII-only English from the first draft, including
company/product/person names.** Do not add native-script glosses "for precision" — they are
attractive when writing a Chinese/Japanese lab or model page and they will block the commit.

**How to fix (do this, not `--no-verify`):** delete the CJK parenthetical with `patch`, re-`git add
wiki/`, re-commit. All three validators then pass unchanged. `--no-verify` remains reserved for
tag-taxonomy noise you genuinely cannot register in SCHEMA.md — this gate is real policy
("All non-raw/ wiki content must be in English"), so skipping it is wrong even though the hook
prints the suggestion.

**Pre-flight before the first commit** (cheaper than a blocked commit round-trip when authoring
pages about non-English-named entities): scan the staged diff for non-ASCII outside em-dashes and
typographic quotes —

```bash
cd ~/ai-topics && git diff --cached -- wiki/ | grep -nP '[^\x00-\x7F]' \
  | grep -vP '(—|–|‘|’|“|”|→|≥|≤|×|·|…|²|³|≈|∈|∞)'
```

Anything the second `grep` leaves is a likely gate trigger. Legitimate non-ASCII in wiki prose is
limited to typography and math; CJK/Cyrillic/Arabic in a non-`raw/` page is a defect.

## 2. Sibling subagents edit the same wiki pages mid-session — verify your edit survived

Three separate `patch` calls returned:

```
_warning: .../entities/openai.md was modified by sibling subagent
'8c062b35-...' but this agent never read it. Read the file before writing to avoid
overwriting the sibling's changes.
```

on `entities/openai.md`, `concepts/ai-regulation-2026.md`, and `index.md`. This is the parallel
07:00–07:50 UTC window (blog-ingest → blog-triage → blog-wiki-ingest plus the newsletter chain),
where siblings write the same hot pages — `entities/openai.md` and `wiki/index.md` are the
highest-contention files in the repo.

Do **not** reflexively re-read-and-rewrite. `patch` already applied your change; what you need is
to confirm it is still there and that you did not clobber the sibling. Cheap deterministic check
after each contested patch, instead of trusting the tool's success flag:

```bash
cd ~/ai-topics
wc -l wiki/entities/openai.md                 # expect pre-edit count + your delta (812 -> 822)
grep -c "January 30, 2027" wiki/entities/openai.md   # grep YOUR unique inserted string
```

If the count grew by your expected delta and your unique string is present, the edit survived and
the sibling's content is intact — continue. Only re-read fully if the delta is wrong (a sibling
rewrote underneath you). The earlier SKILL guidance "sibling-write warning ⇒ re-read then re-patch"
is for the *delete-restore* case; for plain append-section edits the count+grep probe is sufficient
and avoids a needless context blowup on an 800-line page.

Corollary for the post-run verification loop: verify **every** non-skip `candidate_wiki_path` by
grepping your unique inserted fact in the page BODY (`Rick Chavez Zbur`, `Justin Drake`, `v0.2a0`,
`Goldwasser`, `January 30, 2027`), not by the tool's reported success. A sibling can drop an edit
between your patch and the commit.

## 3. `git pull --rebase` blocked by sibling-uncommitted files → just `git push`

The AGENTS.md push recipe is `git pull --rebase && git add wiki/ && git commit && git push`. Here
`git pull --rebase` aborted:

```
error: cannot pull with rebase: You have unstaged changes.
```

The unstaged changes were **another agent's** in-flight edits under
`config/hermes/skills/_custom/**` (skill files being rewritten concurrently). Do NOT `git stash`
these — you would be silently reverting a sibling's work-in-progress, and the stash may outlive
its session.

Correct sequence when your own commit is already made and only siblings are dirty:

```bash
cd ~/ai-topics
git status --short | head          # confirm the dirty files are NOT yours
git push                           # fast-forward-safe if no upstream divergence
```

If the push is rejected for non-fast-forward, rebase only your commit rather than stashing the
tree: `git fetch && git rebase origin/main` works while the sibling files stay dirty **iff** the
inbound commits do not touch those exact paths. When they do collide, leave the sibling files
alone and resolve only your own paths, then push. Never `git checkout -- <sibling path>` or
`git stash` to unblock a push of your own commit.

## 4. Confirmed-good: pre-run `ok:false` is usually a false alarm — read the checkpoint

The pre-run script reported `{"ok": false, "error": "failed to parse JSON response from
blog-triage output", "output_path": ".../2026-12-06_10-26-53.md"}`. The pipeline checkpoint
`cron/data/blog_ingest/triage_latest.json` was fully valid (20 decisions, 4 take / 2 reference /
14 skip) and its `checkpoint_run_id` (`20261206T100044Z`) matched `latest.json`'s `run_id`. Consumed
directly, no rebuild — this is the documented `ingest-pre-run-parse-false-alarm.md` pattern, and it
fired exactly as described. Worth repeating because the 110 KB output-file size makes the parse
failure look real: **validate the checkpoint before entertaining a rebuild.**

```bash
python3 -c "
import json,collections
d=json.load(open('/opt/data/.hermes/cron/data/blog_ingest/triage_latest.json'))
print(d.get('checkpoint_run_id'), len(d['decisions']),
      collections.Counter(x['recommended_action'] for x in d['decisions']))"
```

Also confirmed: `archive_triage.py blog --keep-reference` is idempotent — the triage stage had
already written `wiki/raw/archived/triage/blog/2026-12-06_20261206T100044Z.json`, so the ingest-side
re-run returned `{"ok": true, "message": "All items already archived (dedup)", "archived": 0}`.
Verifying the archive file directly (`d['decisions']`, 16 items, `body_excerpt` present on all) is
the check that matters, not the script's stdout verdict.
