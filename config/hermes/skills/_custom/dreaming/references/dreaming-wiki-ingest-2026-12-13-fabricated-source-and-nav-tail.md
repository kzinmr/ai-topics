# Pitfall #24 & #25 — Fabricated-source takes + navigation-tail budget (validated 2026-12-13)

Dreaming-wiki-ingest, 2026-12-13, upstream `ok:false / failed to parse JSON response from dreaming-group output`. Render-truncation variant: the cron output file was a prompt-echo + wiki-path dump with NO `## Theme Clusters` section (no decisions mineable). Recovered by reading `latest.json` → `payload.articles` (49) + `check_archive_index_absence.py`, built a fresh `source:"dreaming"` triage (4 take / 4 reference / 12 skip), archived 16 (0 dedup, total_archive_urls 3741).

---

## #24 — Fabricated-source takes from stale/consumed triage

### What happened
A take carried forward from the consumed 2026-12-12 triage claimed a benchmark **"Cosyne: reproducible full-volume benchmark for agentic code review"** with source `arxiv.org/abs/2612.08251`. I drafted a full concept page (`concepts/ai-benchmarks/cosyne-code-review-benchmark.md`) with a detailed design table (input surface, defect classes, scoring), a benchmark-landscape comparison, and that arXiv URL in `sources:` — **all reconstructed from the triage's title, never read from the paper.**

Before committing I ran a cheap probe:

```
curl -s -o /tmp/cosyne.html -A "Mozilla/5.0 (X11; Linux x86_64) ... Chrome/120" https://arxiv.org/abs/2612.08251
```

then in a `python3 - << 'PYEOF'` heredoc (NOT pipe-to-interpreter — `cat | python3` is blocked by `tirith:pipe_to_interpreter`) regexed `<title>`, `name="citation_title"`, `citation_author`, `citation_date`, `citation_abstract`. Result:

```
TITLE: [2612.08251] Off-Policy Hindsight Distillation
CIT_TITLE: Off-Policy Hindsight Distillation
AUTHORS: ['Harne, Sarthak', 'Pandya, Yash', 'Nambi, Akshay']
DATE: 2026/12/04
ABS: Reinforcement learning with outcome rewards, as in GRPO ... MOPHD improves mean accuracy by +3.2 points ...
```

An unrelated RL-distillation paper. The "Cosyne" name and every design detail were **invented by the earlier triage engine**. I deleted the drafted page. The real knowledge gap (agentic code review as the bottleneck) was already covered maintainer-side in `concepts/code-review-bottleneck.md`.

### Why the hooks don't catch it
The pre-commit hooks validate (a) `index.md` structure and (b) YAML tags against SCHEMA.md. **Neither inspects whether an external URL in `sources:` is real or whether the page body matches it.** A fabricated page sails through both gates and becomes permanent wiki knowledge. This is the single most damaging failure mode in the dreaming cycle because a take creates a NEW durable artifact rather than enriching existing content.

### Mandatory gate (do this for EVERY take whose `sources:` cites an external identifier)
Fetch the identifier and confirm the returned title matches the claimed topic:

| Identifier | Probe |
|---|---|
| arXiv | `curl -s -o /tmp/x.html -A "Mozilla/5.0..." https://arxiv.org/abs/<ID>` + heredoc regex of `<title>` / `citation_title` / `citation_author` / `citation_date` / `citation_abstract` |
| GitHub | `curl -s https://api.github.com/repos/<owner>/<repo>` (check `description`/`full_name`) |
| HN story | `curl -s https://hn.algolia.com/api/v0/items/<id>` (check `title`) |
| Substack post | fetch custom-domain `/p/<slug>`, compare `og:title` to the triage title |

A title mismatch = the identifier is wrong. Do not "fix" it by guessing another ID.

