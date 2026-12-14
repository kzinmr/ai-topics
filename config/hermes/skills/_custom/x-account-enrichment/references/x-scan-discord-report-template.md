# X Accounts Scan → Discord Report Template

Template for the Japanese-language Discord report produced by the `x-accounts-scan` cron job. Use this structure when generating the final report.

## Report Structure

```
## 📡 X Accounts Scan レポート — YYYY-MM-DD (HH:MM UTC)

### スキャン概要
| 項目 | 数値 |
|------|------|
| 追跡アカウント | N |
| スキャン実行 | N / N（予算消化）|
| 新規投稿 | **N件** |
| エラー | N |

### 🔥 主な発見

#### 1. Account Name (`@handle`) — テーマ見出し 🏷️

**① Project/Topic Name — 一言説明**
- 箇条書きでポイント（日本語、簡潔に）
- 🔗 [URL](URL)

**② Second Topic**
- ...

> 💡 **評価**: なぜ重要か・AI/エージェント分野での位置づけを1-2文。

#### 2. Next Account...

---

#### N. その他ピックアップ

| アカウント | 内容 | AI関連度 |
|-----------|------|---------|
| Name (`@handle`) | 簡潔な説明 | ⭐⭐〜⭐ |

### ✍️ Wiki 更新内容

| 操作 | ファイル | 内容 |
|------|----------|------|
| ✏️ 更新 | `entities/xxx.md` | 説明 |
| 🆕 作成 | `concepts/xxx.md` | 説明 |
| 🆕 保存 | `raw/articles/xxx.md` | 説明 |
| 📋 更新 | `index.md` · `log.md` | 更新反映 |

**コミット**: `abc1234` — `wiki: ...`

### 📊 トレンド観測

1. **テーマ1**: 説明
2. **テーマ2**: 説明
3. **テーマ3**: 説明
```

Cross-check the overview table against the script summary every run — the fields the user
wants to see at a glance are `tracked_accounts`, `accounts_scanned`/budget, `new_posts`,
`with_errors`, and the `cursor_start`→`cursor_next` rotation. When
`accounts_skipped_budget` is non-zero, add a sentence to the table caption saying it is the
request budget, not dead handles, and that coverage continues in later runs (see
`wiki-ingestion-pipelines` → `references/x-accounts-scan-cron.md`).

## Formatting Conventions

- **Language**: Japanese throughout (report body, evaluations, table headers)
- **Emoji**: Use sparingly — section headers (📡, 🔥, ✍️, 📊) and topic markers (🛠️, 🎙️, 🔒) only
- **@handles**: Always include with backtick code formatting (`@handle`)
- **Links**: Use `🔗` prefix for external links, keep URLs compact
- **Verbatim quotes**: when an author's own words are the evidence (a product tagline, a
benchmark claim, a refusal to use a new model, a *self-assessment of another lab's credibility*),
quote them **in the original English inside Japanese quotation marks** and italicize, rather
than paraphrasing into Japanese. The report is Japanese; the primary-source text stays English —
same rule as the wiki pages themselves. Paraphrasing a sharp judgement ("I don't find myself
reaching for the new 6.2 models") into Japanese loses exactly the phrasing worth citing later.
Self-deprecating or self-correcting lines are the highest-value category to preserve verbatim —
*"I need to give google more credit in my mind, have been desensitized after the TurboQuant
thing"* carries its information in the wording (2026-12-02).

**Priced products get the price, and outcome claims get labeled.** When a tracked account is
selling something, record the author's own number verbatim in the report and the wiki (e.g.
*"$0.86 for a full SEO report (first one is free)"*) — per-artifact vs per-seat pricing is itself
the news. Revenue / traffic / benchmark figures from product accounts are **author-claimed, not
independently verified**: say so in both the report and the page, ideally in the same sentence,
rather than reporting them flat.
- **Evaluations**: Each major discovery gets a `> 💡 **評価**:` block — 1-2 sentences max, focused on AI/agent relevance
- **AI関連度**: Star rating (⭐〜⭐⭐⭐) for items in the misc section. ⭐ = tangential, ⭐⭐ = somewhat relevant, ⭐⭐⭐ = directly AI/agent
- **Wiki update table**: Use emoji for operation type — ✏️ update, 🆕 create, 📋 index/log
- **Commit hash**: 7-char short form

## Content Selection Rules

