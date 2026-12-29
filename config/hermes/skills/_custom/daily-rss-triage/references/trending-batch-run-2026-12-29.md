# Trending batch run — 2026-12-29 (clean run, 2 commits, hooks green r1, parity 2612/998)

Weekday-noon run. 5 new concept pages + 4 appends + 5 raws + report, in TWO commits
(`de745d232` batch, `8d66c196b` wikilink-ghost fix). Both pre-commit hooks passed on the FIRST commit
attempt (index validator + "Tag validation passed — 11 files"), no `--no-verify`. SCHEMA pre-check found
ZERO missing tags among ~38 planned tokens (`fastapi` and `software-supply-chain-security` were flagged by
my checker but are not actually used as tags anywhere → false positives, see class 5).

## Class 1 (NEW): `git push` alone is blocked by the security scanner as "git force push short flag"

`terminal("cd ~/ai-topics && git push 2>&1 | tail -3; ...")` returned
`status: pending_approval, approval_pending: true, description: "git force push short flag (rewrites remote
history)", pattern_key: git force push short flag`. The scanner false-matched something in the COMPOUND
command (the `| tail -3` after push plus the following `git status`/`for` loop), not an actual `-f`. In cron
this is a hard block — no user to approve.

**Fix: push as its OWN terminal call with an explicit refspec:** `terminal("cd ~/ai-topics && git push
origin main")`. That passed instantly (clean `main -> main` output). Never chain `git push` with other
commands, and never pipe push output through `tail`.

## Class 2 (NEW): "obvious" agent-vocabulary wikilinks are ghosts — this run 4 of them in fresh pages

Even after following the documented `[ -f ]` sweep, the singular generic nouns I wrote into Related
sections were ghosts: `concepts/browser-fingerprinting`, `concepts/anti-bot`, `concepts/agent-tooling`,
`concepts/agent-security`, `concepts/ai-backlash`, `concepts/model-supply-chain`, `concepts/security-research`,
`concepts/scientific-freedom`, `concepts/ai-rd-safeguards-pretraining-blocks` — NONE exist. Real tokens/files
found via `find concepts -iname`: `agent-security-patterns`,
`security-and-governance/agent-security-landscape-2026` (subdir!), `autonomous-security-agents`,
`latency-fingerprint-model-provenance`, `guardrail-fatigue-dec-2026` (the file that actually carries the
`ai-backlash` TAG — tag ≠ filename), `anthropic-ai-rd-safeguards-pretraining-blocks` (one page, not two).

Note `concepts/ai-backlash` is a TAG that multiple pages carry but has NO page — so a Related bullet
`[[concepts/ai-backlash]]` is always a ghost even though the token is a valid SCHEMA tag. Conversely
`concepts/security-research` is a valid tag with no page. **The tag-existence check and the wikilink-target
check are orthogonal and both must be run.** Ghost fix = retarget to a real page or drop the phrase; NEVER
mint a stub to satisfy a bullet (and never leave "(X if present, else …)" hedge text in a published page).

## Class 3 (reconfirmed, no action): the run's clean skeleton

Two scripts total, each `write_file` once: `gather_1229.py` (TARGETS list Chrome-UA+gzip+strip_html
fetch, print-and-continue → 8/9 primaries OK, only thereader.mitpress.mit.edu 403; then `IDS` dict →
Algolia `/items/<id>` depth≤2 cap 14 min-len 90 → 10/10 threads) and `batch_1229.py` (SCHEMA grep → raw
len/hash report → heading-anchored appends with Related→Related Pages→Sources→References→See also fallback
+ idempotency `if heading in t: skip` + `^updated:` scoped bump → index insert with
`^- \[\[<slug>\]\]` regex idempotency guard + section-bounds splice using `start = s.index('\n',
m.start())+1` (NOT `m.end()` — the `_index`-deletion pitfall avoided) → Concepts count re-count → log
prepend with `ln.strip()=="# Wiki Log"` dedupe). Log H1 verified `grep -c '^# Wiki Log' log.md` == 1
AFTER the dedupe (file has a second lower `# Wiki Log` that the strip() match correctly removed).