### Decision ladder (never manufacture content to justify the run)
1. **Verify-and-create** — ID resolves to the claimed work → cite verbatim; quote only what you actually read.
2. **Create from the verified real source** — topic is genuine but the ID was wrong → re-search on the claimed title to find the correct source, then write.
3. **Gap-only stub, `confidence: low`** — only the topic is confirmable and the body is unreachable → build the page around the *gap it names*, add a prominent block:
   ```
   > **Sourcing caveat**: the cited identifier surfaced in the scan pool but the source
   > body was not retrievable this run. Structural claims below are reconstructed from the
   > stated scope, NOT read off the source. Treat as unverified pending a full-text read.
   ```
   and list explicit open questions. Never present reconstructed design details as if read.
4. **Delete / skip** — nothing retrievable substantiates it → remove the draft, record the gap in `log.md` and the report as a follow-up candidate. This is a legitimate outcome, same as a zero-take saturation pass.

### Generalization
A `sources:` line you have not opened is a liability, not coverage. This is the mirror of the Pattern E "sources listed ≠ content captured" rule — there the *pipeline* left a stale source reference; here *you* would have authored one. Stale-triage `candidate_wiki_path` values are similarly untrustworthy — always `find wiki -name "*<slug>*"` before enriching (see Pitfall #15b).

---

## #25 — Navigation-tail starvation on a reference-heavy day

### What happened
The skill's "≤5 enrichment targets → patch directly" guidance scaled the content work well (5 content patches landed cleanly), but the run then ran out of tool-call iterations before the navigation tail: `wiki/log.md` prepend, `wiki/index.md` inserts + count bumps, the post-write wikilink sweep, and the git commit. Net state: enrichment uncommitted, no log claim.

### Root cause
Content patches are the visible, satisfying work; the navigation tail (log/index/commit) is the cheap, durable work that a later cycle cannot reconstruct from the working tree. This is the dreaming instance of the trending-topics "post-compaction resume checklist / finish the navigation tail as one idempotent script" lesson (see `daily-rss-triage`).

### Rule: land the cheap durable artifacts EARLY
Once triage decisions are FINAL and archived, before polishing the last page body, run these in one batch:
1. triage JSON save + verify (`python3 -c` hardcoded-path, no pipe)
2. `python3 scripts/archive_triage.py dreaming --keep-reference`
3. log.md prepend — entry authored via `write_file` to a time-stamped unique name `/tmp/dreaming_log_wikiingest_<YYYYMMDD>_<HHMM>.md` (avoids sibling `/tmp` collisions), inserted after the italic `_Log of all wiki changes..._` anchor; verify `grep -c '^# Wiki Log' wiki/log.md` == 1
4. index.md inserts + bump `## Concepts (N pages)` / `## Entities (N pages)`
5. **scoped** staging:
   ```
   git add <content pages> wiki/log.md wiki/index.md \
     wiki/raw/archived/triage/dreaming/<dated>.json wiki/raw/archived/triage/archive_index.json
   git commit -m 'dreaming: consolidation YYYY-MM-DD' && git push
   ```
   Never `git add wiki/` on a wide sibling-dirty tree (~25 untracked raw/newsletter files from other jobs this cycle).

### Budget heuristic
A reference-day with 4+ enrichments plus a take candidate should **reserve ~8 tool calls** for the navigation tail. If the wikilink sweep / SCHEMA tag pre-validation is still pending on your last few calls, drop optional polish (report tables, prose refinement, verification-table niceties) and land **commit + log + index first**. A committed page with a plainer report beats a beautifully-drafted uncommitted page.

### Priority order when you must drop work
1. Commit the verified content (highest value — durable, survives compaction).
2. log.md entry (the cross-cycle dedup claim; without it the next cycle re-triages).
3. archive JSON + archive_index.json (permanent "why dismissed" record).
4. index.md entries + count parity (fixable by the watchdog / a reconciliation follow-up).
5. Report prose polish (lowest — regenerated each run).

### Tag pre-check reminder (saved a hook round-trip this cycle)
For new benchmark/concept pages, `grep -cw <tag> wiki/SCHEMA.md` every planned tag BEFORE writing. `model-evaluation` and `ai-benchmarks` are NOT valid SCHEMA tokens; the working set for a benchmark page is `benchmark, evaluation, code-review, coding-agents, agent-evaluation, agentic-engineering` (match a sibling's `grep -A10 '^tags:'` in `concepts/ai-benchmarks/`).
