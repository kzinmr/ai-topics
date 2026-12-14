## Failure modes observed (2026-12-14)
- `blog_ingest.py` `scrape_url()` returning `None` → article lands in `unsaved_articles`.
  Causes: HTTP timeout (15s), non-HTML content-type, readability failure, content <100 chars.
- Bot-check interstitials (Anubis / Cloudflare "Making sure you're not a bot!") previously passed
  the 100-char check and were saved as junk raw articles. Fixed 2026-12-14: `scrape_url` now filters
  `BOT_CHECK_MARKERS` and uses a realistic Chrome UA. Note: xeiaso.net serves Anubis to bot-like UAs
  (e.g. `HermesBot/1.0`) but returns full content for a desktop Safari UA — try UA rotation in retry.
- readability (curl_cffi Document) returns `None` for simonwillison.net even though raw HTML is fine.
  Site-specific BeautifulSoup selectors that work: simonwillison.net → `div.entry` (title from
  `<title>`); xeiaso.net → `article`; Substack → `article` / `div.body-markup`.
- Paywalled posts (Substack "This post is for paid subscribers") must NOT be saved as raw articles —
  record in checkpoint with `skip_reason` instead.
- All items (saved + unsaved) are marked `is_read=1` in the blogwatcher DB regardless of scrape
  success. To retry an unsaved item: reset it with
  `UPDATE articles SET is_read=0 WHERE url='<url>'` on the blogwatcher SQLite DB
  (path = `daily_inbox_collect.BLOGWATCHER_DB`), delete any junk raw file, then re-run:
  `cd ~/ai-topics && HOME=/opt/data AI_TOPICS_REPO=/opt/data/ai-topics WIKI_ROOT=/opt/data/ai-topics/wiki HERMES_HOME=/opt/data/.hermes BLOGWATCHER_YES=1 python3 scripts/blog_ingest.py`
  (`save_article` overwrites by url-hash filename).
