# `search_files` cannot see hidden dot-directories — use terminal `find`

Discovered 2026-12-26 during blog-triage: `search_files(pattern="maskray", target="files",
path=.../wiki/entities)` returned nothing, while `find entities -maxdepth 1 -iname "*maskray*"`
and a content grep both confirmed the page genuinely did not exist. The tool's file-discovery
layer skips directories whose name begins with `.` (and other VCS-ignored paths), so anything
under `~/ai-topics/.githooks/`, `.hermes/`, `.agents/`, or any dot-dir is invisible to it —
in BOTH `target='content'` and `target='files'` modes.

## Practical rules for wiki triage

1. **Never conclude "page absent" from `search_files` alone.** It already has two known false
   negative modes (this one, and stub/<30-line pages returning 0 matches). Always corroborate
   with a terminal glob before making a greenfield `take` decision:

   ```bash
   # true filename glob (not regex-on-content)
   find ~/ai-topics/wiki/entities -maxdepth 1 -iname "*keyword*"
   # content grep that also catches display-name slugs (entities/cats-with-power-tools.md
   # for blog.pixelmelt.dev) — find -name misses these
   grep -ril "keyword" ~/ai-topics/wiki/entities/
   # line count distinguishes stub (take signal) from absent
   grep -c "" ~/ai-topics/wiki/entities/<slug>.md
   ```

2. **`target='files'` is regex-on-file-CONTENT, not a filename glob.** `"*warp*"` fails with
   `repetition operator missing expression`. Pass a plain keyword. This is why a heavily-scraped
   author can appear to have "no entity page" — the page lives under a stylized display-name slug.

3. **Authoritative location for `.githooks/` validators**: pre-commit tag validator is at
   `~/ai-topics/.githooks/pre-commit-tag-validator.py`, NOT `scripts/`. `search_files` will never
   find it; use `read_file`/`grep` on the explicit path. Same applies to `.agents/`, `.github/`,
   and any cron data dir under `~/.hermes/`.

4. **Corollary for "does this entity exist?" checks** (the step that gates take-vs-skip): the
   correct triple is (a) `find -iname` on the filename, (b) content grep for the person/org name,
   (c) `ls -lt entities/ | head -20` for very recent additions. `search_files` alone is only
   sufficient to prove PRESENCE, never absence.
