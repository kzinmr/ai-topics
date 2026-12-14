# blog-wiki-ingest 2026-12-03 — triage-output parse fail + same-day double-ingest of 2/3 takes

Session: blog-wiki-ingest cron, run against `checkpoint_run_id: 20261203T100030Z`.
(Original write also landed at `...triage-parse-fail-and-double-ingest.md`; this is the canonical short-named copy the SKILL.md pointers reference. Keep them in sync or delete the longer-named duplicate.)

## Pattern 1: pre-run `ok:false` with a valid checkpoint (repeat of known false alarm)

Pre-run script reported:
```json
{"ok": false, "error": "failed to parse JSON response from blog-triage output",
 "output_path": "/opt/data/.hermes/cron/output/58c2f4a7e1bd/2026-12-03_10-27-10.md"}
```
The output file was 1,084 lines and 113 KB — it was the **rendered prompt echo** (the whole semantic-article-grouping SKILL.md was inside the `## Prompt` section), so the "Response" JSON was buried/padded and the pre-run parser gave up. `cron/data/blog_ingest/triage_latest.json` was fully valid (13 decisions, correct schema, all `body_excerpt`/`reason_ja` present).

**Action**: read the checkpoint, verify `checkpoint_run_id` + decision count + per-decision field completeness, proceed. Never rebuild a triage that exists. Same class as `references/ingest-pre-run-parse-false-alarm.md` — but note the NEW trigger here is prompt-echo padding (100k+ char skill body), not malformed JSON. Corollary for skill authors: SKILL.md files near the 100k cap inflate every cron output file that embeds them, which is itself a parser-failure cause.

## Pattern 2: blog-ingest consumed 2 of 3 triage takes (verify before re-editing)

The 10:00 `blog-ingest` job (`wiki: blog-ingest 2026-12-03 — 19 raw saved; enrich nvidia-ceo-transition, recursive-self-improvement, modal-labs`) ran **before** this ingest and had already processed:

| triage take | candidate_wiki_path (triage) | where blog-ingest actually put it |
|---|---|---|
| Dwarkesh "No internal–external gap" ★5 | `concepts/ai-pacing-framework.md` | `concepts/recursive-self-improvement.md` (new Dec 2 section) |
| Jensen Huang PBS prepared statement ★4 | `events/nvidia-ceo-transition-2026.md` | same page, line 171 — all six claimed facts |
| Matthew Prince post-quantum quote ★4 | `concepts/anthropic-lattice-cryptography-result.md` | not done (reference-only, skipped by blog-ingest) |

So the pipeline's *upstream-most* stage (blog-ingest) is itself an actor that consumes triage takes. Check its same-day log entry + `git show --stat` for it, not just wiki-ingest history.

**Grep test that saved the duplicate**: for the Huang take, grep the events page for the article's unique claims (`Alice Huang`, `defensive intelligence briefing`, `Senate Banking`) — all present ⇒ skip. For the Dwarkesh take, the triage's *own* `candidate_wiki_path` was the right call even though the essay was ingested elsewhere: the pacing page had **zero** mentions of Amodei / waiting period / internal–external gap (grep count 0).

### Lesson: two pages, two layers, both legitimate
`recursive-self-improvement` got the essay's **narrative**; `ai-pacing-framework` (last `updated: 2026-08-20`) needed the **governance-mechanism** layer — why amending *when the clock starts* changes verifiability of every mechanism the page already lists (licensing/audits/monitoring). Same-article, different-page, different framing = genuine take, not duplicate. Pair with `references/author-entity-recency-and-twin-event-gap.md`.

## Pattern 3: quote-post fact → concept page, not the curator's page only
The 753 B Simon Willison quote-post carried a genuinely new fact (8-company joint statement + Prince's "post-quantum (maybe more appropriately called post-AI)" relabeling). Routed the *fact* to `concepts/anthropic-lattice-cryptography-result` (triage's suggestion, verified as the best of the three crypto pages), added dated follow-on paragraphs to `ai-cryptographic-vulnerability-discovery` and a Related line to `ai-benchmarks/cryptanalysisbench`, and credited the *curation* on `entities/simon-willison`. Decided **against** creating a dedicated post-quantum concept page: `find wiki -iname "*post-quantum*"` = 0, but the fact is an industry reaction with one quote of substance — three existing pages hold the thread; a stub page would be an orphan.

Marked explicitly unresolved: whether Prince's "we were briefed on something" refers to the Anthropic lattice result. No source establishes it — do not let a later merge silently assert it.

## Pattern 4: thin release-note cluster → merge into one entity entry
Datasette 1.0a47 + Datasette Charts (1.4 KB / 0.6 KB raws) became **one** 02-Dec bullet rather than two, and the Charts half cross-referenced the existing **Nov 27 `datasette-charts 0.4a0` plugin-hook** entry instead of re-telling the plugin's origin (avoided a duplicate plugin story two sections apart). Guardrail: check whether the entity page already covers the project's recent history before writing a "brand new plugin" claim — Willison's own page said 0.4a0 shipped three days earlier, so "brand new" from the raw text was wrong.

## Pattern 5: reference-tier post earned a concept-page subsection
Jim Nielsen's abandoned art-direction experiment (reference tier, `candidate_wiki_path: null` from triage) was applied to **both** `entities/jim-nielsen` (author record, page had gone stale since Aug 10) **and** `concepts/ai-slop` as a dated subsection, because its claim generalizes: slop in generated design is a *subtraction* problem (models can't exercise restraint, so more rules don't help) and the automation pressure had moved up code → design → **editorial decision-making**, which is the layer that broke. Rule: a null `candidate_wiki_path` on a reference is triage's guess about the *primary* target — check whether a concept page also has a hole the post fills.

## Verification checklist used
- `validate_index.py` → clean (3615 lines); tag validator → 10 files OK; no `--no-verify`.
- log.md prepended via head/tail reassembly (file has header block, not H1 heading) anchored on `## [`; entry count 352→353; prior 10:00 entry intact at line 26.
- Post-commit: `git show --stat` = 10 files; every non-skip `candidate_wiki_path` plus the ai-slop/simon-willison/crypto sibling targets appear in the diff.
- `~/.hermes/cron/...` → `/opt/data/.hermes/...` symlink confirmed (do not "fix" the nested-looking path).
