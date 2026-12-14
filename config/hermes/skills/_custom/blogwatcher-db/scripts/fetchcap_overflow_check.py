#!/usr/bin/env python3
"""Fetch-cap overflow check: list articles discovered on RUN_DATE that are in the
blogwatcher DB but ABSENT from the blog_ingest checkpoint saved+unsaved lists.

When blog_ingest hits its per-run fetch cap, scan.total_new is bigger than articles.total
and the overflow articles appear in NEITHER saved_articles NOR unsaved_articles. This
diffs the DB against the checkpoint so you can recover the AI-relevant ones.

EDIT RUN_DATE and (if needed) LATEST before running. Usage: python3 fetchcap_overflow_check.py
"""
import sqlite3, json, os, sys

RUN_DATE = "2026-12-11"  # EDIT THIS
LATEST = "/opt/data/.hermes/cron/data/blog_ingest/latest.json"

DB = "/opt/data/.blogwatcher/blogwatcher.db"
if not os.path.exists(DB):
    import subprocess
    r = subprocess.run(["find", "/", "-path", "*.blogwatcher*", "-name", "*.db"],
                       capture_output=True, text=True, timeout=20)
    cands = [p for p in r.stdout.split() if p.strip()]
    if not cands:
        sys.exit("blogwatcher.db not found")
    DB = cands[0]

cp = json.load(open(LATEST))
seen = set()
for k in ("saved_articles", "unsaved_articles"):
    for a in cp.get(k, []):
        seen.add(a["url"].rstrip("/"))

conn = sqlite3.connect(DB)
conn.row_factory = sqlite3.Row
rows = conn.execute(
    "SELECT b.name blog, a.title, a.url, a.is_read "
    "FROM articles a JOIN blogs b ON a.blog_id=b.id "
    "WHERE DATE(a.discovered_date)=? "
    "ORDER BY b.name, a.discovered_date DESC",
    (RUN_DATE,),
).fetchall()

print("RUN_DATE=%s total DB rows=%d" % (RUN_DATE, len(rows)))
overflow = [r for r in rows if r["url"].rstrip("/") not in seen]
print("OVERFLOW (in DB, not in checkpoint): %d\n" % len(overflow))
for r in overflow:
    print("  [%s] read=%s :: %s :: %s" % (r["blog"], r["is_read"], r["title"], r["url"]))