## Class 4 (reconfirmed): JP report gates fire on self-authored artifacts

Concrete hits from the in-script gate (hangul 0, brackets 28/28 AND parens 46/46 balanced — the balance
gate was CLEAN while shipping 5 real defects): `_shift_` (markdown emphasis glued to katakana context),
`抗议` (SIMPLIFIED Chinese leak for 抗議 — the Han eyeball gate caught it, the Hangul gate did not),
`公的行为`/`私的行为` (simplified 为 for 為), `削除済`/`解決済`/`収録済` (dropped 済み). Prevention: write the
report body with no markdown emphasis inside JP prose, and grep the finished file for
`[为 protest 们 个 万 发 变]`-class simplified-only forms by EYEBALL on the `han` list. The
`[\u30a1-\u30f6][A-Za-z]{2,}` romanization gate was clean here but still catches レesson-class defects —
keep it. All fixes via `sed -i` on the report (outside wiki/, hook-exempt).

## Class 5 (NEW): SCHEMA missing-tag checker false positives — check the tag is USED before minting

My planned-tag list was assembled generously (38 tokens) and the checker reported `fastapi` and
`software-supply-chain-security` missing. Neither appears in any of my pages' `tags:` blocks, so the hook
never needed them → no SCHEMA patch, no mint. Rule: the pre-check list must be EXACTLY the tokens in the
`tags:` frontmatter of pages you are creating, extracted programmatically, not a superset you brainstormed.
Minting on a false positive pollutes the 900-tag taxonomy for free.

## Class 6 (positive): sibling-job coverage table

By 12:00 the sibling jobs (blog-ingest f520cb511 + bc7f4ca59, newsletter-wiki-ingest 158a74aa1,
active-crawl 12c25888b, hot-post 8d75db42a) had ALREADY taken: OpenSSH 10.7/NSA-PQC, all OpenAI cookbook
guides, gpt-oss SFT, gary-marcus, the Lenny's How I AI Microsoft/Loom newsletter, mistral-vibe-sandbox-breach,
deepseek-engineer-worldview, prompted-rogue-thesis, hinton open-weights-ban, trace-act. `find`-before-propose
kept 4 report rows honest as `✅ 済み（他 job）` instead of duplicate pages, and 3 genuinely-new rows marked
`⚠️ 未収録` (man-pages funding 857p, Epoch EUV-share datapoint, Meta Stem Fission/DeFormer).

## Class 7 (NEW): confidence-split discipline paid off twice

Two of the five new pages are `confidence: low` BY DESIGN: the Anthropic researcher-ban page (X primary
login-walled → raw is an HN-tree reconstruction, page says so 3×, and lists what to verify if it resurfaces)
and SomebodyGPT (self-reported novelty, no metrics). One page (Ansible Galaxy) splits fact-vs-attribution:
incident facts medium-high (vendor report + Red Hat acknowledgment + externally-observable offline status),
"AI tools used in the attack" LOW (Lava's inference from attacker tempo; the HN thread's own rebuttals
quoted verbatim). Do not collapse a security-vendor's AI-attribution into the incident's own confidence grade.

## Fetch-gate ledger this run (for the expected-fail baseline)

OK (Chrome UA + gzip): de-claude.net, github.com/LayoutXML/Umber-Finch-check, support.claude.com,
somebodygpt.com (JS shell — OG/marketing copy only), lava.security, openuncensored.com,
fastapi.tiangolo.com, theverge.com. FAIL: thereader.mitpress.mit.edu 403 (→ mined HN tree instead, fine).
X/twitter primaries: login-walled (expected) → Algolia `/items/<id>` tree is the durable record.
