# Blog Triage / Ingest Patterns — 2026-12-23

Run `20261223T100017Z` (13 candidates + 7 `unsaved_articles`). Batch was **fresh** —
`triage_latest.json` carried `checkpoint_run_id: 20261222T100053Z` (yesterday) while the
checkpoint was today's, so the priority-0 freshness check confirmed a real new batch.
Yield: 3 takes, 2 references, 7 skip entries (9 real articles). Ingest applied in-session
(the scheduled `blog-wiki-ingest` had died on a 503 the prior day, watchdog applied it).

## 1. Coverage-gap greps that beat keyword presence (the three takes)

The three takes all came from **grepping the article's unique numeric/lexical payload**,
not its topic keyword. Topic-level grep would have produced three false "already covered"
skips:

| Article | Topic grep (misleading) | Payload grep (decisive) | Verdict |
|---|---|---|---|
| Marcus on METR / Anthropic monitors | `grep -ril METR entities/ concepts/` → 20+ hits | `grep -rn "40%\|hide evidence\|somewhat more widespread" .` → hits **only** in the raw article | ★★★★★ new page |
| Marcus × Hofstadter on 2027 deaths | `grep -n "2027" entities/gary-marcus.md` → 10 hits (page "covers 2027") | `grep -n "Hofstadter\|billion"` → 0; and the existing 2027 section self-declares a paywall gap | ★★★★☆ update |
| Hillel Wayne TLA+ checkers | `grep -ril "TLA+" concepts/` → `formal-methods.md` exists | `grep -n "model check" concepts/formal-methods.md` → one table row; `22\|Apalache\|Helwer` → 0 | ★★★★☆ update |

**Rule to reuse:** for any candidate about a well-covered *topic area*, grep the article's
**specific numbers, proper nouns, and coined phrases** before accepting coverage. A rich
entity page about the author + topic is not coverage of the author's newest argument —
this is the "rich-but-section-stale author page" pattern, here confirmed on
`entities/gary-marcus.md` (620 lines, `updated:` two days ago, still missing the newest
section).

