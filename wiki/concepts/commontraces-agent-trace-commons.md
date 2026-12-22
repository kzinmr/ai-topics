---
title: "Commontraces: CC0 Coding-Agent Trace Commons"
type: concept
created: 2026-12-22
updated: 2026-12-22
tags: [open-weight, agent-training, datasets, agent-tooling, community-project, open-source, ai-research, training-data-commons]
confidence: medium
related:
  - concepts/agent-trace-integrity
  - concepts/open-weight-model-momentum
  - concepts/anthropic-ai-rd-safeguards-pretraining-blocks
  - entities/anthropic
sources:
  - raw/articles/2026-12-22_commontraces_agent-log-commons.md
  - https://commontraces.org/
  - https://news.ycombinator.com/item?id=50996047
---

# Commontraces: CC0 Coding-Agent Trace Commons

**commontraces** (commontraces.org) is a crowdsourced collection of real coding-agent sessions released into the public domain under CC0, launched December 21, 2026 (#1-tier HN story: 795 pts, 237 comments, item 50996047). Its thesis is a data-access asymmetry: **closed labs see enormous volumes of real agent sessions through their own products and mine them for training data; the open-source and open-weight community has almost none** — so commontraces gives "everyone access to that data to accelerate open-source LLM research."

## How it works

- Contributors install a CLI (`curl -fsSL commontraces.org/install.sh | sh`, or `uv tool install commontraces`), select sessions in a TUI, and publish — anonymously if desired (no email required; anonymous contributions store no author identity at all).
- **Local-first privacy**: the upload CLI redacts keys and personal details on the contributor's device before anything is uploaded. The author (HN handle `MonLiH`) says the cleaning pipeline trains a **CPU-run redaction model in addition to rule-based filtering**, and users can flag sessions that should never be uploaded from inside their coding agent.
- Works across harnesses — the site's contribution prompt is explicitly written to be pasted into "Claude Code, Codex, Pi, or any other" agent, with the agent suggesting which sessions to share and waiting for approval before cleaning or uploading.
- The project is itself fully open-source.

## The RL-environment thesis (author's own framing)

The most technically substantive claim came from the author in-thread: the value is **not** SFT distillation of model behaviour. "The current state of open RL environments is incredibly bad, in terms of quality, complexity and realism. The main value of real traces is using them as **seeds to create difficult and realistic RL environments**, not distilling the model behaviour in SFT!" (`MonLiH`). This reframes agent logs from "training data" to "environment scaffolding" — a position the thread largely accepted (`docheinestages`: multi-step tool-call + user-interaction traces are useful even if reasoning must be re-synthesized).

## Community objections

- **Secret-stripping sufficiency** (top comment, `matt3210`): crowdsourced redaction will leak; "there should be tools to remove secrets though." Follow-ups worry about credentials that don't look like keys (`octaviang`) and about irreversible depersonalization / re-identification (`RomanKornev` — the deblurring lesson: cover with big rectangles, not blur).
- **Confidentiality gap** (`docsinc`): a volunteer commons can never contain traces from real companies with proprietary context — precisely the traces that carry the most signal; the ask should be open *organizations*, not just individuals.
- **Data-poisoning skepticism vs. empiricism** (`woctordho`): errors are sparse in large corpora regardless of poisoning attempts — "garbage in, signal out."
- **Churn-of-gratitude**: contributors who upload close to switching providers entirely; `atemerev` joked to "be ready that Anthropic will ban you at some point."
- `mmulqueen` / `metalspot` proposed the natural extension: couple traces to **git hashes** (one agent session per commit) so traces ship with verified outcomes — `metalspot` has run this privately for a year and warns the leak risk makes an integrated sandboxed tool necessary.

## Context

The launch lands in the middle of the December 2026 Anthropic trust collapse: two days earlier Anthropic announced its next Opus will block outside LLM-pretraining research ([[concepts/anthropic-ai-rd-safeguards-pretraining-blocks]]), and the week's top HN stories are cancellation posts and provider exodus threads. Commontraces reads as the community's mirror-image policy answer: if closed labs wall off the data flywheel, the commons builds its own. The `scientific-freedom` framing of the pretraining-block debate ("learning how tokenization works is one of the first steps towards understanding LLMs") applies directly: this is infrastructure for *doing* open LLM research, not just debating it.

## Related

- [[concepts/agent-trace-integrity]] — traces as a security-relevant artifact (tamper/self-deletion findings); commons ingestion assumes faithful traces
- [[concepts/anthropic-ai-rd-safeguards-pretraining-blocks]] — the closed-lab data-flywheel move this project counterposes
- [[entities/anthropic]] — December 2026 usage-limit/pretraining-block backlash context
- [[concepts/coding-agents/coding-agents]] — traces originate from Claude Code / Codex / Pi sessions

## Sources

- https://commontraces.org/ (raw: [[raw/articles/2026-12-22_commontraces_agent-log-commons.md]])
- HN discussion: https://news.ycombinator.com/item?id=50996047 (795 pts, 237 c, Dec 21 2026)
