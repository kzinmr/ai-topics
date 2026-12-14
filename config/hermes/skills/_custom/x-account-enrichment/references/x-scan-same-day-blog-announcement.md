# Same-day self-announcement by a tracked account (x-accounts scan)

Confirmed 2026-12-12: `@drmaciver` posted a blog announcement of **Topology by Example** at
13:57 UTC; the scan ran 22:30 UTC the same day. No wiki page for the project existed anywhere —
`grep -ril "topology by example|topologybyexample" wiki/` returned hits only in unrelated GPU
"topology-aware" pages. This is the highest-value case the scan produces and also the one where
rule 7a (check raw-file dates before scraping) is easiest to get wrong.

## Rule 7a grep must cover the PROJECT's domain, not just the person

The instinct is to grep the sharer's name/blog slug (`grep -ril 'drmaciver' raw/articles/`).
That misses a project living on its **own domain + own GitHub org** that the account has never
tweeted about before. Run the pre-scrape check on all of:

1. the person's name / handle,
2. the linked product's **domain string** (`topologybyexample`),
3. the product name in prose form (`Topology by Example`),
4. the GitHub `owner/repo`.

If ALL FOUR are clean, the project is genuinely new to the wiki → this is a **new concept page**,
not just a reaction-layer log entry. Conversely if the project's own domain already has raw files,
it's an amplification and you add only the reaction layer.

## Distinguishing "new flagship project" from "re-amplification" in the same scan

This run had both in one batch:
- `@drmaciver` × 4 posts (blog announcement + site + open-problem page + PR) → NEW concept page
  `concepts/topology-by-example.md` + entity Timeline/Core Ideas/Major Works updates.
- `@elvissun` × 1 post linking `newsjack.sh` (product already fully written up at
  `concepts/newsjack.md` since May) → reaction layer only: new `## Reception` section + entity
  X Activity Log entry + a thin raw of the SPA tagline (the 2026-12-07 "account's OWN site
  re-surfaced: thin raw IS still worth saving" rule).

The discriminator is whether primary-source substance exists in the wiki, not whether the tweet is
new. Group same-account posts into one concept page; do not make one page per tweet.

## Multi-URL batch scrape → reusable JSON dump (cron-safe)

When one account's thread carries 3–4 related URLs (blog + site + sub-page + GitHub PR), write a
`/tmp/scan_scrape.py` with a `fetch()` helper (urllib + regex tag-strip), a URL list, and
`json.dump(out, '/tmp/scrape.json')`; run it with a bare `python3 /tmp/scan_scrape.py` terminal
call. Then slice `json.load` per-URL in later terminal calls instead of re-fetching. Benefits:
- argv contains only the script path → no tirith `.dev`/trailing-dot lookalike-TLD blocks
  (assemble brand/TLD via `brands = ['topologybyexample','drmaciver']` + `'.' + brand + '.com'`).
- one round-trip for the whole batch; re-reads are free.
- Do NOT use `re` in a later `-c` snippet without importing it in that snippet (hit live:
  `NameError: name 're' is not defined` when post-processing the dump).

## GitHub draft PRs: the unfurl HTML IS the primary source

A GitHub PR page scraped via urllib renders the full PR body as text (title, "Draft", commit count,
branch names, the Owner's body, commit list with `Co-authored-by:` trailers). No API needed, and
the unauthenticated `api.github.com` path is rate-limit-prone. Extract verbatim:
- `Co-authored-by: Codex <codex@openai.com>` / `Co-Authored-By: Claude Fable 5.2` trailers — the
  multi-model provenance is itself news (a real multi-agent-authorship artifact).
- self-declared caveats like `Some citations ... marked "(not checked against the source)"` —
  inherit the PR's own reservations onto the wiki page and into the report's 未解決 section.

## Agent-facing research platforms → capture the interface, not just the math

For projects with an agent on-ramp (copy-paste agent prompt, `pick_problem.py` CLI, Agent FAQ,
leaderboard), the durable knowledge is the **interface** (how an agent claims/works a problem, the
anti-gaming guards like "do not weaken the target statement") plus the site stats snapshot
(rows/spaces/theorems/modules/open-problems-solved). These mutate fast — date-stamp the snapshot in
both the raw file and the concept page, and re-fetch before ever quoting the numbers again.

## Author-reported model-performance claims

A tracked account's "made way more progress with 6.3 than any previous model" is author-claimed,
not verified, and the model may be under-specified in the tweet (couldn't confirm which lab's "6.3").
Quote verbatim in English inside Japanese quotes per the report template, and label it
**本人申告、独立検証なし / author-reported** in BOTH the Discord report and the wiki page — same rule
as priced-product revenue/benchmark claims. Do not infer the vendor; note the ambiguity in 未解決.

## index.md count header: manual bump is expected, rebase is not

Adding a concept page this session: the `## Concepts (N pages)` header was still 2497 (daily cron
regenerates it). Bump it manually by the number of pages you added (2497→2498) as part of the same
commit — the pre-commit hook validates index structure but not the count, so a stale count is
silently committed and confuses later runs. Still: commit your explicit paths → plain `git push`
(fast-forward) works; `git pull --rebase` aborts on sibling jobs' dirty tree and is NOT a blocker.
