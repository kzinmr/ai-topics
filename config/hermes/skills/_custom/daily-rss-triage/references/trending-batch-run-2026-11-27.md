# Trending-topics clean-run addenda (verified 2026-11-27)

SKILL.md pointer: see the "2026-11-27" line in the Phase 1b reference list — it is the sole SKILL.md
entry for this file and carries the condensed triggers (`grep -cw` false-pass class, missing-append
targets, transposed-slug ghost, stale newsletter-triage checkpoint, SKILL.md 100k ceiling). If that
pointer is ever missing, read this file anyway: SKILL.md is at its size ceiling and the pointer may
have been pruned to stay under 100k.

Weekday-noon clean run: ~45 tool calls, 1 commit (24 files, +943), BOTH pre-commit hooks green
after ONE single-round-trip tag fix, 9/10 primaries fetched, 12/12 comment trees mined, index count
parity held on both headers (reconciliation a genuine no-op).

## 1. The `grep -cw` pass is NOT proof of taxonomy membership — three tags fired anyway

The commit was blocked on exactly three tags that **had all passed the documented `grep -cw`
pre-check**. That is the whole lesson: the whole-word check is necessary, not sufficient.

| tag I wrote | `grep -cw` said | canonical SCHEMA token | why |
|---|---|---|---|
| `prompt-engineering` | **1** (false pass) | `prompting` | the string occurs in SCHEMA.md prose/example context but is not a taxonomy token |
| `model-evaluation` | **1** (false pass) | `llm-evaluation` | same shape |
| `ai-policy` | **1** (false pass) | `ai-regulation` (Domain Concepts) / `ai-governance`, `policy` (Meta) | never a token |

Second, independent cause: **tags leaking in from page BODY vocabulary, not from the planned
`tags:` block.** The pages legitimately discuss "prompt engineering" and "model evaluation" as
English prose; the near-miss tokens then got copied into frontmatter from that same vocabulary.
Re-validate the FINAL frontmatter after authoring the body — not the vocabulary you planned to use.

Working recovery (one `sed -i` per file, re-add, re-commit, hooks green second try — one round-trip):

```bash
sed -i 's/^  - prompt-engineering$/  - prompting/'    <page>
sed -i 's/^  - ai-policy$/  - ai-regulation/'         <page>
sed -i 's/^  - model-evaluation$/  - llm-evaluation/' <page>
```

**Indent hazard:** the replacement must re-emit the two leading spaces. `s/^  - x$/- y/` produces a
malformed YAML list item that the YAML parser (not the tag validator) will later choke on. Grep the
frontmatter back after the sed: `grep -A12 "^tags:" <page>`.

Revised pre-check — require the token to sit on a **category line**, not merely somewhere in the file:

```bash
grep -cE '^- \*\*.+\*\*:.*(^|, )<tag>(,|$)' wiki/SCHEMA.md              # gate A
grep -o '[a-z0-9-]*<stem>[a-z0-9-]*' wiki/SCHEMA.md | sort -u           # gate B when A == 0
```

Gate B lists every real token sharing the stem; pick one. Cheapest oracle stays **what a same-topic
existing page already tags**: `grep -A12 tags: wiki/concepts/<sibling>.md`. All three mapped-to
tokens were already in use elsewhere in the wiki, so nothing had to be minted. Mint only for genuine
first carriers — this run minted `platform-control` and `model-persona` on the AI Agents line.

## 2. Missing append targets: resolve real page names first; `append_section` must log-and-continue

The batch append stage named four pages that do not exist, all silently skipped by the guard (right
behaviour) and recovered in a second pass:

| target I guessed | real page |
|---|---|
| `entities/google-deepmind.md` | `entities/deepmind.md` |
| `concepts/agent-sabotage.md` | `concepts/researcharena-agent-sabotage.md`; for *unverified user-report* sabotage the better semantic home was `concepts/agentic-misalignment.md` |
| `concepts/ai-drug-discovery.md` | `concepts/anthropic-drug-development-program.md` |
| `concepts/inference-engine.md` | `concepts/llama-cpp.md` (also `concepts/inference.md`, `concepts/inference-hardware.md`) |

Rules:
- **Keep `print('MISSING PAGE', rel)` + `return`, never raise.** The index/log tail of the same
  script then still executes, so one wrong filename costs a follow-up pass, not an aborted run.
