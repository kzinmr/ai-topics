# Trending-batch clean run — 2026-12-06 (weekend, HN-led)

~50 tool calls. 1 commit `bbf957074` (19 files: 5 pages + 3 appends + index + log + 8 raws + report).
BOTH pre-commit hooks green FIRST try, no `--no-verify`. 8/8 primary fetches OK, 8/8 Algolia
comment trees mined. ZERO SCHEMA tag mints. `wiki/log.md` H1 parity restored, post-commit
Concepts 2462 / Entities 991 parity confirmed.

Topics this run (weekend, model releases paused): OpenAI+Anthropic crypto joint statement
(1126p), Hatchery "bitter lesson for agent memory" (367p), So8res "Anthropic not living up
to its ideals" (369p), Claude Coke NeurIPS 2026 position paper (90p), MAI Transcribe 2.5
(254p), OpenAI mcpfs (129p), Claude $100 drone (217p), Google Antigravity 5M weekly (26p).
Most big topics (ECC rediscovery, OpenAI Dot, loss-based pacing, MMM-Bench, Plato's Key,
StepFun, Mistral Vibe) were ALREADY covered by active-crawl 11:00 / blog-wiki-ingest 10:00 —
the report's coverage table marked them ✅ 済み rather than re-creating.

## Class 1 (NEW): self-authored mojibake + stray-English passes the Hangul/Han/bracket gate CLEAN

The report-writing Python script (JP prose in dict string values) shipped four real defects
while the documented pre-delivery gate printed all-green:

- `レesson` — katakana stem `レ` glued to bare latin `esson` (a romanization collapse; the
  Hangul range `[\uAC00-\uD7AF]` and the Han range `[\u4e00-\u9fff]` both miss it entirely).
- `diari zation` — an accidental space INSIDE a loanword.
- `elegant e`, `目標達成Try する` — stray English fragments glued into JP sentences
  (half-finished paraphrase / autofill artifacts).

`hangul: 0`, `「」 13/13` — the trio from the 11-17 pitfall is blind to latin-that-should-be-
katakana, intra-word spaces, and English tokens mid-sentence. It only inspects CJK codepoint
RANGES and quote balance.

Additional per-line gate inside the report-writing script (EYEBALL prints, not asserts —
legit product names / `confidence: low` / URLs will fire some, read them):
```python
for i, ln in enumerate(report.splitlines()):
    if re.search(r'[\u30a1-\u30f6][A-Za-z]{2,}', ln):
        print('SUSPECT-ROMANIZATION', i, ln[:80])          # レesson, テext
    if re.search(r'[a-zA-Z]{2}(?: [a-z]{2,})+(?=[\u3040-\u30ff\u4e00-\u9fff])', ln):
        print('SUSPECT-SPACED-LOANWORD', i, ln[:80])       # diari zation
    for frag in ('Try', 'e e', 'placeholder', 'TODO'):
        if frag in ln: print('STRAY-ENGLISH', i, frag, ln[:80])
```
Recovery: `sed -i 's|wrong|right|' <report>` (report is outside wiki/, hook-exempt) AND the
same fix on the source `write_report.py` so a re-run doesn't resurrect them. Note `sed -i`
handled the katakana/latin token fine; a `patch` call whose old_string carries katakana is
the fragile route. Do NOT treat a green Hangul/bracket gate as proof the JP prose is clean.

## Class 2 (NEW): chained `cp <found> && python3 <run>` foreground call — the cp silently no-ops

`terminal("cp <found>/hn_algolia_supplement.py /tmp/hn/hn_supp.py && python3 /tmp/hn/hn_supp.py --days 2 ...")`
returned `exit_code 0` with EMPTY output, yet the `cp` NEVER executed — nothing was copied.
The failure surfaced several calls later as a baffling `python3: can't open file
'/tmp/hn/hn_supp.py'` from the separately-backgrounded run. The chained-`&&` form gave a
false green light.

Rule: run `cp` as its OWN terminal call, then `ls -la /tmp/hn/` to confirm the file landed,
THEN background the python run. Never trust the exit_code of a chained cp+run to mean the
copy happened. (Compounds with the documented lookalike-TLD block: when the copy command
must carry a `.dev`/`.app`/`.sh` URL token, write the script with `write_file` instead of
any heredoc/chained-cp.)

## Class 3 (NEW): batch-script mid-run AssertionError — split pages/raws/appends from sha256/index/log

