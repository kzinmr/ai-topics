# Recovering False-Negative `unsaved_articles` + Leave-It-Alone Classifications

Companion to the SKILL.md section "`unsaved_articles` Are Marked Read Too (no retry)".
The 2026-12-02 blog-ingest run recovered 2 false-negatives and correctly left 4 alone;
this file records the reusable recipes so the next run does not re-derive them.

## Recovery recipe (the two-step that worked)

For every `unsaved` URL, first run the curl diagnostic from SKILL.md. When it shows a
full-size HTML page with the article text in the markup, recover with this exact flow:

1. `write_file` the raw into `wiki/raw/articles/` with frontmatter copied verbatim from a
   SIBLING raw of the same source (e.g. for a simonwillison.net recovery, copy the
   frontmatter from `simonwillison.net--2026-dec-1-datasette--*.md`). Only `title`, `url`,
   and the 8-hex filename suffix change; `fetched_at`/`source`/`tags: [blog, raw]` stay.
2. Patch BOTH `cron/data/blog_ingest/latest.json` AND the run archive
   `cron/data/blog_ingest/blog_ingest_<runid>.json` with a standalone `/tmp/*.py`
   (Pattern B — do NOT `cat | python3`, the tirith scanner blocks it):
   - remove the URL from `unsaved_articles`
   - append `{blog,title,url,raw_path}` to `saved_articles`
   - append the same dict to `supplemental.extra_saved`
3. `cd /opt/data/ai-topics && git add wiki/raw/articles/ && git commit && git push`.
   The checkpoint JSON files live under `.hermes/cron/data/` (not in git) — edit in place, no commit needed.
4. **Also append a `## <date> <time> UTC — blog-ingest` entry to `wiki/log.md`** in the same
   commit batch (scan count, saved/recovered breakdown, highlights with NJ-worthy titles, raw
   count, report path), and cross-check the day's morning hot-post against recovered
   OpenAI/company announcements to confirm no competing NJ≥4 story was missed at delivery time.
   Verified 2026-12-13 — the log entry is the data source `wiki-daily-report` reads later.

Verified working 2026-12-02: `openai.com--index-openai-aws-reinvent-2026--*.md` (348KB
page, full prose) and `simonwillison.net--2026-dec-1-datasette-2--*.md` (15KB beat stub).
Verified working 2026-12-06: `openai.com--index-joint-statement-recent-advances-cryptography--*.md`
(340KB JS page, `<article>` region) and `simonwillison.net--2026-dec-5-datasette-agent--*.md`
(link-blog post, no beat classes — see next section).

## Simon Willison "beat" post — exact DOM locations

Willison release/quote "beat" posts are ~10 real lines inside a ~390-line HTML shell, so
readability output drops under the ~100-char floor → false-negative. The text lives in:

- `<span class="beat-commit">` → the release one-liner (e.g. "— An open source
  multi-tool for exploring and publishing data"), pair with the release `<a>` title+URL.
- `<div class="beat-note blogmark-body">` → the main note prose (may contain `<a>` links).
- `<title>` → `Release: datasette 1.0a46` style (strip the `Release: ` prefix for the H1).

Extract links with `re.findall(r'href="(https?://[^"]+)"[^>]*>([^<]+)</a>', html)` and keep
the GitHub release / docs.datasette.io / datasette.io links — they are the citations.

**⚠️ Link-blog posts have NEITHER class (confirmed 2026-12-06, `datasette-agent/`).**
Willison's plain "Link Blog" posts (no commit, no blogmark quote) carry no
`beat-commit` / `beat-note blogmark-body` / `entry-wrapper` / `article` element at all.
Do NOT conclude "unscrapeable" from those selectors missing. Generic recipe that worked:

1. `re.sub(r'<(script|style).*?</\1>','',h,flags=re.S)` then strip `<header>/<nav>/<aside>`.
2. Locate the first `<h1>...</h1>` (it's the site title "Simon Willison's Weblog", NOT the
   post title), take the markup AFTER it, and `re.split(r'Recent Articles', rest)[0]` —
   the post body lives entirely between the first `<h1>` and the literal `Recent Articles`
   splitter.
3. Strip tags, unescape. Trailing tag cloud / sponsor boilerplate is harmless; keep the
   tag list, drop the rest.

Post title comes from `<title>` (no `Release: ` prefix on link posts) or the leading
linked `<a>` in the body.

## OpenAI News / Substack / company-blog pages that false-fail

`openai.com/index/*` pages are JS-bundle-heavy (300KB+ HTML) yet contain the FULL article
prose inside `<article>...</article>`. Do not assume "big JS page = unscrapeable". Pull the
`<article>` region, strip tags, unescape, and you usually get publishable raw in one pass.
Same applies to most Substack company posts — check before abandoning.

**⚠️ OpenAI customer-story pages (`openai.com/business/customer-stories/*`): never cut on the FIRST 'Contact sales' (reconfirmed 2026-12-13, `mozilla-firefox-security`).** The page header carries a "Contact sales" CTA button ~2KB into the `<article>` region, right after the Company size/Region/Industry/Products metadata, while the real prose lives AFTER it (article region ~38KB, ends before `Join the new era of work` ~23KB). A naive `body.split('Contact sales')[0]` collapses the raw to the ~200-char hero paragraph — it silently "succeeds" but loses the whole article. Correct recipe: take the `<article>` region, cut ONLY at `Join the new era of work`, then drop junk LINES whose prefix matches `Contact sales`, `Email address *`, `Subscribe`, `Keep reading`, `More than 1 million`. Generic rule for any CTA-heavy company page: filter boilerplate by whole-line prefix match, never substring-split mid-article. After any extraction, sanity-check `len(body)` against the `<article>` region size — a >100:1 collapse means your cut fired too early.

## Leave-It-Alone classifications (confirmed unscrapeable / handled elsewhere)

Only mark a URL as "leave it" after the curl diagnostic confirms it. These 4 are the
recurring confirmed cases — do not spend cycles on them:

| Source pattern | Symptom | Verdict |
|---|---|---|
| `nytimes.com/...?unlocked_article_code=...` | returns paywall/teaser shell | leave — relayed coverage usually saved via a scrapeable blog (e.g. daringfireball links out but the NYT body is gated) |
| `lwn.net/Articles/NNN/` with `[$]` in title | `curl` → `<title>Subscription required [LWN.net]</title>`, ~5KB page, only subscription-begging text | leave — hard paywall, NOT a false-negative. Confirm via title before deciding. |
| `lwn.net/Articles/NNN/` "Security updates for <day>" | full-size `<main>` but content is a routine distro security-errata table (AlmaLinux/Debian/Fedora CVE rows), zero AI relevance | leave — scrapeable but low-value; do not spend a recovery cycle. Recover only pages with substantive narrative prose. |
| `copilot.money/download?utm_source=...` (any `[Sponsor]` item under daringfireball) | ad landing page (`<title>Download | Copilot Money ...`) | leave — advertising, never an article. Strip the entry from `unsaved_articles` in both latest.json and the archive (done 2026-12-08, recorded under `supplemental.notes`). |
| `nytimes.com/...` returning `<title>Page Not Found</title>` (~29KB NYT error shell) | even with `unlocked_article_code`, curl gets a 404 shell | leave — confirmed 2026-12-08 (Lisa Jackson, Tesla/SpaceX merger). |
| `youtube.com/watch?v=...` (e.g. under daringfireball, or all of the "AI Engineer" blog) | no article body | leave — handled by the `youtube-content` skill / `fetch_transcript.py`, not the blog raw pipeline. Conference-keynote bursts (e.g. 6 AI Engineer Sydney talks in one run) are all expected unsaved; note the count in the report, no action. |
| `truthsocial.com/@user/posts/...` and other SPA shells | empty `<div id="root">` / `__NEXT_DATA__` | leave — JS-only shell, no static text. The story is usually covered by a scrapeable relay. |

Key distinction the next agent must preserve: a BIG HTML page is NOT evidence of a JS shell.
Big-but-prose-present (OpenAI) → recover. Big-or-small-but-empty-shell (LWN paywall page,
TruthSocial, NYT teaser) → leave. The deciding test is always "is the article text physically
in the markup?", never the byte count.
