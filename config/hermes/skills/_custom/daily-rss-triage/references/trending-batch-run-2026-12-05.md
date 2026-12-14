# Trending-Topics Clean Run — 2026-12-05 (weekday-noon, Sat)

**Stats**: ~35 tool calls · 1 commit (`8fe11e56e`, 19 files, +2252/-5) · BOTH pre-commit hooks green after ONE 2-tag swap · 10/10 primary sources fetched OK first try · 8/8 HN comment trees mined · index count parity first try (Entities 988=988, Concepts 2456=2456) after one post-batch sed correction.

**5 new concept pages** (all HN-lead stories not already covered by morning sibling jobs):
- `concepts/ecc-ai-rediscovery.md` — HN 917/627 (50762585)
- `concepts/openai-dot-autonomous-discovery.md` — HN 643/309 (50768834)
- `concepts/mmm-bench.md` — HN 154/97 (50769052)
- `concepts/openai-revenue-stall-dec-2026.md` — HN 364+263 (50756365, 50760716)
- `concepts/intellectual-debt.md` — HN 596/405 (50757517)

**2 existing-page appends**: `entities/openai.md` (revenue-stall section), `concepts/openai-math-preprint-race.md` (Dot autonomous-discovery section).

**8 raw articles** at `wiki/raw/articles/2026-12-05_<pub>_<slug>.md`, all two-pass sha256'd.

**9 SCHEMA tag mints** on the Domain Concepts line: `combinatorics, nsa, elliptic-curve-cryptography, agent-behavior, real-world-benchmark, andon-labs, vending-bench, intellectual-debt, cognitive-offloading`.

**Sibling coverage confirmed (skip list)** — morning blog-wiki-ingest + newsletter-wiki-ingest + x-accounts-scan + active-crawl already produced: MiniMax M4, Qwen4, Prelude 9B, gpu-smuggling, raschka-open-weight lag (in `entities/sebastian-raschka.md` §"Open-weight lag measurement (Dec 3, 2026)"), Anthropic lattice, NSA PQC advisory, Cloudflare PQC-2027, Anthropic IPO event page, OpenAI-math-preprint-race. Grep `wiki/index.md` before proposing each new page — this morning ~80% of the day's HN-front-page AI cluster was already covered.

---

## NEW CLASS 1: uppercase acronym tag → validator rejection

I minted `NSA` (verbatim, capitalised) into SCHEMA's Domain Concepts line and used it in `concepts/ecc-ai-rediscovery.md`'s `tags:` list. The pre-commit tag validator rejected with:

```
⚠️  TAGS NOT IN SCHEMA.md TAXONOMY (2):
   wiki/concepts/ecc-ai-rediscovery.md:  NSA
```

**Root cause** (`.githooks/pre-commit-tag-validator.py`):
```python
# Backtick-quoted tags: `tag-name`
backtick = set(re.findall(r'`([a-z][a-z0-9_-]+)`', tax_text))
# Bold-prefixed comma-separated: - **Category**: tag1, tag2
for tag in re.split(r',\s*', line):
    if tag and re.match(r'^[a-z][a-z0-9_-]+$', tag):
        plain_tags.add(tag)
```
Both regexes require the FIRST char to be `[a-z]`. `NSA` in SCHEMA is silently dropped from the valid-tag set (SCHEMA has it, but the validator never sees it as a token). My page's frontmatter `tags: [..., NSA, ...]` then compares case-sensitively against that filtered set → rejected.

