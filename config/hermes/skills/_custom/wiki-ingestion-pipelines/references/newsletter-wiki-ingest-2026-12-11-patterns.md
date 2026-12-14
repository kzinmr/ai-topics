# Ingest-Side Patterns — 2026-12-11 (doubleAI JS-rendered rescue; web_extract absent; parse false-alarm)

Run: `newsletter-wiki-ingest` checkpoint `20261211T101030Z` (Superintel+ / Anthropic misalignment + True Positive Weekly #188). Two takes (`concepts/pretraining-data-misalignment`, `concepts/mechanistic-intervention`), 3 enrichments, 6 references.

## 1. JS-rendered take bodies ARE rescuable when the HTML contains prose — refine the "SPA = not rescuable" rule

The blog-triage counter-example (`blog-triage-2026-08-15-patterns.md`) says JS-rendered SPA blogs (e.g. builders.ramp.com) are NOT rescuable — "~5KB nav chrome, no `<article>` body". That rule assumes a thin HTML shell. **The discriminator is the HTML byte size, not the framework.** A JS-rendered marketing/research site can embed the full body in its HTML (SSR/flight-data) at 1.7 MB even though standard `<article>`/`<p>` extraction returns a single paragraph.

doubleAI `https://www.doubleai.com/research/can-llms-redesign-themselves-as-they-train` returned **1,779,414 bytes** but the normal `<article>` + `<p>` extraction (the `newsletter-take-body-fetch-pattern.md` script) yielded **1 paragraph**. Recovery that worked:

```python
h2 = re.sub(r'(?is)<script.*?</script>', ' ', h)
h2 = re.sub(r'(?is)<style.*?</style>', ' ', h2)
h2 = re.sub(r'(?is)<iframe.*?</iframe>', ' ', h2)   # embedded srcdoc widgets
h2 = re.sub(r'data:image/[^"\s]+', ' ', h2)          # inline base64 figures
txt = html.unescape(re.sub(r'(?s)<[^>]+>', '\n', h2))
lines = [l.strip() for l in txt.split('\n')]
out = [l for l in lines if len(l) >= 60 and l.count(' ') >= 8
       and not any(b in l for b in ('var(', 'px', 'function', '{', ';'))]
# de-dup, print — yielded 139 clean prose paragraphs
```

The two filters that matter: (a) **length + word-count floor** (drops nav/footer/UI chrome), (b) **CSS/JS token blocklist** (`var(`, `px`, `{`, `;`, `function` — the JS/CSS payload that survived stripping, incl. embedded `iframe srcdoc` figure widgets). Strip `<script>/<style>/<iframe>` and inline `data:image/...` base64 FIRST to shrink the giant base64 blobs before tag-strip.

**Decision rule**: on a take whose normal extraction returns ≤3 paragraphs, FIRST check `len(html)` — if >~200KB the body is in there, run the prose-window fallback. Only conclude "not rescuable" when the HTML is a genuine thin shell (<~20KB chrome) with the body fetched by an XHR, and the RSS has no `<content:encoded>`. Confirmed both directions: doubleAI (1.78 MB → 139 paras) vs a thin JS shell (title+description only → reference, never take).

## 2. `web_extract` may be absent from the profile — curl/terminal is the fallback, NOT a blocker

The tool list for this profile had **no `web_extract`** (only delegate_task, execute_code, memory, patch, process, read_file, search_files, session_search, skill_*, terminal, todo, vision_analyze, write_file). Do not treat its absence as a missing-binary env failure to report — it simply isn't provisioned here. The `newsletter-take-body-fetch-pattern.md` curl/BS4 chain is the primary body path in that case. Batch-fetching all take URLs in ONE `write_file`→`terminal python3` script (both URLs in a `urls` list) is the efficient shape.

## 3. Pre-run `ok:false` parse alarm — read the checkpoint, never rebuild

Pre-run reported `{"ok": false, "error": "failed to parse JSON response from newsletter-triage output", "output_path": ".../2026-12-11_10-46-47.md"}`. But `${HERMES_HOME}/cron/data/newsletter/triage_latest.json` was **valid and fresh** (`triage_timestamp 2026-12-11T10:35Z`, matching `checkpoint_run_id 20261211T101030Z`). Confirms `references/ingest-pre-run-parse-false-alarm.md`: the first action on ANY parse failure is to read `triage_latest.json` directly — usually valid even when the markdown wrapper / pre-run parser is not. Consume it; do NOT rebuild. Rebuild is only for a genuine triage-never-ran 503 crash with a stale checkpoint (`newsletter-wiki-ingest-2026-12-10-triage-503-rebuild.md`).

## 4. Redirect-stub wikilink gotcha (mechanistic-interpretability → interpretability)

`concepts/mechanistic-interpretability.md` is a **redirect stub** (`status: redirect`, `redirect: concepts/interpretability`). New pages that `[[ ]]` it create a soft-broken link. Before wikilinking a concept you suspect may be a redirect, read its frontmatter; if it has `redirect:` or `status: redirect`, link the canonical target (`[[concepts/interpretability]]`). `grep -rl "^redirect:" wiki/concepts/` enumerates the redirect stubs. The pre-commit hooks do NOT catch dangling/redirect wikilinks (known gap — `newsletter-wiki-ingest-2026-11-25`), so this is a manual check.