1. **Prioritize posts with external URLs** — pure text posts rarely warrant wiki pages
2. **Skip replies** unless they contain standalone value — see "Reply Evaluation Heuristics" below
3. **Group by account** — if one account has multiple posts, present them together
4. **De-prioritize non-AI content** — Python libraries, desktop toolkits, open-source governance → "その他ピックアップ" section only
5. **Save raw articles** for any blog post that gets wiki attention (entities updated or concepts created)
6. **Check for an existing events/ page before reacting to a big news link.** Major industry news (CEO changes, launches, incidents) is often already covered from newsletters/RSS by the time the X scan sees it — grep `wiki/events/` and `wiki/raw/articles/` first (e.g. `grep -ril '<person-or-slug>' events/ raw/articles/`). If an event page exists, ADD a dated reaction/follow-up section citing the tweet, and update the sharer's entity page — do not create a duplicate event page or re-scrape the primary source (its raw file likely already exists).
7. **Prefer concept-page case-study sections over new pages** for links that fit an existing taxonomy page (e.g. a new production sandbox writeup → case-study section in `concepts/agent-sandbox-patterns.md`; a weight-editing result → section in `concepts/activation-steering.md`). Update the page's `sources:` and `updated:` in the same pass.
7a. **Check raw-file dates before scraping a "new" link.** The scan's `created_at` is the *tweet* date, not the article date — a post surfacing today can link to an article ingested weeks ago by active-crawl, x-bookmarks, or a prior scan (2026-11-16 example: Ronacher tweet linked his Nov 9 essay whose raw file had existed since Nov 10; Hugo amplified two already-covered Anthropic/Block pieces). Always `grep -ril '<slug-or-title>' raw/articles/ concepts/ events/` first. If the raw file or topic page exists, skip scraping and skip new-page creation — add only the **reaction layer**: an X Activity Log entry on the sharer's entity, and/or a dated `## Reception` bullet on the concept page (who amplified, verbatim quote, what they valued — e.g. "opening with Kierkegaard is a boss level move"). The amplification itself is the new knowledge, not the article. When no Reception section exists on a concept page, create it and add the amplifiers as `[[entities/...]]` wikilinks.

### Reply Evaluation Heuristics

