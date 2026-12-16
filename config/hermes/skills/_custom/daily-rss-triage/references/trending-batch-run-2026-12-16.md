# Trending-batch run — 2026-12-16 (weekday noon, 7 pages / 6 appends / 9 raws / 1 report, hooks green round 1, parity 2527/991)

Clean-run class catalog for this date. Three real defect classes, all **silent** (no hook fire, no exception at authoring time).

## Class A (NEW): raw frontmatter destroyed by `split("---\n", 2)` when the stripped body opens with `---`

The documented sha256 recipe `body = raw.split("---\n", 2)[2]` silently corrupts a raw file when the **stripped article body itself begins with a `---` line**. Common cause: `strip_html` renders `<hr>` / page rules / nav separators as a bare `---`, and after the title line several fetched bodies started that way (go.dev, krebsonsecurity, blog.google, radaibench all had it in this run).

What happens: the writer emits `---\ntitle: "…"\nsource: …\n---\n` + body, and the body's own leading `---` is consumed by whatever split reads it back, so the parsed "frontmatter" swallows the real closing fence. On disk the file becomes `---` + blank + raw article text with **no closing `---`** — i.e. the entire article is parsed as frontmatter and there is no body.

Why it is invisible: the writing path just does `open(fn,'w').write(fm + body)`. Nothing errors. It surfaces later as `IndexError: list index out of range` from `parts[2]`, or as `grep -m1 'sha256:' <file>` printing **nothing**.

Rules:
1. Build frontmatter from a **joined list**, then verify in the same function:
   ```python
   fm = "\n".join(["---", f'title: "{t}"', f"source: {u}", "type: article",
                   f"date: {d}", "ingested: {d}", f"sha256: {h}", "---", ""])
   open(fn,"w").write(fm + body)
   s = open(fn).read(); parts = s.split("---\n", 2)
   assert len(parts) == 3, f"FRONTMATTER BROKEN {slug}"
   assert hashlib.sha256(parts[2].encode()).hexdigest() == h, f"HASH MISMATCH {slug}"
   ```
   The two asserts turn a silent corruption into a loud one at authoring time. (This run caught all 9 files at once only because the asserts were added in the fix pass — the first pass reported "saved … (N chars)" for every file while producing 9 broken files.)
2. Cheaper prevention: strip a leading `---` off the body before hashing **and** writing —
   `while body.startswith("---"): body = body.split("\n", 1)[1].lstrip()` — and do the strip **before** computing `h`, so the hash covers the final bytes.
3. Always eyeball `head -9` of one raw before staging the rest: line 2 must be `title:`, not blank.

## Class B (NEW): blanket sha256 rehash pass overwrites sibling jobs' committed raws

Never run "rehash every `2026-12-DD_*` file in `raw/articles/`". By 12:00 UTC the sibling jobs (newsletter-wiki-ingest 10:18, blog-wiki-ingest, active-crawl) have already committed their own raws for the same date prefix. The blanket pass reported "rehashed" for **34** files this run, 2 of which were committed files belonging to newsletter-wiki-ingest (`…interconnects.ai_can-you-trust-hugging-face-downloads…`, `…simonwillison.net_gpt-63-astra-beast-video-3d…`) — they showed up as ` M` in `git status` and would have been swept into the trending-topics commit by a blanket `git add wiki/`.

Recovery that worked: `git checkout -- <the two sibling files>` (verified 0 remaining ` M` under `raw/articles/`), then scoped `git add` of only the 9 filenames you authored. Prevention: pass an **explicit list of your own filenames** to the rehash loop, never a glob on the date prefix.

## Class C (EXTENDS the existing log-prepend pitfall): do not assert "top line == `# Wiki Log`" on the *input* file

The file legitimately started with a **blank line** and carried its single `# Wiki Log` H1 at **line 58** (above a `---` separator and an older auto-fix entry). The documented branch that prepends after the existing header then failed `assert new.split("\n")[0].strip() == "# Wiki Log"`. If you loosen that assert instead, the new dated entry lands in the **middle** of the log — a worse outcome than a crash.