**Fix pattern (durable)**: mint acronym tags **lowercase** in SCHEMA (`nsa`, `nist`, `nvidia`, `ibm`, `aws` etc. are all already lowercase — the taxonomy convention is strict lowercase-kebab-case per SCHEMA.md's own Guidelines line: *"Tags are lowercase kebab-case only"*) and put the natural-cased acronym in the page's body prose and title. Never mint an uppercase tag expecting it to pass validation. The cheapest pre-check: after minting any new tag, run `python3 -c "import re; print(bool(re.match(r'^[a-z][a-z0-9_-]+$', '<your-tag>')))"` — if False, the validator will reject.

**Recovery** (what I did this run): patch SCHEMA to lowercase the mint (`NSA` → `nsa`), patch the page's frontmatter to match, `git add` both, re-`git commit -m`. The staged tree is preserved across the failed commit; nothing lost.

## NEW CLASS 2: `grep -cw` false-pass when the token exists in index-style PROSE, not the taxonomy

I planned tag `ai-bubble` for the revenue-stall page. Pre-check `grep -cw "ai-bubble" wiki/SCHEMA.md` returned **1** → I proceeded. Validator rejected anyway:

```
wiki/concepts/openai-revenue-stall-dec-2026.md:  ai-bubble
```

The ONLY hit was in a line like `- [[concepts/ai-bubble-economics]] — AI Bubble Economics — …` — an **index-style entry embedded in the taxonomy block** (the SCHEMA.md file can contain `- [[concepts/…]]` prose lines the loader treats as noise, not tags, because they don't match `- **Category**: tag1, tag2`). The regex `re.split(r',\s*', line)` only fires inside `- **Category**:` lines.

**Sharpened pre-check rule** (extends the existing "grep -cw is necessary-not-sufficient" pitfall): on any tag fire, don't just grep the stem in SCHEMA — grep **only** the taxonomy category lines. Concrete recipe:
```bash
awk '/^## Tag Taxonomy/{f=1;next} /^## /{f=0} f' wiki/SCHEMA.md | grep -cw "your-tag"
```
Or:
```bash
grep '^- \*\*' wiki/SCHEMA.md | grep -cw "your-tag"
```
If the second grep returns 0, the tag is NOT in the taxonomy regardless of what the naive whole-file grep says. This run's `ai-bubble` returned cw=1 whole-file but cw=0 on the taxonomy-lines-only check.

**Map-don't-mint rule reconfirmed**: `ai-bubble` was rejected, and the right answer was to swap to `ai-bubble-economics` (an existing canonical, same family as the sibling page's tags), not to mint `ai-bubble`. The sibling concept pages all use `ai-bubble-economics` / `ai-bubble-bailout` — there is no bare `ai-bubble` carrier page.

## Vendor fetch run was 10/10 (no 403 class hit)

Chrome-UA + gzip `fetch_sources.py` got 10/10 first pass: an.dywa.ng (8,070), schneier.com (35,848), echo.ls (2,989), andonlabs.com (44,975), noemamag.com (31,179), theguardian.com (8,070), futurism.com (6,952), newscientist.com (9,796), spectrum.ieee.org (10,247 — paywalled but top free slice captured), sebastianraschka.com (2,980). Notable: **spectrum.ieee.org returns the boilerplate membership-wall text at the head of the stripped body** (Sentry init snippet + "Saving articles to read later requires an IEEE Spectrum account" ...). If you need the article body, mine the HN comment tree instead — this run the comments carried the substance.

## Comment-mine script (verbatim working recipe)

```python
def mine(name, oid):
    url = f"https://hn.algolia.com/api/v1/items/{oid}"
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    r = urllib.request.urlopen(req, timeout=30)
    d = json.loads(r.read(3_000_000).decode('utf-8', 'replace'))
    out = []
    def walk(n, depth):
        if len(out) >= 14: return
        if depth <= 2:
            txt = re.sub(r'<[^>]+>',' ', n.get('text') or '')
            txt = html.unescape(txt); txt = re.sub(r'\s+',' ',txt).strip()
            if len(txt) >= 90:
                out.append(f"[{n.get('author','?')}] {txt[:500]}")
        for c in (n.get('children') or []):
            walk(c, depth+1)
    walk(d, 0)
    print(f"\n### {name} ({oid}) — {len(out)} comments")
    for line in out[:14]: print(line)
```
Parameters reconfirmed: `read(3_000_000)` (large cap, 2026-10-24 pitfall), depth ≤ 2, min length 90, cap 14. 8/8 stories produced report-grade author-attributed quotes in one 45-second run.

## Raw-file two-pass sha256 helper (working, all 8 first try)

```python
def write_raw(fname, title, source_url, hn_id, body, extra_note=""):
    content = body.strip() + "\n" + (extra_note or "")
    fm = (f"---\ntitle: {title}\nsource: {source_url}\n"
          f"hn: https://news.ycombinator.com/item?id={hn_id}\n"
          f"published: 2026-12-04\ningested: 2026-12-05\nsha256: pending\n---\n\n")
    with open(f"{OUT}/{fname}", 'w') as f:
        f.write(fm); f.write(content)
    s = open(f"{OUT}/{fname}").read()
    parts = s.split('---\n', 2)  # ['', fm, body]
    real_h = hashlib.sha256(parts[2].encode('utf-8')).hexdigest()
    open(f"{OUT}/{fname}", 'w').write(s.replace('sha256: pending', f'sha256: {real_h}'))
```
Hashing the body AFTER the split (not the pre-strip intermediate) is the difference between passing and failing verification.

## Batch script (working skeleton, six idempotent stages)

1. `shutil.copyfile` staged pages from `/tmp/hn/page_<name>.md` with `[ -f dst ]` skip guard.
2. Heading-anchored appends into existing pages: try `["\n## Related", "\n## Related Pages", "\n## Sources", "\n## References", "\n## See also"]` in order, else append at EOF. Scope the `re.sub(r"^updated: ...$")` bump to the frontmatter block only (`re.match(r'^(---\n.*?\n---\n)(.*)$', s, re.S)` then sub on the frontmatter group).
3. Index sorted-insert: find `## Concepts` header index → next `## ` header index → within that section, skip `_index` hub lines, insert before the first `- [[concepts/foo]]` line whose extracted target is strictly greater than the new target.
4. Bump `## Concepts (N pages)` via regex on `(## Concepts \()(\d+)( pages\))`. Correct for the batch's own inserts; the sibling-job race still requires the post-final-commit re-count (see 11-10 pitfall).
5. Log prepend with `ln.strip() == '# Wiki Log'` dedupe (must be `.strip()` — the file has a lower legit `# Wiki Log` line above the italic intro that an exact-match dedupe would miss).
6. Post-run wikilink resolution check: extract every `[[target]]` from newly-written pages via `re.finditer(r'\[\[([^\]|]+)', body)` and verify `[ -f wiki/<target>.md ]` for each.

## Post-compaction resume check that saved a re-run

Mid-run I lost track of which pages already had sections. The `if heading in s: skip` guard on the two `APPENDS` meant I could re-run the batch script after fixing the missing-wikilink list (three bad targets found by the resolution check: `concepts/proactive-agents` → `concepts/ambient-agents`, `concepts/rogue-openai-agent` → `concepts/rogue-ai-agent-activity`, `concepts/technical-debt` → drop to plain prose) without duplicating the append. Re-ran once, output was `SKIP entities/openai.md: heading already present` for both appends and `SKIP index: X already present` for all 5 entries.

## Report pre-delivery gates (all passed first try)

```python
import re
r = open('inbox/rss-scans/daily-scan-2026-12-05-trending.md').read()
print('hangul:', len(re.findall(r'[\uAC00-\uD7AF]', r)))          # 0
han = re.findall(r'[\u4e00-\u9fff]{2,}', r); print(sorted(set(han))) # eyeball
print('「」:', r.count('「'), r.count('」'))                          # 24=24
print('（）:', r.count('（'), r.count('）'))                          # 18=18
```
All Han spans were legitimate JP kanji compounds (収録・未収録・追記・事業・市場・広告 etc.), no simplified-only leaks. 「」 and （） balanced cleanly because I wrote English quotes with ASCII "…" OUTSIDE 「」 spans and JP quotes inside.

## Coverage-check grep that paid off

```bash
cd ~/ai-topics/wiki && for kw in ecc elliptic-curve poincare openai-math openai-dot \
    autonomous-discovery intellectual-debt prelude open-weight-gap raschka jailbreak \
    personal-finance million-bench andon goldman-sachs ai-jobs ai-surveillance \
    redmond honeypot artexpot openai-capital openai-funding; do
  r=$(find concepts entities events -iname "*${kw}*" 2>/dev/null | head -3 | tr '\n' ' ')
  echo "$kw => ${r:-NONE}"
done
```
Then for `openai-funding-shortfall` (an existing SCHEMA tag), `grep -rn "openai-funding-shortfall" --include="*.md" . 2>/dev/null | grep -v raw/ | grep -v SCHEMA` confirmed NO concept page carried it — so minting a new page tagged with that existing tag was legitimate.

## Not-a-new-page calls that paid off

- `Claude still falls for old jailbreak exploits` (HN 371, spectrum.ieee.org) → `grep -A12 tags: wiki/concepts/ai-jailbreaking.md` showed the existing jailbreak page doesn't yet mention the Anthropic IPO security angle, but the story is a rehash of a well-known jailbreak-durability observation attached to a paywalled IEEE piece — marked ✅ in the coverage table, no new page.
- `Personal Finance in Claude` (HN 212) → the Claude Personal Finance feature was already in `entities/anthropic.md` under a Nov 8 2026 heading, and this HN post was the May 2026 ChatGPT feature resurfacing under a similar name. Coverage-table only.

## SKILL.md 100k ceiling (reconfirmed 12-05)

`skill_manage(action='patch')` on `daily-rss-triage` returned:
```
SKILL.md content is 101,060 characters (limit: 100,000).
```
The SKILL.md is now 1k chars over the ceiling — any future patch must first **remove** content (or move a block into `references/`) before adding. Concrete next-patch plan: the `Phase 1b: Low-Article Day Fallback` section carries a long list of `**Reference (verified YYYY-MM-DD)**: ...` pointers — the four oldest (2026-11-02, 11-03, 11-08, 11-10) can be reduced to one-line stubs pointing at their `references/` file (the file already carries the detail; the SKILL.md pointer only needs the class name + one-line hook). That frees 3-5k and unblocks future additions. Until then, add new trending-run knowledge as `references/trending-batch-run-<date>.md` files only, and update the SKILL.md pointer list via a `patch` that also drops or shortens an older entry.

## Note on skill routing

This file lives under the `daily-rss-triage` skill's `references/` (per that skill's own instruction that "the same ambiguity affects skill_manage patches on `trending-topics-reporting` — patch `daily-rss-triage` instead and keep trending-topics guidance here"). Future trending-topics runs should read this alongside `references/trending-batch-run-2026-11-27.md` (compound-tag `grep -cw` FALSE PASS class) — the two files together cover the current tag-validator pitfall family.
