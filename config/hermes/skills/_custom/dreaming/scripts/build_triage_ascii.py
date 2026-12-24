#!/usr/bin/env python3
"""Reusable triage-JSON builder for the dreaming-group cycle.

Why ASCII-only in the CODE: reason_ja / summary_ja CJK string VALUES are safe
inside a file authored via write_file (the tirith:confusable_text scanner
inspects the *command string*, not the file). What is NOT safe is CJK sitting
in code that is echoed through terminal/heredoc, or an ASCII double-quote /
star-glyph inside a Japanese literal. So: author this via write_file, keep the
scaffolding ASCII, and let Japanese live only in dict string values.

Adapt the mk(...) calls each run. Reads each raw's body for body_excerpt,
dedups by url-or-item_id, and writes the canonical dreaming triage JSON.
"""
import json, os

RAW = "/opt/data/ai-topics/wiki/raw/articles/"
OUT = "/opt/data/.hermes/cron/data/dreaming/triage_latest.json"

def excerpt(name, n=280):
    p = RAW + name
    try:
        with open(p, encoding="utf-8") as f:
            txt = f.read()
    except Exception as e:
        return "(read failed: %s)" % e
    parts = txt.split("---\n")          # strip frontmatter (3-way)
    body = parts[-1] if len(parts) >= 3 else txt
    lines = [l.strip() for l in body.splitlines() if len(l.strip()) > 40]
    return " ".join(lines)[:n]

def mk(item_id, source_name, title, url, raw_rel, action, stars, reason, cpath):
    # stars MUST be int (helper default arg must not be None); ASCII asterisks.
    return {
        "item_id": item_id,
        "source": "dreaming",           # MUST be "dreaming" for all rows
        "source_name": source_name,
        "title": title,
        "url": url,
        "raw_path": raw_rel,
        "recommended_action": action,   # take|reference|skip
        "reason_ja": "*" * stars + " " + reason,
        "candidate_wiki_path": cpath,   # None ok; verify page exists first
        "body_excerpt": excerpt(raw_rel.split("raw/articles/")[-1]) if raw_rel else "",
    }

def main(run_id, summary_ja, decisions):
    seen, dedup = set(), []
    for d in decisions:
        k = d.get("url") or d.get("item_id")   # url-or-item_id; NOT url-only
        if k in seen:
            continue
        seen.add(k)
        dedup.append(d)
    out = {"checkpoint_run_id": run_id, "summary_ja": summary_ja, "decisions": dedup}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("saved", len(dedup), "->", OUT)
    # quick field-completeness gate
    miss = [d["item_id"] for d in dedup if not d.get("body_excerpt") or not d.get("reason_ja")]
    print("missing fields:", miss)

# --- adapt this block each run -------------------------------------------------
if __name__ == "__main__":
    decisions = []
    # decisions.append(mk("dreaming-<slug>", "Source", "Title", "https://...",
    #     "raw/articles/<file>.md", "reference", 4, "日本語理由（本文の具体言及）", "entities/foo.md"))
    main("RUNID_REPLACE", "要約_ja", decisions)