Shape-independent fix (converges for 0, 1, or 3 existing headers):
```python
lines = log.split("\n")
body  = [l for l in lines if l.strip() != "# Wiki Log"]
new   = "\n".join(["# Wiki Log", ""] + entry.split("\n") + body)
assert sum(1 for l in new.split("\n") if l.strip() == "# Wiki Log") == 1
assert new.split("\n")[0].strip() == "# Wiki Log"
```

## Class D (REPEAT of 2026-12-13): `%`-format on a log/report string containing literal `%`

`entry = """… landing rate halved to 30% … 0.860 AUC … 18.6% …""" % TODAY` → `TypeError: not enough arguments for format string`. Three literal percent signs, one `%s`. Use an **f-string** for any log/report body containing percentages, or `.replace("{DATE}", TODAY)`. The 12-13 reference recorded the same class with `%` in a log entry; the trigger here was benchmark percentages, which are unavoidable in eval-heavy days.

Note the interaction with the `tirith:confusable_text` block: you cannot dodge into a `cat > file << 'EOF'` heredoc for JP-heavy report bodies, so f-strings in a `write_file`-authored script remain the only safe route.

## What did NOT cost a round-trip (positive validation)

- **SCHEMA tag pre-check worked first time.** `grep -cw` over the full planned tag set (55 tokens) before writing any page; the pre-check flagged `agent-routing`, `artificial-analysis`, `nubank`, `ai-mathematics`, `team-scaling` as unminted. Four were dropped, one (`agent-routing` → already covered by `model-routing`) removed. Both hooks then passed on the **first** commit — zero SCHEMA recovery round-trips, unlike 12-09/12-11/12-12/12-13/12-15.
- **Cheapest gate confirmed again**: `grep -A6 tags: <same-topic-sibling>.md` for `concepts/multi-agents/agent-team-swarm` gave the real token `agent-team-swarm` directly; `model-routing` was already in SCHEMA so `agent-routing` was a synonym to drop, not mint.
- **Wikilink sweep caught 9 ghosts** across 7 pages (`agent-evaluation`, `agent-orchestration`, `benchmark-framing`, `agent-security`, `ai-generated-code`, `cognitive-deskilling`, `llm-judge-hallucination`, `real-world-benchmark`, `model-capability-degradation`) — all of these are **SCHEMA tags or obvious nouns that have no page**. `find concepts entities -iname` found the real targets (`concepts/multi-agents/agent-orchestration`, `concepts/agent-security-patterns`, `concepts/code-review-bottleneck`, `concepts/cognitive-debt`, `concepts/evaluation/llm-as-judge`, `concepts/silent-model-capability-degradation`, `concepts/ai-benchmarks/judgebench`, `concepts/hurdle-agent-evals`). Rule holds: a token being a valid tag says nothing about a page existing, and vice versa.
- **Index insertion**: scoping to `## Concepts` → next `## `, filtering `_index`, and inserting before the first whole-name strictly greater worked across 6 inserts with zero misplacement. Count regex bumped 2520 → 2527 and matched the post-commit `grep -c` exactly (no reconciliation commit needed) — rare but achievable when no sibling job writes index.md during your run.
- **Fetch batch**: 9/10 primaries OK with Chrome UA + gzip sniff (`voyageai.com` 403 is the one expected gate). `mine_comments.py` 11/11 with `read(3_000_000)`, depth ≤2, cap 13, min-len 90.
- **JP report gates** all green on first pass: `hangul: 0`, `「」 48/48`, `（） 55/55`, no katakana+latin adjacency hits.
- **`git commit -m` in cron**: passed both pre-commit hooks with no `--no-verify` ("✓ wiki/index.md clean (3720 lines)" + "✅ Tag validation passed — 16 files").

## Day shape (for trend continuity)

Six of seven lead stories reduce to one axis: **AI removing a quantity constraint that an institution assumed was permanent** — attacker-hours (Krebs/ARTEX), implementation-cost > review-cost (Go), headcount = capacity (Anthropic 43k agents vs 5.3k employees), checklist-score implies clinical safety (RadAIBench), price appears on the invoice (ThePricer opaque caps), and the policy debate being an innovation-economics debate (Open Intelligence Foundation moving it to First Amendment doctrine). Good template for a future "assumption-invalidation" cluster page.
