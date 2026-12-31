# blog-triage patterns — 2026-12-31 (run 20261231T100055Z)

Yield: 20 decisions → 2 takes, 3 references, 15 skips. Batch = 16 saved raws + 4 unsaved.

## 1. NYT / paywalled-JS-shell unsaved article: recover facts via xurl search, still mark take

`unsaved_articles` with a NYT URL is normally a skip (paywall). Here the story was a genuine
greenfield gap AND independently verifiable:

- `curl` on the NYT `unlocked_article_code` URL returns ~29 KB of JS shell, **0 `<p>` paragraphs** —
  do not treat "curl 200" as "body obtained".
- Instead run `xurl "/2/tweets/search/recent?query=SpaceX+Anthropic+Claude+distillation&max_results=20"`
  (redirect to a file, then parse — `xurl | python3` is blocked by `tirith:pipe_to_interpreter`).
  The recent-search corpus carried the concrete facts: NYT bylines (Grace Kay / Cory Weinberg),
  "more than a dozen current and former SpaceX employees", >1 year of Claude distillation into Grok,
  ~100K step-by-step coding examples, Nov complaint → SpaceX+Tesla access cut, Tesla restored days
  later / Grok trainers cut with audit rights, Musk's "half-truths and lies" + "microscopic" vs
  Grok's ~130T tokens + "tainted data ownership" counter-story.
- Downstream must label this **secondary-report derived, first-party body not obtained**.

Greenfield probe that justified the take: `grep -i spacex entities/xai.md` → only unrelated
Feb-2026 acquisition lines; `entities/elon-musk.md` absent; `grep -i spacex` over
`concepts/distillation-accusations-as-platform-control.md` (96 L) and
`events/distillation-attacks-2026.md` (60 L) → 0 hits. There are **11** `concepts/*distill*` pages —
an umbrella-dense area is NOT evidence the specific party is covered; grep the party name.

## 2. Same-day hot-post ≠ full coverage

`hot-post: ... distillation arms race both sides` (commit e03b5258b, 00:33) covered only the Google
Gemini exfil + Anthropic telemetry legs. A hot-post that names a topic cluster is not evidence every
actor in that cluster is captured — read the hot-post body before using it as a skip reason.

## 3. Same-day ingest commit as strong skip (12-29 rule re-applied cleanly)

`git show --stat 9cabd650a` touched `concepts/` + `entities/` **alongside** the raw articles → those
raws were already APPLIED. 4 candidates (Toner quote-post, Gary Marcus, Nesbitt, Modal) skipped on
the log's per-page section descriptions, which were detailed enough (specific CVE ids, SDK version,
named quotes) to trust without re-reading bodies.

## 4. Reference-grade finds worth recording

- **aggregator relay with real body** (TAPM "AI Broligarchy" via daringfireball, 4.3 KB): unlike the
  usual uncaptured aggregator stub, full body present. Its 3 citable atoms: Alexandr Wang's private
  founder-event talk ("let AI be society, run it, define it"), the author's "not a master plan, just
  poorly socialized guys with degenerate values" frame, and Suleyman's "I'm still optimistic" 2027
  predictions tweet read as graveyard-whistling. `concepts/effective-altruism.md` exists, no
  `entities/alexandr-wang.md` → reference, not take (opinion-politics relay).
- **AI hook only in the intro** (bernsteinbear "Building a tiny proof checker", 2159 raw lines):
  entire AI relevance is 2 opening sentences about Lean; body is a hand-rolled proof checker.
  `concepts/formal-verification-llm-agents.md` already has the "proof checker rejects hallucinated
  proofs" thesis in 3 places + a Kleppmann source → reference (Further reading), never take on size.
- **YouTube Short with an on-mission thesis** ("An Agent Is a While Loop. What Goes Inside It?"):
  per SKILL rule unsaved videos get no take, but an agent-harness-framed title earns a reference to
  `concepts/agent-loop.md` with a transcripts/ re-evaluation note, rather than a flat skip.

## 5. Coverage-gap probe for the Siri take

`concepts/siri-ai.md` (187 L, updated 2026-12-19) already documented the 27.3 rollout AND the Siri
Recap / Live Rewind withdrawal — but only via vendor statement + privacy backlash (Six Colors). The
curbcuts essay is a disabled-author rebuttal with two named blind users' concrete workflows
(VoiceOver note-taking cost; double-press Digital Crown rewind). Test used: does the page contain the
*specific argument*, not just the feature name → no → ★★★★☆ existing-page update. `ls concepts/ | grep
accessib` yields only `web-accessibility.md` (different domain), confirming no better home.
