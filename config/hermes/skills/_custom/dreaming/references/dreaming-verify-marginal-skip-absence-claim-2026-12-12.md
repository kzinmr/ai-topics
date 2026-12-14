# Reference-verification false "marginal/skip" — absence claims must be grep-tested (2026-12-12)

## Failure

Deep Sleep reference-verification classified Hillel Wayne's "Formal Methods Theater" as
`❌ Marginal value` and logged it in `wiki/log.md` as:

> `entities/hillel-wayne.md` formal-methods-theater was judged marginal (performative-verification
> list overlaps existing FM commentary; **no AI-verification framing in raw**) — logged as no-action.

The parenthetical was **factually false**. The raw
(`wiki/raw/articles/buttondown.com--hillelwayne-archive-formal-methods-theater--b497bfba.md`) opens:

> "Formal methods is suddenly really hot, what with **the AI labs proving lots of C code** and
> changing mathematics as we know it. Now that **agents can handle the most hard-boring parts of
> formalization**, everybody is trying to jump on the bandwagon..."

The entire piece is an AI-era critique: TLA+/Lean adopted because an agent can do it; `my_add(2,3) != 5`
"laundering a unit test through formal methods"; tons of weak *unit properties* = "a surefire sign you
outsourced everything to AI"; the `(Spec && Assumptions) => Properties` assumption-blindness test; and
the closing tell "You believe you proved the code because you told the AI to prove your code correct and
it came back saying it proved the code correct."

A late full re-read of the raw caught it. The skip bullet was replaced in log.md and a real
`### Formal Methods Theater (December 2026)` subsection (10-point diagnostic + the two wikilinks
`[[concepts/formal-methods]]`, `[[concepts/formal-verification-llm-agents]]`) was added, `updated:`
bumped, index.md summary expanded. Commit `6024b1f70`, hooks green.

## Why it happened

The page existed (143 lines) and had a rich Core Ideas section, so the triage engine pattern-matched
"performative verification overlaps what's already there" and never re-read the raw body for the specific
AI-verification framing. `read_file` of the raw *was* available — it just wasn't done before the verdict.

## Rules

1. **Absence claims are falsifiable claims.** Any skip/marginal `reason_ja` / log bullet that asserts
   something is NOT in a source ("no X framing", "doesn't cover Y", "purely overlaps") MUST be verified
   by `grep -i` of the raw for the absent-term's stems before it is written. If a hit appears, quote the
   line in the report or classify as a gap.
2. **No line reference = no verdict.** A `❌ Marginal` / skip classification that cannot cite specific
   line ranges in BOTH the raw and the target page is unverified — re-read instead of logging.
3. **Log reversals, don't bury them.** When a prior pass's skip reasoning proves wrong, do not quietly
   enrich. Replace the offending log bullet with
   `**Reference applied (reversed prior no-action)** <path> — <what the first pass mis-read>`, so a later
   cycle reading log.md doesn't trust a stale "already covered / marginal" claim (same family as the
   "log.md coverage claim ≠ applied content" pitfall, but on the triage-*reasoning* side).
4. Cheap pre-commit gate that caught nothing here but is worth keeping: `[ -f "wiki/$t.md" ]` over every
   `[[target]]` you added, and a CJK scan
   (`grep -Pc '[\x{3040}-\x{30FF}\x{4E00}-\x{9FFF}\x{FF00}-\x{FFEF}]' <page>`) on each touched non-raw page.
