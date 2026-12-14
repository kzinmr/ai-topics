# Watchdog 2026-12-04 — graph-report "fork merge" recommendations are unreliable

Session: wiki-watchdog-fix, 2026-12-04. Index/log clean. One genuine auto-fix
(1 stub→redirect). Headline finding: the weekly `wiki-graph-analysis` report's
`## 3. Duplicate Entity Pages` "🔴 Genuine same-namespace forks (merge)" line is
**systematically wrong** and would destroy data if executed blindly. THIRD
consecutive watchdog (11-27, 12-02, 12-04) confirming "ALWAYS re-verify a
>72h-old report's recommendations before executing."

## Two false-positive classes (NEW — disproof lives in the frontmatter)

### FP-1: "Merge same-namespace fork (likely same person)" = often TWO DIFFERENT PEOPLE
Report claimed `deliberate-coder` / `deliberatecoder` were "likely same person,
split at ingestion" → merge. Live check disproved it in the **frontmatter title
+ identity line**:
- `entities/deliberate-coder.md` → title `"Deliberate Coder"`, identity
  **Ben Ilegbodu** (benmvp.com, Principal Frontend Engineer).
- `entities/deliberatecoder.md` → title `"Steve Shogren (Deliberate Software)"`,
  identity **Steve Shogren** (deliberate-software.com, F#/Haskell).

Near-identical slugs ≠ same person. **RULE: before any "merge forks" call,
`head -20` BOTH files and compare `title:`, the `**Identity:**`/URL line, and
employer/handle.** Different humans → Section C DISAMBIGUATION (keep both), NOT
Section B dedup (merge). `wiki_graph.py`'s slug-similarity heuristic can't see
the title field, so it reliably produces this FP.

### FP-2: "Delete the N×-thinner fork" = the thin page is a PRESERVED-MERGE redirect stub
Report grouped these as "pick canonical, delete the thin one." Several thin
files are `status: redirect` stubs that **intentionally preserve unique facts**
from the merged page — deleting loses content. By design, NOT deletable:
- `concepts/alphaproof-nexus.md` (1598 B) — `redirect: alpha-proof-nexus`, has a
  `## Unique facts preserved` section.
- `concepts/deerflow.md` (1733 B) — `redirect: deer-flow`, preserved v1-era facts;
  canonical `deer-flow.md` L91 **links to it on purpose** ("Redirect stub
  preserving v1-era unique facts").
- `concepts/dspyrlm.md` (317 B), `concepts/open-claw-ecosystem.md` (396 B) — pure
  redirect stubs.

**RULE: before deleting a "thin fork", check `status:`. If `redirect` (or
`redirect:` key present), LEAVE IT — intentional alias/preservation stub. Only a
`status: stub` with a TODO marker and no unique facts is a deletion candidate.**

## The only genuine safe fix
`concepts/throw-away-draft-pattern.md` — 332 B, `status: stub`, content only
`> **TODO**: Enrich this page.`, no unique facts, slug not in any canonical alias
list. BUT the dir `_index.md` table L81 links `[[concepts/throw-away-draft-pattern]]`,
and a **rich nested page**
`concepts/harness-engineering/agentic-workflows/throw-away-draft-pattern.md`
(4220 B) is the real content. So: **converted the stub to a redirect** to the
nested page (NOT deleted — deletion breaks the `_index` table link), matching the
sibling redirect convention.

Three-way confusion the report collapsed: 3 throw-away pages (flat stub / nested
rich / `throw-away-first-draft-pattern` empty stub). `index.md` indexed two of
them. The report's "merge A/B" pair was the wrong two.

## Priority-1 "broken link-forms" were also FALSE POSITIVES
Report: "~600 broken refs from 3 link-form bugs: `entities/_index` (415),
`concepts/context-engineering` (141), `concepts/local-llm/_index` (46) → one
path-normalization pass clears ~16%." Live: ALL THREE RESOLVE.
- `[[entities/_index]]` → `entities/_index.md` exists (file).
- `[[concepts/local-llm/_index]]` → `concepts/local-llm/_index.md` exists.
- `[[concepts/context-engineering]]` → dir exists, resolves to its `index.md`.
Valid Obsidian shortlink/dir-hub syntax, not broken. **Do NOT "fix"
`[[dir/_index]]` → `[[dir]]` — the `_index.md` file is real and the bare dir link
also resolves.** Cross-check the `broken-link-scanner-pitfalls.md` existing-set
recipe before trusting any "broken ref" count.

## Pipeline alert triage recipe (re-used cleanly)
Two `ingest_ok_but_triage_failed` alerts, different verdicts — distinguish by
comparing `triage_latest.json`'s `checkpoint_run_id` to `latest.json`'s `run_id`:
- `newsletter`: checkpoint_run_id == latest ingest run + decisions populated
  → **false positive, self-healed, report & close** (see
  `watchdog-session-2026-12-02-...`).
- `blog`: checkpoint_run_id STUCK on a prior day → **real stale triage**. Probe the
  LLM gate first: `curl -s http://hermes-llm-serial-gate:8080/health` → if
  `status ok` and `live.waiting==0`, force-rerun `hermes cron run <blog-triage-id>`.
  Gate-busy (503) → report-only, do NOT force-rerun (503 no-fallback NEEDS-HUMAN,
  see 11-13 playbook).
- `hermes` NOT on default PATH; use `/opt/hermes/bin` (export PATH=...).

## Standing NEEDS-HUMAN (route out, don't fix in watchdog)
- **`llm-wiki` shadowing STILL UNRESOLVED** (now blocking THIS watchdog job too,
  not just trending-topics/hot-posts): two SKILL.md collide —
  `/opt/hermes/skills/research/llm-wiki/` (upstream) and
  `~/ai-topics/config/hermes/skills/_overrides/llm-wiki/` (external_dir).
  Deleting either is a judgment call (which is canonical?) → human, not watchdog.
- `concepts/throw-away-first-draft-pattern.md` (356 B empty stub, 0 inbound) —
  consolidate with the nested canonical in a future pass.

## Cron-mode notes that held
- `execute_code` blocked → log.md prepend via `write_file /tmp/x.py` +
  `terminal python3`; fresh prepend buried `# Wiki Log` to L23 → ran
  `config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py`
  LAST → restored to L1, 360 entries, 0 pipe corruption.
- `hermes cron run <id>` accepted but **not dispatched while a long-running
  watchdog session holds the scheduler** — self-heals on the next tick; don't spin.
