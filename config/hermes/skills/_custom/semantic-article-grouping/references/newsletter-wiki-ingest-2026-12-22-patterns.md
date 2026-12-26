# Newsletter-wiki-ingest patterns — 2026-12-22 (run 20261222T101106Z)

Validated 2026-12-22. 60 decisions (4 take / 4 reference / 52 skip), 5 pages created, 6 enriched, single commit pushed.

## 1. Pre-run `ok:false` "failed to parse JSON response" — read the CHECKPOINT first, never rebuild

Pre-run script output:
```json
{"ok": false, "error": "failed to parse JSON response from newsletter-triage output",
 "output_path": "/opt/data/.hermes/cron/output/<job>/<ts>.md"}
```
`triage_latest.json` (mtime ~2 min before the output file) was **valid JSON with all required fields** (run_id match, action Counter). This is the third confirmed false-alarm shape:
- shape A: prompt-echo-padded output file, valid checkpoint (`ingest-pre-run-parse-false-alarm.md`)
- shape B: pre-run `ok:false` with valid `triage_latest.json` (`blog-wiki-ingest-2026-12-15`)
- shape C (this one): the *wrapper markdown* is the unparseable artifact; the checkpoint is fine

Decision rule: validate the checkpoint with one `python3 -c` (keys + run_id + action Counter) before ANY rebuild logic. Only the 503-busy / missing-`recommended_action` shape (`newsletter-wiki-ingest-2026-12-10-triage-503-rebuild.md`) justifies a rebuild.

## 2. web_extract may be absent from the cron toolset — canonical curl+`<article>/<p>` body-fetch script

Check available tools before calling `web_extract`; this cron profile had none. Substitute: write_file → `/tmp/fetch_bodies_<date>.py`, run via terminal. Worked for both custom-domain Substack (`lennysnewsletter.com`, 179KB → 15 paras) and `hugobowne.substack.com` (287KB → 29 paras) with no open.substack fallback needed:

```python
import subprocess, re, html, json
def fetch(url):
    r = subprocess.run(["curl","-sL","--max-time","25","-A","Mozilla/5.0 ... Chrome/120",url],
                       capture_output=True, text=True, timeout=40)
    return r.stdout
def extract(h, out):
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.DOTALL):
        try:
            d = json.loads(m)
            if isinstance(d, dict) and d.get('headline'):
                out['headline'] = d.get('headline')
                out['jsonld_body'] = max(out.get('jsonld_body',''),
                                         d.get('articleBody') or d.get('body_html') or '', key=len)
        except Exception: pass
    art = re.search(r'<article[^>]*>(.*?)</article>', h, re.DOTALL)
    seg = art.group(1) if art else h
    paras = re.findall(r'<(?:p|h2|h3|blockquote|li)[^>]*>(.*?)</(?:p|h2|h3|blockquote|li)>', seg, re.DOTALL)
    out['paragraphs'] = [html.unescape(re.sub(r'<[^>]+>','',p)).strip() for p in paras
                         if len(html.unescape(re.sub(r'<[^>]+>','',p)).strip()) > 40]
    return out
# JSON-LD body_html was 0 for BOTH posts (confirms metadata-only caveat).
# If paras < 5, retry via open.substack.com/pub/{pub}/p/{slug}.
```
Podcast posts: `<p>` extraction yields the full shownotes/quote block — enough for take-quality body content per BODY-READING MANDATE.

## 3. index.md insertion under sibling race: Python line-scan, not patch

`patch` failed on index.md with a sibling-subagent `_warning` + fuzzy-match misses (index lines contain truncated `...` text that shifts between reads). Reliable pattern: read lines, iterate, append the new `- [[slug]] — desc` line after the entry whose slug sorts immediately before, `assert inserted`, write back. Alphabetical placement notes from this run:
- `agentic-eval-engineering` inserted after `agentic-commerce` (index is NOT perfectly alpha-sorted — insert into the local cluster)
- person entity `chris-albon`: insert before the first `- [[entities/chris-*]]` whose slug > `chris-albon`; fallback = after last same-prefix line
- Update section header counts (`## Entities (N pages)`, `## Concepts (N pages)`) via `sed -i`, then `python3 scripts/validate_index.py` must print clean.

## 4. archive_triage.py "All items already archived (dedup)" is a VALID completion

The triage cron job itself commits+archives (`git log` showed `wiki: archive newsletter triage skips+references 2026-12-22` before ingest ran). Ingest re-running `archive_triage.py newsletter --keep-reference` returning `{"ok":true,"message":"All items already archived (dedup)","archived":0}` is success, not failure. Do not re-archive or hunt for the file. Verify instead with `git log --oneline -3` that the triage commits exist.

## 5. log.md prepend anchor when the header block exists

This log.md has `# Wiki Log` + an italic subtitle on lines 1–2, then `## [` entries. Anchor on the first line starting `## [` and insert before it — anchoring on `# ` matches the H1 and buries/duplicates the heading. Write the script via write_file → /tmp → terminal. Verify with `head -6 wiki/log.md`. Rotation: file was ~4051 lines; watch the 5000-line boundary, cut only on a `## [` boundary.

## 6. Git sequencing with a dirty worktree

`git pull --rebase` fails while sibling jobs hold unstaged changes elsewhere in the repo (skills/, config/). Correct sequence: targeted `git add wiki/<your files>` → commit → `git push` directly (fast-forward push succeeded even when pull-rebase was blocked). Never stage beyond your own files.