`batch_update.py` threw `AssertionError: section header not found: concepts` at the index
step — AFTER all 5 pages, 8 sha256s and 3 appends had landed. Root cause: the index-section
regex `re.search(r"^## %s \(\d+ pages\)$" % sec, text, re.M)` returned None on a header line
with a stray trailing space (the `$` anchor is strict). Because the navigation stage
(sha256 recompute + index insert + count bump + log prepend with H1 dedupe) was authored as a
SEPARATE idempotent `nav_update.py`, recovery was: fix the one regex, re-run nav_update.py. The
sha256 pass self-detected `sha ok` and skipped; pages/appends needed zero re-authoring.

Durable takeaways:
- Author the batch in TWO runnable halves — `batch_update.py` (pages + raws + heading-anchored
  appends) and `nav_update.py` (raw sha256 two-pass + index insert/count + log prepend with
  H1 dedupe). The split keeps a crash blast-radius to one half and removes the need to rely
  on the per-edit `if heading in t: skip` idempotency guards across a crash boundary.
- Build the index header match robustly: `r"^## Concepts \(\d+ pages\)\s*$"` (trailing `\s*`).
  `grep -n '^## Concepts\|^## Entities' index.md` once before hard-coding it.
- Re-running the whole monolithic script after a fix is NOT free — it re-hashes raws and
  re-attempts every append, betting on the guards. The two-script split is strictly safer.

## Positive re-confirmations (no action needed)

- The two-script evidence pair held: `fetch_sources.py` (Chrome UA + gzip sniff + strip_html,
  print-and-continue) got 8/8 primaries first pass including microsoft.ai (nav-heavy — needed
  a marker-slice from the `Today we` opening sentence + a base64-asset-line filter to drop the
  ~10KB of embedded woff2/CSP garbage that survived strip_html), koody.co.uk, int08h.com,
  vulncheck, lesswrong (64k full body), ghollbeck github.io, oleksgorpynich. `mine_comments.py`
  (per-story dict, `read(3_000_000)`, depth ≤2, cap 14, min-len 90) produced report-grade
  author-attributed quotes for all 8 stories.
- Weekend points-only sweep (`search?tags=story&numericFilters=created_at_i>{yest12:00},points>120`)
  was again necessary: OpenSSH ECDSA-NISTP384, EFF encrypted-messaging defence vote, OpenEMR
  surfaced ONLY from it, not the keyword block.
- Tag pre-validation via `grep -cw` against SCHEMA caught everything before commit → 0 mints.
  The ghost-wikilink sweep (`[ -f ]` per `[[target]]`) caught 5 dead Related links
  (`concepts/context-engineering` is a DIRECTORY, `concepts/obfuscation` /
  `concepts/agent-evaluation` / `concepts/safety-washing` / `concepts/agent-tooling` don't
  exist) — retargeted to real pages (`concepts/anti-llm-obfuscation`,
  `concepts/evaluation/agent-evaluation-methodology`, `concepts/anthropic-metr-regulatory-capture`,
  `concepts/tool-search-tool`, `concepts/context-engineering/context-compaction`) before commit.
  This is the documented "obvious concept wikilink is a guess until [ -f ]-verified" pitfall
  re-firing at the same 5-count scale — the gate is load-bearing, keep running it.
- `git commit -m` in cron passed both hooks clean, no editor prompt. Scoped `git add` (the 19
  named files) kept ~20 concurrent skill-file changes from sibling jobs out of the commit.
- Post-compaction-free run: the `# Wiki Log` H1 dedupe built into the prepend (strip()-match,
  keep-first) restored count to exactly 1 — the second legit `# Wiki Log` lives lower in the
  file above the intro italic, so keep-first is correct.

## SKILL.md 100k ceiling bites this skill

At the 12-06 patch, SKILL.md was already 101,094 chars over the 100,000 limit — an
`add`-style patch to the "Multi-File Wiki Batch Edits" body was REJECTED. Only edits that keep
net size flat-or-down succeed. Consequence: this run's Class-3 batch-split lesson lives HERE
(reference) and is reached via the one-line catalog pointer at the top of SKILL.md
(`references/trending-batch-run-2026-12-06.md`), not inline in the body. Future agents: for
this skill, prefer adding a `references/trending-batch-run-<date>.md` + a catalog pointer line
over growing the body; if the body must grow, prune a stale verified-class paragraph elsewhere
in the same patch to stay under 100k.
