---
title: "CrowdGPT (collaboratively-trained volunteer-compute AI)"
created: 2026-12-01
updated: 2026-12-02
type: concept
tags:
  - distributed-training
  - open-source
  - community-project
  - volunteer-computing
  - model-training
confidence: medium
sources:
  - raw/articles/2026-11-30_crowdgpt-collaboratively-trained-ai.md
  - https://news.ycombinator.com/item?id=50705136
related:
  - "[[concepts/training-infra/distributed-training]]"
  - "[[concepts/open-source-ai]]"
---

# CrowdGPT

**CrowdGPT** (HN 491 pts, item 50705136) is a "community-driven AI lab" that pitches itself as *"the world's first $0, datacenterless, 100% open AI"*. Rather than a single company running thousands of A100s behind closed doors, CrowdGPT recruits the idle GPUs on millions of consumer gaming PCs to train **one shared open model**, deliberately skipping both the frontier AI race and new datacenter construction. It is a direct descendant of the distributed volunteer-computing tradition (BOINC / Folding@home / SETI@home) applied to LLM pretraining, and the first widely-noticed attempt at "AI owned by everyone".

## How it works

- **Client**: a desktop app (Windows/Linux/macOS) plus a headless terminal client. Supports CUDA, ROCm, MPS, XPU, and CPU. You can stop at any time.
- **Data**: each GPU trains on **10 MB data chunks streamed from the public CrowdGPT dataset on HuggingFace** (inspectable/contributable). The project states no personal files, browser history, or local data are ever accessed or transmitted.
- **Trust model**: the client is "a single, human-readable Python file that anyone can audit and modify" (the project's own advice: *read the source before you run it*). The server validates every uploaded update for size, NaN values, and norm bounds, then **cross-validates it by peers**; repeat offenders are banned.
- **Scope**: currently a **1B-parameter transformer**, explicitly described by a maintainer (`Vxtzq`) as an "almost toy-level architecture to see if it actually learns" — not a frontier model.
- Model weights are downloadable, 100% free and open on HuggingFace; the site tracks live epoch, active GPUs, tokens processed, held-out loss, and a contributor world map.

## Positioning and claims

The site makes four selling points — community ownership, privacy-first, "more ecological", and transparency. The ecological claim ("trains on consumer GPUs already powered on, no new datacenters, no additional hardware manufacturing") is the most argued-over.

## HN reception (item 50705136)

Support and skepticism were both sharp:

- **Training@Home framing / safety worry** (`dogma1138`): "Training@Home… if I was a super-intelligence AI agent which escaped, this is exactly the kind of project I would create to ensure my continued existence." Maintainer `Vxtzq` pushed back that CrowdGPT is nowhere near that capability — it's a 1B transformer.
- **Ecological claim contested** (`viraptor`): power scales with work actually done, and concentrating training on dedicated devices saves power versus distributing it (ignoring coordination/network overhead); the page should not overclaim. Counter (`lukeify`): energy *source* dominates — a NZ GPU runs on ~95% clean energy vs ~100% natural gas at many new AI datacenters; `Vxtzq` added the embodied-carbon / rare-earth argument (no new GPUs manufactured) as the stronger ecological case.
- **Poisoning** (`viraptor`): the writeup protects the *server* from bad input but doesn't clearly address a node replacing its training batch with adversarial/SEO-poisoned data. `Vxtzq`: cross-checks between clients make training on different-than-asked data "almost impossible."
- **Governance gap** (`mentalgear`): needs a solid academic team/foundation behind it, which it seemingly lacks.

## Assessment

Genuinely novel as a *distribution-of-ownership* experiment more than as an architecture. The open questions the wiki should track: (1) does a 1B model trained this way actually learn usefully; (2) is the peer cross-validation robust to poisoning at scale; (3) who governs the dataset and the roadmap once the community is large. It sits at the intersection of [[concepts/open-source-ai]] ideals and [[concepts/training-infra/distributed-training]].

## Related collective/open efforts (Dec 2026)

CrowdgPT's collaboratively-trained premise sits alongside two Dec-2026 open-model stories: Amazon **Ergo** ([[concepts/amazon-ergo]]), a hyperscaler open-weights release, and the **weights-as-code** project ([[concepts/weights-as-code]]) where an LLM authored initial weights. Together they sketch 2026's expanding 'open model production' spectrum from volunteer collectives to hyperscalers to LLM-written weights.
## Related

- [[concepts/open-source-ai]] — the ownership/transparency ideology CrowdGPT embodies.
- [[concepts/training-infra/distributed-training]] — the technical substrate (here re-imagined as volunteer compute rather than a datacenter).

## Sources

- `raw/articles/2026-11-30_crowdgpt-collaboratively-trained-ai.md`
- HN discussion: https://news.ycombinator.com/item?id=50705136
