# Trending-topics batch run — 2026-11-28 (Saturday noon, ~55 calls)

Partial run: all wiki edits landed on disk; commit + report file were NOT completed
(hit the tool-call iteration cap). The techniques below are the durable yield; the
unfinished tail is recorded as a pitfall.

## 1. Batch-script `append_section()` heading-substring false-skip (NEW class)

The idempotency guard in the standard heading-anchored append helper was:

```python
def append_section(rel, heading, body, anchors=("\n## Related", "\n## Related Pages",
                                               "\n## See also", "\n## Sources", "\n## References")):
    t = open(d).read()
    if heading in t:          # <-- FALSE POSITIVE
        print('has section, skip'); return
```

`heading` is the **full** heading line (`## Alleged ML-Task Sabotage + Skintone Guardrail Overreach
(Nov 27-28, 2026)`), so a naive `in t` test is normally safe — but it is NOT when the anchor list and
the new heading share a token, or when a sibling job appended a heading whose text is a substring of
yours (or vice versa). The failure is silent: the script prints `has section, skip`, the section never
lands, `updated:` still bumps, and the commit goes through green. Nothing catches it later except a
human reading the page.

**Fix (adopt as the default guard):** test the heading as a *line*, not a substring:

```python
if any(ln.strip() == heading.strip() for ln in t.split('\n')):
    print('has section, skip'); return
```

**And never treat an `updated:` bump as evidence your section landed** — always close the batch script
with a verification pass that greps the literal heading (or a distinctive body keyword) in every target
file and prints OK/MISS. Same principle the skill already states for `updated:` regex scoping: grep the
heading, not the date.

## 2. tag-is-not-a-page, caught on the *Related-section* sweep (extends the 11-25 class)

11-25 documented that SCHEMA **tags** (`[[concepts/vendor-lock-in]]`, `[[concepts/vllm]]`) are not page
paths. This run re-caught the same class through the *Related bullets* of a brand-new page:
`concepts/diseases-cured-by-ai-zero-ledger.md` linked `[[concepts/ai-benchmarks/benchmark-integrity]]`
and `[[concepts/ai-hype]]` — both are **valid SCHEMA tags** (each passes `grep -cw`) yet **no page
exists** under those names anywhere in the tree. `find . -iname "*integrity*"` / `*hype*` returned
unrelated hits (`memory-integrity`, `hypencoder`).

Rule: a token passing the SCHEMA tag gate tells you nothing about page existence. The post-write
wikilink sweep must run `os.path.exists(target + '.md')` over **every** `[[target]]` in new pages —
including the generic concept nouns in Related bullets — and on a miss either retarget to a real page
found via `find concepts entities -iname '*kw*'` or drop the link. Never mint a stub to satisfy a
Related bullet. (The bash `[ -f ]` loop form is fine; the Python one-liner over the extracted
`grep -o "\[\[[^]|]*"` set is one call and catches all of them at once.)

## 3. Iteration-cap bail order — commit BEFORE the report file (pitfall)

This run completed 9 raws + 5 new concept pages + 7 appends + index/log reconciliation, then ran out
of tool-call iterations **before** the scoped `git commit` and before writing
`inbox/rss-scans/daily-scan-YYYY-MM-DD.md`. Net result: ~21 uncommitted wiki files left in the tree for
sibling jobs (which `git add wiki/`-style sweeps could absorb) and no delivered report beyond the chat
response.

Preferred ordering when calls are burning (typically after the evidence-gathering + first batch script):
1. **Do the scoped commit as early as the wiki edits are verified** — it is the highest-value,
   cheapest, and most interruption-fragile step, and other jobs' `git add wiki/` habits make a
   dangling uncommitted tree actively harmful.
2. Then write the report file (outside wiki/, hook-exempt, can always be written or fixed afterwards
   with `sed -i`).
3. Keep the count-reconciliation + report-file steps as the designated "resume point" — they are the
   documented post-compaction tail and safe to leave to the next invocation.

Concrete budget for a 20+ file run: aim to reach the commit by ~call 40. Two scripts total
(`fetch_sources.py` + `mine_comments.py`) → tag pre-check → staged pages via `write_file` → one
idempotent `batch_update.py` → one `nav.py` (index/log) → **commit** → report. The report prose can be
reused verbatim as the delivered response even if the file write is deferred.

## 4. Saturday-noon coverage note (positive, no action)

The points-only sweep (`search?tags=story&numericFilters=created_at_i%3E{ts},points%3E120`) again
out-yielded the keyword block on a weekend — Nielsen takedown (568p), WebRTC skimmer (542p), Grok
multistate suit (402p), Unkernel (380p), US Air Force hack (346p) and the discrete-log eprint (212p) all
surfaced only there; the keyword pass caught the Claude sabotage (720p), self-hosting (1121p) and
construct22 (711p) stories that active-crawl had largely pre-covered at 11:00. The weekend recipe in
SKILL.md ("run BOTH passes") held.

## 5. Two gate classes confirmed (no action, positive validation)

- SCHEMA tag pre-check (`grep -cw` per planned tag across all 5 new pages + all tags on every appended
  page) returned ZERO missing tokens, so the pre-commit tag gate was never tested — the pre-validation
  habit continues to pay.
- The pipe-to-interpreter block fired exactly once (`sed -n ... | python3 -c ...` reading a checkpoint
  JSON) and the documented `write_file` → `terminal("python3 /tmp/x.py")` route fixed it in one call.
  Reading `blog_ingest/latest.json` / `newsletter/triage_latest.json`: always route through a script,
  and read `summary_ja` from the triage checkpoint rather than re-deriving the narrative.