When evaluating whether a reply has standalone value (rule #2), ask: **"If you strip the @mentions and reply context, does this post still communicate something meaningful?"**

| Signal | Action |
|--------|--------|
| Links to a **new model release, tool, or project** (HF repo, GitHub repo, launch page) | ✅ Has standalone value — process it |
| Links to a **substantive blog post or paper** by the author | ✅ Has standalone value — process it |
| Links to **minor docs update, changelog entry, config tweak** | ❌ Skip — "その他ピックアップ" at most |
| Pure text reply (opinion, agreement, critique) without external link | ❌ Skip |
| Multiple replies from same account forming a **coherent thread** (same topic, consecutive timestamps) | Evaluate as group — may have standalone value together |
| Reply linking to author's own previous work (e.g., "we updated this") | Check if the linked content is new or already captured in wiki |
| Non-AI domain link (general software, personal projects unrelated to AI/agents) | ❌ Skip |
| **Reference link** (Wikipedia, MDN, docs homepage, definitional page) with no commentary | ❌ No scrape — reaction layer only (see below) |

### Reference links are not articles

A `status: 200` `external_url` pointing at a third-party encyclopedia/registry (Wikipedia, MDN, RFC
index, vendor docs home page) is the account *pointing at* something, not publishing something. Do
NOT scrape it into `raw/articles/` and do NOT create a concept page that mirrors a public reference
work that will still exist verbatim in 5 years. Instead add a dated entry to the sharer's entity
`## Recent X Activity` describing what was shared, and connect it to the closest existing concept
page. (Confirmed 2026-11-22: `@ankrgyl` shared the WinFS Wikipedia article with no commentary — no
scrape, a short entity log entry framed against `[[concepts/graph-db-overengineering-rag]]` was the
whole update.) Test: would the wiki lose any primary-source substance if the link were never
scraped? If no, reaction layer only. This is the link-level analogue of rule 7a.

**Example from 2026-07-31 scan**:
- Daniel Han reply "Lossless UD-Q8_K_XL is out!" linking to HF model page → ✅ processed (new model quantization)
- Dax Raad reply "updated:" linking to privacy docs page → ❌ skipped (docs-only, no new substance)

### Registry artifacts ARE articles — do not over-apply the rule above

"Registry" in the rule above means **registry of public knowledge** (encyclopedia, RFC index, package
*documentation* homepage). It does NOT cover **artifact registries**, where the page IS the primary source
for something the tracked account built: Hugging Face model / dataset / Space / **Container Image** /
**Storage Bucket** pages, GitHub releases, PyPI packages, Docker Hub images, npm. Scrape those into
`raw/articles/`.

HF is the richest case and the scan JSON's `links[].title`/`description` are misleadingly thin:
- `huggingface.co/containers/<user>/<name>` → size, arch, digest, tag count, the `docker pull cr.hf.co/...` line.
- `huggingface.co/buckets/<user>/<bucket>/tree/<path>` → per-file name/size/hash table **plus the embedded
  README rendered as text**, which often carries the entire technical substance (build recipe, commands,
  author's own field notes). Scrape BOTH URLs in one script when a tweet pairs an image with a bucket.
  (Confirmed 2026-11-29: `@vanstriendaniel`'s two-line reply "The image ... The script that builds it ..."
  — all substance lived in the bucket README: 14.7 KB static x86-64 binary, built inside an HF Job, `crane`
  push to `cr.hf.co`, plus no-KVM / public-image-only / CPU-quota-throttling / noisy-host decode notes. The
  tweet text alone would have produced a worthless log entry.)

**Reply-value corollary: judge a reply by its LINK, not its prose.** A throwaway two-line reply that links a
new artifact has standalone value; a witty reply with a non-AI community link (Reddit thread) gets
activity-log text only. Same table row as "Links to a new model release, tool, or project" — worth reading
literally, because thin prose tempts you to skip the post before opening the link.

### Account's OWN site re-surfaced: thin raw IS still worth saving (2026-12-07)

When a tracked account re-recommends or re-links its **own** product/site (not an encyclopedic reference
link, not a third-party article) — e.g. `@BEBischof` recommending `rip-grep.com`, his own technology-death
index already fully written up on `entities/bryan-bischof.md` — the article substance is NOT new, so rule
7a applies and you do **not** create a concept page. Add a dated recent-activity note to the entity instead.

BUT "no new concept page" ≠ "no raw". If the site is a **JS single-page app** whose static HTML renders only
chrome text (this run's rip-grep scrape returned ~228 chars of tagline/nav), the live primary source the
entity prose describes still deserves a **thin raw file** capturing the current tagline, nav structure, and
meta description — that text is the author's own framing and is what the entity page paraphrases. Save it as
`raw/articles/YYYY-MM-DD_<host>_<slug>.md` with a short context block (who shared it, when, the tweet text).
This is the mirror image of the reference-link rule: a reference work (Wikipedia) is stable and re-fetchable
so don't snapshot it; an account's own SPA product page is mutable and the entity depends on it, so snapshot
even when the scrape is thin. Cite the raw file from both the entity note and `log.md`.

### Concurrency: sibling cron jobs edit the same entity pages

Many cron jobs write `wiki/entities/` concurrently. Expect `patch` to return `_warning: ... was modified by
sibling subagent '<uuid>' but this agent never read it`. It is routine, not an error, and the patch still
applied. Two consequences:
1. **Re-read after patching frontmatter.** A sibling can clobber your `updated:` bump between your read and
   write (hit 2026-11-29: `updated` reverted to an older date after a successful patch on
   `daniel-van-strien.md`). Verify with the batch YAML check below *after* all patches, and re-patch once if
   needed.
2. **Never `git add wiki/` wholesale** — always enumerate your own paths (see Commit & Push Pitfall above).

Post-patch verification one-liner (catches both a clobbered `updated:` and deleted sibling keys):
```bash
for f in wiki/entities/x.md wiki/entities/y.md; do python3 -c "
import yaml; d=yaml.safe_load(open('$f').read().split('---')[1]); print('$f', sorted(d.keys()), d.get('updated'))"; done
```

## Wiki Update Workflow During Scan

When processing new posts for wiki updates:

1. **Check entity page exists** — search by handle substring first (e.g., `dbreunig` → may be `drew-breunig.md`):
   ```bash
   grep -rl 'handle_name' ~/wiki/entities/ 2>/dev/null
   ```
2. **Read existing entity page** before patching — never overwrite rich pages
3. **Scrape linked articles** → save to `wiki/raw/articles/YYYY-MM-DD_domain_slug.md`
4. **Patch entity pages** with new projects, writings, timeline entries
5. **Update related concept pages** if the post references relevant concepts (e.g., GEPA, DSPy)
6. **Update `updated` dates** in frontmatter of all modified pages
7. **Append to `log.md`** and update `index.md` entry description
8. **Commit + push** with descriptive message: `wiki: x-accounts scan — <summary>`

## Unresolved / next-actions section (add when anything failed or is unverified)

Whenever a scrape failed or a claim could not be verified, add a `### ⚠️ 未解決・次回アクション` section between the Wiki 更新内容 table and トレンド観測. It is the part the user actually acts on. Required contents:

- **Failed scrape**: name the URL, list every variant tried, state the most likely cause
  (e.g. 「サイト側のビルド/ルーティング不具合の可能性が高い」), and say what the wiki currently
  rests on instead (RSS lede + tweet text) so nobody mistakes a partial raw file for the
  full article. State that a later run should retry.
- **Unverified claims** on newly created pages: product ownership ambiguity, missing
  license/benchmarks, vendor claims recorded as claims.
- Never bury these in prose inside a discovery section — the point of the section is that a
  human can triage it in ten seconds.

## Commit & Push Pitfall

`git pull --rebase origin main` **fails** in `~/ai-topics` when the working tree has pre-existing unstaged changes (which is common — other cron jobs leave `AGENTS.md`, `config/`, `skills/` dirty): `error: cannot pull with rebase: You have unstaged changes.` Do **not** stash, do **not** commit the unrelated files, and do **not** treat this as a blocker. The pre-commit hook validates index.md + tags on commit, so after `git add` of your wiki files + `git commit`, just run a plain `git push` — it succeeds (fast-forward) even when the rebase attempt failed. Verify with `git log --oneline -1` and the push output line `main -> main`.

Also: stage **only** the files this scan touched (`git add wiki/...` explicitly, never `git add -A`) — the repo routinely carries unrelated in-flight changes from other jobs.

## Example

See the 2026-07-25 scan report for a full worked example with 12 new posts across 6 accounts.

## Inserting a subsection above a page-typical trailing section — anchor on the heading line, not a bullet (2026-12-02)

Scan ingest usually *inserts* a new dated subsection **before** a page's conventional trailing
section (`## Key Quotes`, `## Key Projects`, `## Related Wikilinks`, `## Related Concepts`,
`## Open Questions`, `## Assessment`). The reliable anchor is the bare heading line itself:

```
old_string: "## Key Quotes"
new_string: "### New subsection ...\n\n<body>\n\n## Key Quotes"
```

Five insertions landed cleanly this way on 2026-12-02 (`doug-turnbull.md` before
`## Key Quotes`, `ian-nuttall.md` before `### Keep iOS app launch`, `seo-skill.md` before
`## Related`, `semantic-ids.md` before `## Open Questions`,
`nvdriver-clean-room-reimplementation.md` before `## Assessment`).

Two rules:
1. **Always `grep -nE "^## " <page>` first** and read the section map, so you insert into the
   right region rather than dumping at EOF. Entity pages have 6–12 sections and the trailing
   ones differ per author (`## Related People` vs `## Related Wikilinks` vs `## Related`).
2. **Never anchor on a bullet inside the trailing section** — that's the sankalp-sinha failure
   below, and it fires whenever the anchor you picked sits one line inside the target section.

Related: **fixing a just-inserted block is safe** — `patch` with the full block as `old_string`
replaces it in place (2026-12-02: a malformed tweet URL inside a fresh subsection repaired with
one patch). What to avoid is running the *insert* patch twice; the heading anchor still matches
and you get a duplicated subsection. Before any retry,
`grep -c 'unique-phrase-from-your-new-block' <page>` and expect `1`.

Also worth restating because it causes needless scrubbing: **emoji is fine in wiki bodies**.
The tirith variation-selector ban is on *shell argv* (heredocs, `git commit -m`) only. Write the
emoji operation markers (`✏️`/`🆕`/`📋`) in `log.md` via `patch`; keep only the commit message
ASCII.

## Appending a section to a page whose last section is a link list (sankalp-sinha 2026-11-28)

When adding `## Recent X Activity` to an entity page, do NOT anchor the patch on a single bullet inside a trailing `**Links**`/`## Links`-style bullet list — the fuzzy matcher replaced a `- **Substack**: ...` line with the new activity text mid-list, mangling the link block. Reliable form: anchor on a unique structural marker (the last full heading, or copy the ENTIRE trailing list block verbatim into `old_string` and re-emit it intact plus the new section in `new_string`). After any patch that targets a list region, `read_file` the tail and confirm no list bullet was consumed.

## Idempotency Guard for Python-patch Bulk Edits

When applying multiple entity edits via a `python3` heredoc (frontmatter `updated:`, Log bullets, section insertions), make replacements idempotent — strip the section header first (`s = s.replace('\n## Reception', '')` before re-appending) or check `'marker' not in s` — because sibling cron jobs and re-runs can leave the block partially present, and `str.replace` silently duplicates it. The `patch` tool's "modified by sibling subagent" warning is common in this repo (many concurrent cron jobs touch `wiki/`); re-read the target region with `sed -n` before a follow-up patch rather than trusting the cached copy.
