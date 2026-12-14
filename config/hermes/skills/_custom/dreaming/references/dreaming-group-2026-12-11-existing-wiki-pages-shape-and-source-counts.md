# dreaming-group 2026-12-11 — existing_wiki_pages dual shape + source_counts as coverage map (clean grouping run)

Run `20261211T180057Z`, 46 articles, 10 decisions (2 takes / 4 refs / 4 batched skips), archive 8 new URLs (total 3,712), commit `121c03376`, both pre-commit hooks green first try with selective staging. No recovery paths needed — this reference captures the efficiency signals the clean run produced.

## 1. `existing_wiki_pages` has TWO shapes — probe before using it as a coverage signal

The cron prompt's injected `existing_wiki_pages` list is NOT a reliable filename inventory. Two observed shapes:

- **Injected-brief shape (this run)**: a bloated dump that *looks* like full page text and reports a large page count. Do not eyeball it for "is topic X covered" — it is lossy reporting, not the on-disk truth.
- **On-disk checkpoint shape (this run, the trustworthy one)**: `p["payload"]["existing_wiki_pages"]` is a plain `list[str]` of 3,574 relative paths (`concepts/a2a-agent-protocol.md`, ...). Coverage gate = **membership-test this list**, not `search_files`/`grep` for topic keywords.

Probe shape in one cheap call (no pipe, cron-safe):
```bash
python3 -c "
import json
p=json.load(open('/opt/data/.hermes/cron/data/dreaming/latest.json'))['payload']
ewp=p['existing_wiki_pages']
print(type(ewp).__name__, len(ewp), ewp[:3])"
```
If it prints `list 3574 ['concepts/...', ...]`, build `set(ewp)` and gate take-vs-skip on `f"concepts/{slug}.md" in s` / `f"entities/{slug}.md" in s`. Faster than per-topic grep and avoids the documented `search_files` false negatives.

When the injected summary disagrees with the checkpoint (page counts, article counts), **trust the checkpoint** — same rule as the `collected_articles: 0` injection-mismatch pitfall.

## 2. `source_counts` dict VALUES are upstream collect's own triage notes — free coverage map

`payload["source_counts"]` is not just counts. In the 12-11 checkpoint the KEYS are triage dispositions written by the pre-run collect step, e.g.:
- `"saved; joint Harvey report. Ingested into entities/sierra, entities/harvey, and LAB/tau-Knowledge benchmark pages."`
- `"**recovered** (Cohere Transcribe 2 Nano ported to ONNX 4-bit ~290MB, runs in WebAssembly on iPhone Safari)"`
- `"leave-alone: routine distro security-errata table, no AI relevance"` / `"saved (community/philanthropy, low wiki value)"`

Read these before any wiki grep: articles whose source key already names a wiki page are **pre-tagged as already-ingested** by the collect agent → skip without re-verifying from scratch; keys marked `saved`/`**recovered**` but naming NO page are the genuine triage pool. This cut the verification set from 46 to ~10 articles.

## 3. Two-probe gap gate for take candidates (validated, 2/2 takes confirmed greenfield)

For each candidate before marking take, BOTH must fire:
1. **Path membership**: `candidate_wiki_path` (or its plausible slug) absent from the `existing_wiki_pages` set.
2. **Specific-claim grep**: `grep -ic "<article's unique thesis string>" <nearest-topic-page>` returns 0 (not just the topic keyword — the *claim*).

12-11 examples: Goedecke "low output volume" → `grep -ic "low output\|output volume" concepts/dark-factory-software-factory.md` = 0 despite the 425-line page being dense with other factory material (Factory.ai/Warp/Uber) — the page-name match is NOT thesis coverage. Anyscale GLM → `grep -ic "glm\|migrat" entities/anyscale.md` = 0. Both passed → genuine takes. Items that pass probe 1 but fail probe 2 are the covered-by-sibling / author-accumulation class → skip.

## 4. Batched-skip decision shape (kept the decisions array at 10)

Non-take/reference items collapsed into 4 batched skip decisions (Willison tooling release batch x10, author-essays x7, non-AI misc x8, OpenAI CSR x1), each with a `reason_ja` enumerating the member titles + the page that covers each. Downstream dreaming-wiki-ingest only reads takes/references; batched skips exist for the archive record. Archive ran cleanly on this shape: 8 candidates, 8 new, 0 dedup (fresh URLs, unlike a saturated stale pool).

## 5. Staging (repeat of wide-dirty-tree rule, validated again)

`git status` showed ~70 sibling-artifact files (skills M/D, raw/articles ??, newsletters ??). Staged ONLY: `wiki/log.md` + dated archive JSON + `archive_index.json`. `git commit -m` in cron, hooks green, no `--no-verify`. log.md was healthy (single `# Wiki Log` at L1, italic intro present) — the anchored-insert prepend script with the `ln.startswith("# Wiki Log")` count==1 assert wrote cleanly in one pass; no repair script needed.
