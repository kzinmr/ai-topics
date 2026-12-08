# Trending batch run — 2026-12-08 (clean run, ~35 calls, 1 commit / 13 files, hooks green after ONE fix)

Weekday-noon run. 7/8 primary fetches OK (reuters 401 → Algolia comment tree), 12/12 comment threads mined, 1 new page + 4 appends + 4 raws + report. Only round-trips: the `open-weights` tag fire and JP report typo fixes.

## NEW class 1: plural/singular compound tag FALSE NEGATIVE — grep BOTH stem forms

Planned tag `open-weights` on the new `concepts/cohere-transcribe-2.md`. Pre-check `grep -cw open-weights wiki/SCHEMA.md` → 0 (correct FAIL signal), but the recovery had a twist: substring grep `grep -o '[a-z0-9-]*open-weight[a-z0-9-]*'` shows SCHEMA carries the SINGULAR `open-weight`, yet the three obvious sibling pages (`open-weight-ai-regulation.md`, `open-weight-vs-closed-llm-gap.md`, `open-weights-licensing-tightening.md`) do NOT carry `open-weight` in their frontmatter at all — they use `open-source`. So the two documented recovery routes (swap-to-sibling-tag / map-to-compound) disagreed: sibling frontmatter said `open-source`, SCHEMA stem said `open-weight`. Correct answer was the SCHEMA stem `open-weight` (it IS minted; the siblings just don't use it). Rule: when a page-name-derived tag fires, run `grep -cw <stem>` AND `grep -cw <stem>s` against SCHEMA and prefer the one that actually hits, EVEN IF the same-named sibling pages use a different tag — a sibling's frontmatter is evidence, not authority.

## NEW class 2: ALL documented JP-report gates pass green on 3 real self-authored defects

The concrete gates (hangul count, `han {2,}` eyeball, bracket balance, per-line katakana+latin regex) printed clean while the report shipped:

1. A single Han char fused to a latin loanword INSIDE a quote span (Han-char + "rometer"). The han-grep uses Han-range `{2,}` so a lone Han char is invisible; the romanization gate needs a katakana prefix `[\u30a1-\u30f6][A-Za-z]` and a Han char is not katakana. Fix by using katakana correctly (バロメーター).
2. A garbled status token repeated 5x down a table column (should be 本日収録). Range greps can't see it because it is well-formed JP. **Add an intra-report repetition gate**: `from collections import Counter; Counter(re.findall(r'[\u3040-\u30ff]{4,}', report)).most_common(10)` — any 4+ char hiragana/katakana string appearing >=3 times deserves a manual read of one instance. Typos that are "consistently wrong" are the class range-greps structurally cannot catch.
3. Simplified-form kanji for 題材 (题材) — passes every range check because it is valid CJK; only reading catches simplified-only forms (题材/软件/银行 family).

## Confirmed (no action)

- `.hermes/home/` path for the skill scripts dir is where `find ~/ai-topics/config/hermes/skills -name hn_algolia_supplement.py` lands this profile (`/opt/data/.hermes/home/ai-topics/config/hermes/skills/_custom/daily-rss-triage/scripts/`) — cp as its own terminal call, ls-verify, then run (chained cp+run pitfall avoided).
- Foreground terminal timeout param is ignored (>60s kills) — backgrounded hn_supp + points sweep with notify, as documented.
- `cat file | python3 -c` pipe-to-interpreter block re-confirmed; read_file for checkpoints.
- Newsletter-triage `summary_ja` + ingest `decisions[].recommended_action` give near-complete sibling coverage state: 12-08 morning pipelines had already covered HyMath, local-models-good-enough, llm-ui-smells, honeypot, mid-conversation, sovereign agents, ARR=fraud, Horizon Labs, Higgs-Multilingual — the honest trending output was 1 new page + 4 appends, not batch creation.
- `wiki/log.md` H1 present, exactly 1; index counts reconciled post-commit as NO-OP (both headers at parity — still run the check).
- `grep -cw` on all 11 planned tags (model/benchmark/multimodal/cohere already minted) caught nothing else; single mint (`speech-recognition`, Models line) was enough.
- Reuters 401 again on lead political story → Algolia item tree saved as `type: hn-discussion` raw with the Reuters URL in the body, page cites thread-derived.
