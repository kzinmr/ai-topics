# Blog-triage dated patterns — 2026-12-06 (run_id 20261206T100044Z)

20 decisions: 4 take, 2 reference, 14 skip. Batch of 13 saved raws + 7 unsaved_articles.

## 1. cron `execute_code` BLOCKED at TOOL level even WITHOUT subprocess

The existing 12-02 note (`references/blog-triage-2026-12-02-patterns.md`) says cron blocks
`execute_code` for `subprocess` reads. **Extend that: the block is unconditional in cron mode.**
This session called `execute_code` with a plain batched `read_file` loop
(`from hermes_tools import read_file`) — NO `subprocess`, NO shell — and it was refused:

```
BLOCKED: execute_code runs arbitrary local Python (including subprocess calls
that bypass shell-string approval checks). Cron jobs run without a user present
to approve it. Use normal tools instead...
```

**Lesson for cron blog-triage:** do NOT plan an `execute_code` step to "read 13 raws at once".
Use parallel `read_file` tool calls (4 per block worked cleanly) and `terminal` for grep/find.
Reserve `write_file`→`terminal python3` for the JSON builder (which is what the CJK pitfall
section already mandates anyway). The `from hermes_tools import ...` trick is an
interactive-session-only affordance; assume it is gone in cron.

## 2. Quote-post vs its own original IN THE SAME BATCH → skip the quote

When a curator quote-post and the original document it quotes BOTH arrive as candidates in the
same checkpoint, take the richer ORIGINAL and skip the quote-post (stars=2, reason: content fully
duplicated by the in-batch take). Concretely: `simonwillison.net "A quote from Joint statement
from OpenAI and Anthropic"` (1.1KB quote) was skipped because the batch also carried
`openai.com/index/joint-statement-recent-advances-cryptography` (2.7KB full statement) as a take.

This is the **in-batch** analogue of the existing `blog-triage-quote-post-dedup.md` (which covers
cross-run dedup via the original author's entity page). Quick test before spending a take slot:
does another candidate in this same array carry the same document with a fuller body? If yes, the
quote-post is a skip.

## 3. Crypto / post-quantum cluster routing map (Dec 2026 state)

The Dec 2026 AI-cryptanalysis story is split across FOUR concept pages that are heavily interlinked.
Before any take on a crypto/PQC/ECC/lattice article, route to the right one — and expect most to be
★★★★☆ existing-page updates, NOT new pages:

| Page | Covers |
|---|---|
| `concepts/anthropic-lattice-cryptography-result.md` | Anthropic lattice quasi-poly result, title-leak episode, CIRG assessment |
| `concepts/ecc-ai-rediscovery.md` | NSA Dec-1 ECC advisory, n^(1/3) index-calculus rediscovery hypothesis, P-384 fallback, ~2^85 cost |
| `concepts/nsa-post-quantum-migration-advisory.md` | Dec-2 NSA PQC advisory, 8-company joint statement, hybrid-deployment fight (NSA vs NIST) |
| `concepts/cloudflare-post-quantum-2027.md` | Cloudflare "Project Quantum Leap" full-PQC-by-2027 |

Pitfalls seen:
- The **Dec-5 OpenAI+Anthropic 2-company joint statement** is a DISTINCT document from the **Dec-2
  8-company joint statement** the NSA advisory page already covers. Same "joint statement on
  cryptography" keyword — do NOT treat the page as covering both. Grep the page body for the SPECIFIC
  signatory count / date / claims before declaring covered. Concrete Dec-5-only facts absent from
  every page: PQC migration pulled forward to H1 2027, Shafi Goldwasser "slowing legitimate research
  won't stop adversaries" quote (grep `goldwasser` = 0 wiki-wide), methods/timelines withheld.
- `search_files target='files'` on `concepts/` for "Superintelligence"-style stubs returns 0; pair
  with `find -iname` + `grep -c ""` (existing SKILL.md warning, reconfirmed here on datasette/stepfun).

## 4. "Model-release, zero-hits = greenfield new entity" reconfirmed

`find entities concepts events -iname "*stepfun*" -o -iname "*step-5*"` → 0, `grep -ril stepfun` in
wiki (excl raw) → only incidental mentions, `index.md` → absent. A Together AI pricing/API guide
carrying first-party numbers (1M ctx, 3-tier $1.00/$0.10/$2.70 per M, cache hit-rate 52/60≈95%,
894,064-token request $0.8942, tool-call 19/20, AA Index 29→40, DeepSWE 62→74.8%) is a greenfield
★★★★★ new entity page even though the publisher (Together AI) and eval names (Terminal-Bench,
DeepSWE, AA Intelligence Index) all already have wiki pages. The eval-name matches are DECOYS —
route to a new model page, not the eval pages.

## 5. Same-batch reference-not-take for thin policy news

Cory Doctorow's California Right-to-Human-Customer-Service-Act post carries a genuine first-party
policy fact (2027-01-01, ≥$500M revenue, human in 15 min, AB-1609, Zbur, $5k/$10k fines — all
0-hit wiki-wide) but is a Pluralistic link-post with one substantive lead. Rated reference
(`concepts/ai-regulation-2026.md` subsection) not a standalone take. Heuristic: a single concrete
regulatory data-point buried in a long opinion roundup → reference tier; a whole article that IS the
policy analysis → take.
