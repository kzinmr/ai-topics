# Newsletter Wiki Ingest — 2026-12-03 patterns (post-watchdog completion run)

Context: pre-run reported `ok:false` ("failed to parse JSON response from newsletter-triage output") but `triage_latest.json` was valid — confirmed again the **read-the-checkpoint-first** rule (`references/ingest-pre-run-parse-false-alarm.md`). This run *completed* a batch the 18:10 UTC watchdog had manually half-recovered after a 503.

## 1. "Watchdog recovery complete" ≠ applied at depth — audit four things

A watchdog/503-recovery entry in log.md claiming "manual completion of N triage takes" can still leave real gaps. Per batch, verify:

1. **Take pages written from digest metadata only.** Watchdog recovered page had an explicit disclaimer ("content summary above is from the episode title + digest framing, not a transcript") and was a 27-line stub. The triage `body_excerpt` contained verbatim transcript quotes — proving the body WAS fetchable via `open.substack.com` even though the raw digest file was pure UI-chrome links. Do NOT trust a stub's own disclaimer as final; attempt the fetch.
2. **`sources:` frontmatter entries listed but body thin** — known false-positive pattern, applies to watchdog-created pages too.
3. **References never written.** Both triage references were archived but absent from their `candidate_wiki_path` page bodies (grep unique claims per reference: "link retraining" 0 hits in ai-bubble-economics, "strongest open model" 0 in amazon-ergo). `git show --stat` on the prior commit is NOT sufficient evidence — also grep each reference's unique claim in the page body.
4. **Uncommitted sibling work.** The watchdog added cross-link sections + `updated:` bumps to 3 entity pages but never committed them. `git status --short -- wiki/` at start of every ingest run; commit leftover same-batch work at the end.

## 2. Full-HTML curl fetch recovers Substack podcast transcripts the digest dropped

The raw digest (`wiki/raw/newsletters/...`) contained ONLY play_card/app-link/redirect chrome — but `curl -sL https://open.substack.com/pub/{pub}/p/{slug}` returned 420KB with the FULL transcript embedded in `<p>` tags (~84 paragraphs, timestamped "HH:MM:SS Speaker: text" format). Same page the email preserved only tracking URLs for.

Recipe (cron-safe, write_file to /tmp + terminal):
```python
r = subprocess.run(["curl","-sL","--max-time","25",url], capture_output=True, text=True, timeout=40)
paras = re.findall(r"<p[^>]*>(.*?)</p>", r.stdout, re.DOTALL)
clean = [html.unescape(re.sub(r"<[^>]+>","",p)).strip() for p in paras]
clean = [t for t in clean if len(t) > 40]
```
Then keyword-targeted verification instead of dumping the body into context: index the paragraph list and print only paras matching triage-claimed terms (e.g. "six months", "Artificial Analysis", "5,000 dimensions", "4.21"). Validated on Interconnects #21 (robotic.co, post 227568972) and Vanishing Gradients (hugobowne, post 227593878) — both resolved 200 with full body, both `isAccessibleForFree:false` flagged but effectively free.

Triage `body_excerpt` is a good predictor of recoverability: if it contains verbatim transcript/essay quotes, the open.substack.com fetch will contain them in full.

## 3. Watchdog entries bury the log.md H1

A watchdog prepended its entry at line 0, pushing the `# Wiki Log` H1 down to line 29. Not corruption (log is newest-first by design) — but don't "helpfully" re-anchor on the H1; new entries still anchor on the first `## [` line wherever it is.

## 4. Coined-term greenfield → new concept page even when sibling pages are rich

"benchmark-industrial complex" grepped 0 hits wiki-wide while `benchmarking-crisis`, `benchpress`, `ai-benchmarks` all existed richly. Correct move was a NEW short concept page (term coinage + failure modes + wikilinks into the existing cluster), not enriching a sibling. Tags: reuse SCHEMA-adjacent ones (`benchmark, evaluation, benchmark-framing, llm-evaluation`) — grep SCHEMA.md before inventing; `benchmark-optimization` was NOT a SCHEMA tag, `benchmark-framing` was.

## 5. Broken wikilink slug caught by `ls`, not by hooks

Watchdog page linked `[[concepts/it-s-hard-to-eval-is-a-product-smell]]` but the file is `its-hard-to-eval-is-a-product-smell.md`. Pre-commit hooks miss dangling links (known). Cheap defense: `ls wiki/<candidate_wiki_path>` for every wikilink you author or inherit when touching a new page cluster.

## 6. Reference-application placement pattern

For dated skeptic-memo references into a big concept page (ai-bubble-economics, 637 lines): follow the page's existing convention — dated `## <Month> <Year> Update: <title> (<source>, <date>)` section inserted before `## Sources`, plus append raw path to the frontmatter `sources:` array and bump `updated:`. Sibling-write warnings fired on ai-bubble-economics/amazon-ergo/index.md but diff confirmed no clobber — re-read before patching, trust the diff after.