- **Batch one resolve pass before hard-coding targets:**
  `cd wiki && for k in deepmind sabotage drug inference-engine; do find concepts entities -iname "*$k*"; done`
  Take paths from `find`, never from the topic name (pitfall #3, append side).
- In the same pass run `grep -n '^## ' <target>` to choose an anchor that exists. `entities/deepmind.md`
  has `## Related Entities` / `## Related Concepts` and **no `## Related`** — the anchor fallback list
  must include those two variants (the 2026-11-26 skeleton list omitted them).

## 3. Han-eyeball gate caught a real simplified-Chinese leak — dump codepoints before replacing

Fired on `复兴` (simplified; should be 再興) inside a report table row `AI による self-hosting 复兴`.
The documented route worked first try: dump `[hex(ord(c))]` for the span (`['0x590d','0x5174']`),
then author the replacement fresh rather than attempting to retype the traditional glyph. Re-run all
three gates after any fix; this run finished at `hangul 0, brackets 32/32, parens 38/38`. Equal
`「」` and `（）` counters — not just the Hangul-only grep — are what make the check cheap AND
complete on a long JP report table.

## 4. Positive confirmations (cheaper to state than rediscover)

- **Weekday-noon points-only sweep is mandatory, again.** The unfiltered
  `search?tags=story&numericFilters=created_at_i%3E{24h},points%3E100&hitsPerPage=50` sweep caught
  AMD-llama.cpp (379p) that every keyword term missed; the keyword block caught the Claude-sabotage
  and GPT-6.2 threads the front-page block had already lost to `front_page` tag decay. Neither pass
  alone was sufficient on a weekday.
- `hn_algolia_supplement.py --days 2 --min-points 25` via `timeout 170 … > out.txt 2>&1`, read with
  `read_file` — no `head`-pipe kill. Locate it with
  `find ~/ai-topics/config/hermes/skills -name hn_algolia_supplement.py` (lives under `_custom/`; the
  `/opt/data/.hermes/home/…` alias path is a valid `cp` source).
- `fetch_sources.py` batch (Chrome UA + gzip sniff + strip_html + print-and-continue) got 9/10; the
  only FAIL was `thetimes.com` returning a 139-char paywall shell → mined the Algolia comment tree
  instead and labelled the report row accordingly. `mine_comments.py` 12/12
  (`read(3_000_000)`, depth <=2, cap 14, min-len 90).
- **Post-write wikilink sweep caught two ghosts, one a new sub-class.** Using the `os.walk` path SET
  (never `target in <string>`): `[[concepts/mcp-spec-2026-07-28]]` failed — the real page is
  `concepts/mcp-2026-07-28-spec.md`, i.e. the **tokens were transposed**, so the name *looks* right
  and `[ -f ]` is the only thing that catches it. `[[concepts/ai-agent-ecosystem]]` did not exist →
  retargeted to `concepts/agent-economics`. Retarget, never mint a stub to satisfy a Related bullet.
- Log-prepend dedupe must key on `ln.strip() == '# Wiki Log'`: the file legitimately carries a second
  `# Wiki Log` above the `_Log of all wiki changes. Newest entries at top._` italic intro (~line 18),
  so a raw count reads 2 after a clean prepend and only the strip-based dedupe converges to 1.
- **`~/.hermes/cron/data/newsletter-triage/latest.json` can be months stale** (it read May 2026 while
  today's triage had run), even when `cron/data/newsletter/latest.json` is fresh. Today's real triage
  lived in a git-committed file: `wiki/raw/inbox/newsletter-ingest/<run_id>-triage.json`. Working
  route: `git show <triage-commit>:<path> > /tmp/x.json` then read the file — NOT
  `git show … | python3 -m json.tool` (pipe-to-interpreter block), and NOT the same inside a `$(…)`
  substitution (also blocked, plus schemeless-URL-to-sink). Keys: `newsletters[]` with `lead_theme`,
  `importance`, `url_resolution_note`, `candidate_articles[]` (whose `url` may be `null` with the
  reason in `url_resolution_note` — e.g. all 20 links beehiiv click-trackers returning 403).
- `git commit -m` in cron with scoped `git add` of exactly the 24 authored files (13 concurrent
  `config/hermes/skills/**` sibling modifications excluded), no `--no-verify`, plain `git push` first
  try, and post-final-commit parity on BOTH `## Concepts (2411 pages)` and `## Entities (979 pages)`.
  Report grep-verified for `placeholder`, and every `item?id=` traced to a `hn :` line from the
  supplement script (pitfall #17).

## 5. SKILL.md size ceiling is a REAL, CURRENT blocker (VERIFIED 2026-11-27)

`skill_manage(action='patch')` on this skill's SKILL.md FAILS with
`SKILL.md content is 100,792 characters (limit: 100,000)` — the file is ~800 chars OVER budget, so
**any net addition fails until you prune first.** Confirmed sequence this run: the intended 2026-11-27
pointer (~1,300 chars) was rejected three times; deleting a stale 52-char phrase (a reference to the
absent `llm-wiki` skill) freed just enough room for a SHORT pointer only. Working procedure going
forward:

1. Put the full learning in `references/trending-batch-run-YYYY-MM-DD.md` first (`write_file` has no
   size problem).
2. To add the SKILL.md pointer, **first delete something of comparable size** — the best pruning
   targets are the inline "Also on this run:" / "Also confirmed this run:" paragraphs, which
   duplicate what the `trending-batch-run-*` reference files already carry. Prune, then add.
3. Keep the pointer under ~600 chars: filename + 3-5 trigger phrases is enough; the detail lives in
   the reference file. If no room exists even for that, add a one-paragraph "how to find this file
   without a SKILL.md pointer" note at the top of the reference (done for this file) and move on —
   do not leave the learning uncaptured.
4. Never respond to the size error by dropping the learning or by `--no-verify`-style workarounds.
