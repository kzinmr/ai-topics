# Verify External Citations BEFORE Creating a Page (validated 2026-12-13)

Any pipeline (dreaming-wiki-ingest, blog/newsletter-wiki-ingest, trending-topics, active-crawl) that creates a wiki page from a triage `take` is a fabrication risk when the triage carried an **external identifier** (arXiv ID, GitHub repo, HN `item?id=`, DOI, benchmark name, paper title) that it never actually opened. Triage engines invent plausible names + IDs; the pre-commit hooks (index validator + SCHEMA tag validator) do **NOT** check whether a `sources:` URL is real or whether the body matches it. A fabricated page therefore commits clean and becomes permanent wiki knowledge.

This is the mirror of "sources listed ≠ content captured" — here YOU would be authoring the stale source reference.

## Mandatory gate (one cheap probe per external ID)

Fetch the identifier and confirm the returned title matches the claimed topic. Cron-safe: write the parser to `/tmp/` or use a `python3 - << 'PYEOF'` heredoc — never `curl ... | python3 -c` (blocked by `tirith:pipe_to_interpreter`).

| Identifier | Probe |
|---|---|
| arXiv | `curl -s -o /tmp/x.html -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36" https://arxiv.org/abs/<ID>` then regex `<title>`, `name="citation_title"`, `citation_author`, `citation_date`, `citation_abstract` |
| GitHub | `curl -s https://api.github.com/repos/<owner>/<repo>` → check `full_name` / `description` |
| HN story | `curl -s https://hn.algolia.com/api/v0/items/<id>` → check `title` |
| Substack post | curl the custom-domain `/p/<slug>` (Chrome UA) → compare `og:title` to the triage title |

Title mismatch = the identifier is wrong. Do NOT guess a replacement ID.

arXiv heredoc parser:
```python
import re
h = open('/tmp/x.html', encoding='utf-8', errors='replace').read()
for pat in (r'<title>(.*?)</title>', r'name="citation_title" content="(.*?)"'):
    m = re.search(pat, h, re.S)
    print(pat[:20], '->', re.sub(r'<[^>]+>','',m.group(1)).strip()[:300] if m else None)
print('AUTHORS:', re.findall(r'name="citation_author" content="(.*?)"', h)[:10])
```

## Decision ladder (never manufacture content to justify the run)
1. **Verify-and-create** — ID resolves to the claimed work → cite verbatim, quote only what you read.
2. **Re-find the real source** — topic genuine but ID wrong → web-search on the claimed title, then write from the verified source.
3. **Gap-only stub, `confidence: low`** — only the topic confirmable, body unreachable → build the page around the *gap it names*, add a prominent `> Sourcing caveat:` block stating the body was not read, and list explicit open questions. Never present reconstructed design details as if read.
4. **Delete / skip** — nothing substantiates it → remove the draft, record the gap in `log.md` + report as a follow-up candidate. Legitimate outcome, like a zero-take saturation pass.

## Worked example (2026-12-13, dreaming)
Stale triage take claimed "Cosyne: reproducible full-volume benchmark for agentic code review" citing `arxiv.org/abs/2612.08251`. A full concept page with a design table + landscape comparison was drafted from the title alone. Pre-commit probe returned:
```
TITLE: [2612.08251] Off-Policy Hindsight Distillation
AUTHORS: ['Harne','Pandya','Nambi']  DATE: 2026/12/04
ABS: Reinforcement learning with outcome rewards, as in GRPO ... MOPHD improves ...
```
Unrelated RL paper → invented name and details. Draft page deleted; real gap already covered in `concepts/code-review-bottleneck.md`.

## Related sibling rules
- Stale-triage `candidate_wiki_path` values are also untrustworthy — `find wiki -name "*<slug>*"` before enriching (never trust a name-guessed page path).
- HN `item?id=` must be copied from the scan's own output line, never reused from a different story in the same batch (see `daily-rss-triage` pitfall #17).
- Report page-citations ("✅ 済み" column): `find wiki/concepts entities -iname '*<kw>*'` before citing a path; git-log titles and HN headlines are NOT page names.
