#!/usr/bin/env python3
"""List DB articles for a run date that are missing from the blog_ingest checkpoint.

Usage: edit RUN_DATE then `python3 fetchcap_overflow_check.py`.
Outputs the overflow list (in DB but not in saved_articles/unsaved_articles) so the
agent can decide which to scrape as supplemental saves per
references/fetchcap_overflow_recipes.md.
"""
import json, sqlite3
from pathlib import Path

RUN_DATE = "YYYY-MM-DD"
DB = "/opt/data/.blogwatcher/blogwatcher.db"
LATEST = Path("/opt/data/.hermes/cron/data/blog_ingest/latest.json")

d = json.loads(LATEST.read_text())
seen = {a["url"] for a in d.get("saved_articles", [])} | {
    a["url"] for a in d.get("unsaved_articles", [])}
conn = sqlite3.connect(DB)
conn.row_factory = sqlite3.Row
rows = conn.execute(
    "SELECT b.name, a.title, a.url FROM articles a JOIN blogs b ON a.blog_id=b.id "
    "WHERE DATE(a.discovered_date)=? ORDER BY b.name", (RUN_DATE,)).fetchall()
missing = [r for r in rows if r["url"] not in seen]
print(f"DB rows: {len(rows)}, in checkpoint: {len(seen)}, overflow: {len(missing)}")
for r in missing:
    print(f"  [{r['name']}] {r['title']}\n    {r['url']}")
