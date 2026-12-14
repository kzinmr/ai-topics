# Watchdog session 2026-11-26 — llm-wiki ambiguity escalation + fixer path

## 1. `llm-wiki` shadowing has DEGRADED beyond the 2026-11-10 baseline

`references/llm-wiki-skill-name-collision-2026-11-10.md` says: verify with
`skill_view(name='llm-wiki')` → should return the override; if it loads → report-only.

**New behavior (observed 2026-11-26 17:35 UTC watchdog run)**: `skill_view('llm-wiki')`
**refuses to resolve** entirely:

```
Ambiguous skill name 'llm-wiki': 2 skills match across your local skills dir
and external_dirs. Refusing to guess — load one explicitly by its categorized path.
matches:
  /opt/data/.hermes/skills/research/llm-wiki/SKILL.md
  /opt/data/ai-topics/config/hermes/skills/_overrides/llm-wiki/SKILL.md
```

Every wiki cron job now logs `WARNING cron.scheduler: skill not found, skipping —
Ambiguous skill name 'llm-wiki'` and the job context banner reports
`Skill(s) not found and skipped: llm-wiki`.

**Watchdog procedure update** — the old step 1 (skill_view resolves → report-only) no
longer applies when the loader refuses outright:
1. Try `skill_view(name='llm-wiki')`. If it **resolves to the override** → old report-only path.
2. If it **refuses (Ambiguous)** → cannot confirm pipelines load the override content.
   Do NOT escalate the job as broken and do NOT touch either copy — instead:
   - Verify the override file is intact on disk: `wc -c config/hermes/skills/_overrides/llm-wiki/SKILL.md` (~35 KB, richer, has SCHEMA/tag-taxonomy guidance; upstream copy ~20 KB).
   - `grep -in "SCHEMA\|taxonomy" config/hermes/skills/_overrides/llm-wiki/SKILL.md` (content proxy — the override does NOT contain a literal "TAG GATE" heading despite what the 11-10 ref implies; match on SCHEMA/taxonomy instead).
   - Report as NEEDS-HUMAN with the two permanent-fix options (delete upstream
     `~/.hermes/skills/research/llm-wiki/` copy, or rename the override `name:` and update
     all cron skill lists). Both require user decision.
3. The collision is benign for *content* as long as the override file exists; the risk is
   resolution order silently changing so jobs run with the thinner upstream copy.

## 2. fix_log_header_burial.py — actual location

The main SKILL.md names `fix_log_header_burial.py` but not its path. It is NOT in
`~/ai-topics/scripts/`. Actual location (verified 2026-11-26):

```
cd ~/ai-topics && python3 config/hermes/skills/_overrides/wiki-graph-health/scripts/fix_log_header_burial.py
# Output: "Header buried at line 13; restoring to line 1" / "OK — header restored, N entries preserved, 0 pipe corruption"
```

Run it LAST after every cron log.md prepend (a fresh prepend always buries `# Wiki Log`).
If grep can't find it: `find ~/ai-topics ~/.hermes -name 'fix_log_header_burial*'`.

## 3. Clean-run baseline confirmed this session

Index corruption all-zero (pipe/line-number/triple-bracket/double-pipe/space-prefix),
`validate_index.py` exit 0, log.md 300+ entries single H1. 503 blog-wiki-ingest failures
(`HTTP 503: Local LLM server is busy`, no fallback) → report-only per existing
`watchdog-session-2026-11-13-pipeline-alert-triage.md` policy; do NOT force-rerun.
