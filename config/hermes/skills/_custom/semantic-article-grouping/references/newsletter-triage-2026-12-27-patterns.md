# Newsletter Triage Patterns — 2026-12-27 (run 20261227T101057Z)

Batch: 2 newsletters / 40 candidates → **7 takes, 7 references, 26 skips**. Higher-than-usual take
count from a 2-newsletter batch (skill's "typical 4-newsletter yield" is 1-2 takes) because the
Superintel item was a 22-min single-essay DeepDive densely packed with distinct citable claims, and
Vanishing Gradients was a year-in-review naming many already-tracked entities.

## 1. `grep -ic` per-term coverage probe on RICH pages (the decisive technique)

When a concept page is large (600+ lines) you CANNOT judge coverage by reading the whole page
(context cost) or by trusting `updated:` / section count. The fast, reliable probe: pick the
article's **distinctive proper nouns / coined terms** and grep each one in the target page, then
compare against the page's **newest dated section heading**.

Validated this session against `concepts/recursive-self-improvement.md` (608 lines, `updated: 2026-12-13`):

```bash
for t in "Pachocki" "Research Intelligence" "Hendrycks" "S.5493" "not pursuing full" "26 papers"; do
  echo "$t: $(grep -ic "$t" concepts/recursive-self-improvement.md)"
done
# Pachocki:0  Research Intelligence:0  not pursuing full:0  → genuine gap despite rich page
```

`grep -c "" file` gives line count (cheap stub detector). This is the concrete implementation of the
SKILL's "fresh `updated:` date ≠ full coverage" and "newest DATED section heading vs today's title"
rules — a 608-line page whose last dated section is `Dec 2, 2026` misses everything the article adds.

## 2. Greenfield legal-instrument detection (adjacent to the existing "regulatory dimension" variant)

For RSI/AI-policy newsletters, grep the **exact legal-instrument identifier** across the WHOLE wiki
(`entities concepts events queries`), not just concept pages. This session:
- `grep -ril "S.5493"` (US Senate bill defining "superintelligence") → **0 hits wiki-wide** → greenfield `take` for `concepts/regulation-of-rsi.md` (which `find` confirmed absent).
- A related bill/state instrument (`CA AB 1` human-supervision clause) also 0 hits.
The rule: a rich same-topic page (RSI at 608 lines) can still have ZERO coverage of the regulation
dimension. Instrument-ID grep = definitive absence proof. Pair the `find -iname` (page absent) with
the content grep (topic absent) — either alone can false-positive.

## 3. Single-essay newsletter → MULTIPLE distinct takes (one per candidate_wiki_path)

A single-essay DeepDive (beehiiv, 20 tracker URLs all resolving to one essay) is NOT one decision.
The inbox pre-triage summary's `key_claims` + `suggested_wiki_actions` arrays decompose it into
**several distinct page targets**: this session mapped 5 RSI links → 5 different pages
(`recursive-self-improvement.md`, `superintelligence.md` [stub→★★★★★], `agi-declaration-controversy-2026.md`,
new `regulation-of-rsi.md`, `entities/jack-clark.md`). Each takes a copy of the same `body_excerpt`
but a distinct `reason_ja` citing the specific missing claim + its grep count. The remaining 15
tracker URLs → batch `skip` with the shared beehiiv-dup reason. Do NOT collapse the whole newsletter
to one take just because all URLs are the same article.

## 4. Year-in-review podcast-newsletter → author-entity gap via last-dated-section

"State of the Year" retrospectives that recap the host's own podcast episodes are mostly `reference`
(enrich existing entity pages) — but a **take** fires when a tracked author's page has an older
`updated:` than the episode being recapped. Validated: `entities/ivan-leo.md` (162 lines, `updated:
09-05`) missed the H2-2026 "Build Your Own Deep Research Agent (~1,500 LOC: tool calling/planner/
subagents/to-do)" episode → concrete harness-design content = take. Same probe as §1: grep the
episode's distinctive phrase, 0 hits + stale `updated:` = gap.

## 5. Anti-thesis / practitioner-turn gap on a concept page

`concepts/agent-skills.md` (updated 10-23) documents skills approvingly but misses the late-2026
practitioner reversal — "Fuck Your Agent Skills", Hamel Husain "ended up hating his own agent
skills", Nicolay Gerold deleting Amp's plan mode. When a concept page records one stance and a
newsletter reports the opposing practitioner turn, that is a take (extends the existing "opposing
thesis from same author" variant to a community-wide turn). Grep the reversal's coined phrase
(`fuck your agent skills`, `deleted.*plan mode`) = 0 → genuine gap.

## 6. Reference-downgrade discriminators that held this session

Marked `reference` not `take` when the newsletter's mention is **podcast-promo depth** — a title +
one-line framing with no restorable argument/data — even if the target page is a stub:
- `entities/chip-huyen.md` 1,409-agents stat absent but only a promo mention → reference.
- `concepts/context-engineering.md` is a 20-line stub (normally a ★★★★★ take signal) BUT the "Own
  Your Context, Rent Your Intelligence" content was only a promo title, no definable body → reference,
  not take. **Stub + promo-title-only source ≠ take.** The stub take-rule needs real body content to
  fill it; a promo headline is not enough.

## 7. Workflow confirmations (no change, just re-validated)

- Inbox pre-triage summary (`raw/inbox/newsletter-ingest/<run_id>.json`) generated by an upstream
  "IMAP re-fetch" step when raw `.md` held only opaque tracker URLs (`title:"Link N"`, no anchor text).
  It carried `key_claims` + `named_people_projects` + `suggested_wiki_actions` — sufficient to triage
  all 40 items without resolving a single beehiiv/substack URL. Confirms the "inbox as PRIMARY source"
  path.
- `archive_triage.py newsletter --keep-reference` printed the nested `/opt/data/.hermes/home/ai-topics/...`
  archive path — `readlink -f` confirmed it is a symlink to `/opt/data/ai-topics/wiki` (canonical). Did
  NOT move it. Dedup_skipped:1 (one URL already in index).
- Builder gated with `python3 -c "import ast;ast.parse(...)"` before execution; CJK routed via
  `write_file`→`terminal` (no heredoc). First draft had two self-inflicted bugs caught at lint/ast gate:
  (a) a leftover `SUBJ_RSI` NameError + a garbled duplicate `MID_VG` assignment, (b) a truncated typo in
  one const. Both fixed by rewriting the builder cleanly rather than patching — cheaper than debugging a
  half-written CJK builder. `item_id`-based dedup (NOT url) kept the 2 same-URL take items intact.
