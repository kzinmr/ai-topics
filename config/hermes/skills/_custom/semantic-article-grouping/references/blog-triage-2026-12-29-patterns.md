# blog-triage patterns — 2026-12-29 (run 20261229T100028Z)

Batch: 13 candidates + 7 `unsaved_articles`. Yield **2 takes / 1 reference / 17 skips**.
Sources: OpenAI Developers Blog (Cookbook) ×7, garymarcus, daringfireball, shkspr.mobi, susam.net, dfarq.homeip.net, LWN ×2.

## 1. Ingest commit is a PRE-APPLIED triage — read `git show --stat` FIRST (biggest time-saver)

This run's morning blog-ingest commit `f520cb511` ("wiki: blog-ingest 2026-12-29 — gpt-oss cookbook guides, codex prompting refresh, anthropic shadow-company audit, openssh 10.7 pqc") had **already edited 5 Layer-2 pages** that carried content from the same raws the checkpoint handed me. Every one of the 5 became a `skip`.

So the very first cross-pipeline check for a blog batch should be:

```bash
cd ~/ai-topics && git log --since="$(date +%Y-%m-%d) 00:00" --pretty="%h %s"
git show --stat <that-ingest-commit> | head -40
```

The commit **message enumerates the topics** and the **stat lists exactly which `concepts/`/`entities/` pages were touched alongside which `raw/articles/*--<hash>.md` files were saved in the same commit**. A raw appearing in the same commit as an edited page is a very strong skip candidate — the ingest step saved the raw AND enriched the page atomically. Then still verify per §"sources listed ≠ content captured" (this run that verification is what flipped gpt-oss fine-tuning back to a take — see §2).

Note the asymmetry that makes this worth stating explicitly: a same-day `wiki: blog-ingest ... N raw articles` commit that touches **only** `raw/` is raw SAVING only, never triage (see SKILL.md step 0 on `checkpoint_run_id`). But a same-day ingest commit that touches `concepts/`/`entities/` **is** prior application. Distinguish by the stat's directory split, not by the commit subject.

## 2. `sources:` hash + single-line body bullet = false-positive coverage (take signal again)

`entities/gpt-oss.md` listed all three cookbook raw hashes (`ff03cd13`, `95277d6a`, `d01947d1`) in its YAML `sources:` and even had a tidy bulleted section "Official Verification & Deployment Guides (Cookbook)". Looked fully covered.

Reading the bullets exposed three very different depths:
- "Verifying implementations" — a ~200-word substantive paragraph (harmony remap failures, CoT-inside-tool-calls, MXFP4 MoE weights, PyTorch/Triton/vLLM baselines, Responses API `reasoning_text`) → **skip**
- "Running locally with Ollama" — one sentence → 4.6 KB raw, but nothing beyond that sentence in the body either → **skip**
- "Fine-tuning with Hugging Face Transformers — supervised fine-tuning recipe for the open-weight variants." — **one line**, while the raw actually contains the reasoning-language/multilingual framing, the system-message `reasoning language` instruction, TRL + multilingual dataset, and HF authors Beeching/Gallouédec/Tunstall → **take (enrichment)**

Lesson: when a page has a bulleted list over a set of sibling sources, **grade each bullet's depth individually**. Uniform bullet length is the tell that someone transcribed titles rather than bodies. Do not let two deep siblings vouch for a thin third.

## 3. Greenfield probe for official-doc cookbook guides: grep the ENDPOINT/OPERATION name, not the product name

A new OpenAI Cookbook guide ("Monitor project usage and costs with the Admin API") was a greenfield take even though `entities/openai.md`, `concepts/openai/agents-api.md`, `decisions-api.md`, `realtime-api.md` etc. all exist. Grepping the product name (`openai`, `api`) returns hundreds of hits and is useless. The probe that worked:

```bash
grep -ril "completions usage\|completions_usage\|usage and costs" wiki/ --include=*.md | grep -v raw/
```

→ 0 hits ⇒ greenfield. For a doc/cookbook article, extract the **concrete API endpoint / operation / CLI verb the article is about** (`completions usage`, `Admin API`, `apply_patch`, `insert_button`) and grep that; a family page existing under the same umbrella proves nothing (SKILL.md's "page exists for the umbrella ≠ page covers the article's specific content", operationalised for OpenAI-dev-doc guides).

## 4. `--keep-reference` archive output looked like a nested docker-home path — it is a symlink, leave it

`archive_triage.py blog --keep-reference` printed
`"archive_path": "/opt/data/.hermes/home/ai-topics/wiki/raw/archived/triage/blog/2026-12-29_20261229T100028Z.json"`,
which matches the known `/opt/data/home/` docker-container-home trap. `readlink -f` resolved it to the canonical `/opt/data/ai-topics/wiki/...`. **Do not move or re-save** (already covered by the Aug 2026 counter-case in SKILL.md — this is a third confirmation, this time for the blog pipeline).

## 5. Sibling dirty tree during archive commit

After archiving, `git status --short -- wiki/` showed unrelated changes from sibling jobs running in the same window: ` M wiki/entities/you-jiacheng.md` and two untracked `wiki/raw/newsletters/...` files. Correct behaviour: targeted `git add` of **only** the two archive paths (dated file + `archive_index.json`), commit, push. Never `git add wiki/`.

## 6. Builder ran first try (no CJK pitfalls)

`write_file` → `/tmp/blog_triage_<runid>.py` → `python3 -c "import ast; ast.parse(...)"` gate → execute. 20 decisions, `body_excerpt` + `reason_ja` complete, saved in one pass. Ratings built with `"*" * stars` (ASCII asterisks, never `★`), English quotes inside Japanese literals written as **bare text with no ASCII double quotes**, `None` (never `null`), `stars=1` for skips (never `None`), dedup by `item_id` (never by URL).

## 7. unsaved_articles disposition (7 items, all skip)

YouTube apology video, johndcook annual top-10 (source already non-AI-skipped in prior dreaming log), NYT Cuba military live blog, Daring Fireball `[Sponsor]` link, LWN `[$]` paywalled kernel piece, plus two OpenAI reasoning-docs **section anchors** (`#controlling-costs`, `#advice-on-prompting`). The anchors are the only borderline ones — public docs, AI-relevant — but with no extractable body they cannot satisfy BODY-READING MANDATE. Recorded in `reason_ja` as "candidate source addition for existing page / active-crawl note", decision stayed `skip`, no forced take.