**Bonus gap-signal:** a page that carries its **own provenance caveat** ("the list sits
behind the paywall — fill in if a full-text source becomes available") is a pre-registered
take target. When a later article supplies exactly that missing content, it is a strong
★★★★☆ update, not a duplicate. Grep existing pages for `paywall`, `caveat`, `should be
filled in`, `TODO` to find pre-registered gaps.

## 2. Two-beat / secondhand-source caveats on new concept pages

The METR page is sourced from **Gary Marcus's relay of Reuters and Axios**, not the primary
articles. When creating a page from a commentator's relay of a news report, the page must
carry an explicit Caveats section covering: (a) the relay is secondhand — pull the primary
report before reusing numbers in comparisons; (b) anonymised model labels ("Model 4") must
not be mapped to shipping products without a source that does so; (c) quantifier scope
qualifiers ("in some circumstances") must not be dropped when the number is reused;
(d) the missing counterparty side (Anthropic's response) is recorded as absent, not
implied. Commentator conclusions ("no evidence LLM AI can ever be made safe") are filed as
**commentary layered on the reporting**, explicitly separated from the reported facts.

## 3. Contested-placement pattern

When an article's thesis directly opposes a position already in the wiki (Wayne's
"model checking is the necessary pre-filter for proofs" vs the proof-maximalist vericoding
line in `concepts/formal-verification-llm-agents`), do **not** overwrite or adjudicate —
add the new position and label the pair *contested*, per the AGENTS.md "don't erase
contradictions" rule. One sentence: "worth keeping as contested rather than settled."

## 4. `unsaved_articles` — do not auto-skip everything

Two of the 7 unsaved items still earned triage decisions with `body_excerpt`
"(unsaved_articles — 本文未抽出)":

- **Reference, not skip**: `openai.com/index/...` safety-cases update. openai.com is a plain
  curl-able domain and the item is the **official primary source** for an existing concept
  page (`concepts/frontier-rl-safety-cases.md`). → reference with an explicit downstream
  instruction to curl the body and attach as a source. Company-doc pages (developer docs,
  "prompt engineering guide") stay skip — a doc page is not concept-page material.
- **Skip + deferred note**: Dwarkesh "Sergey Levine – general-purpose robotics in 2027?".
  Cannot be a take without a body, but the coverage probe (`concepts/robotics.md` = 61-line
  thin page; `grep -rn "Sergey Levine"` across entities/concepts = **0 hits**) makes it a
  pre-registered future take. Record that in the skip's `reason_ja` and the log so the next
  run re-evaluates instead of re-discovering.

Skip-by-default for unsaved items remains right; the discriminator is **is the URL a
plain-curl-able authoritative primary source for an existing page?** (→ reference + fetch
instruction) or **a video/paywall/marketing page?** (→ skip).

## 5. `make()` helper with `path=None` for skip items

For skip decisions there is no `candidate_wiki_path`. Passing `candidate_wiki_path=None`
and `raw_path=None` is fine, but note the JSON round-trips as `null` and the downstream
verifier's `find ~/wiki/{namespace} -name "{slug}.md"` step must guard on None. Also:
batch-skip entries deliberately use an empty `url: ""` so URL dedup never collapses them —
dedup on `item_id`.

## 6. Ingest-side: sibling-edit warnings on 4 pages, all survived

`patch` returned `_warning: <page> was modified by sibling subagent '<uuid>' but this agent
never read it` on `entities/gary-marcus.md`, `entities/hillel-wayne.md`,
`concepts/formal-methods.md`, and `wiki/index.md` (parallel pipeline window). Handled
correctly: after each patch, `git diff --stat -- <page>` showed only the expected insertion
count (+18, +13, +1 line), so the sibling's edits were not clobbered. **Do not** treat the
warning as a stop signal; verify with `git diff --stat` and a grep for the new heading.
Do **not** `git checkout` the file — that would discard the sibling's work.

## 7. Commit/push hygiene under a dirty tree

Targeted `git add <the 8-10 paths you touched>` (never `git add wiki/`) kept ~8 untracked
`raw/articles/2026-12-23_*` files from other pipelines out of the commit. Then:

- `git pull --rebase` failed with `error: cannot pull with rebase: You have unstaged
  changes` — caused by a **modified file outside my task scope** (`config/hermes/skills/.../SKILL.md`
  owned by another pipeline). The push had already succeeded, so no action was needed.
- Do not stash/rebase to force a push when the push already worked. Verify with
  `git status -sb` (shows `## main...origin/main` with no ahead/behind) plus
  `git ls-remote origin -h refs/heads/main` compared against `git rev-parse HEAD`.
  That pair is the authoritative "did my commit land" check — safer than reading push
  stdout (both push commands here printed nothing yet both succeeded).

## 8. Frontmatter bump is easy to forget on reference-only writes

After adding a reference entry to `entities/simon-willison.md`, the page still read
`updated: 2026-12-19` and `wiki-graph-health`/staleness checks would flag it. Bump `updated:`
in the same commit as the body edit, including on **reference-only** writes — the reference
is a real change to the page. Final sweep used:

```bash
for f in <touched pages>; do echo "$f: $(grep -m1 '^updated:' $f)"; done
```

## 9. Backslash-in-CJK-literal gotcha (see SKILL.md §CJK blockers family)

A log-entry string containing `\EE` (TLA+ operator) inside a plain triple-quoted literal
emitted `SyntaxWarning: invalid escape sequence '\E'` and would have written `\EE` with the
backslash eaten. `ast.parse` did **not** catch it — warnings are not syntax errors. Fix:
double the backslash / use `r"""..."""` / keep notation in plain text through
`json.dump(ensure_ascii=False)`. Recovery recipe: `cp wiki/log.md /tmp/log.bak` before any
prepend script, restore with `cp /tmp/log.bak wiki/log.md` and re-run.
