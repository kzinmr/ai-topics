---
title: "TensorFlow enters maintenance mode (2.22 release, Dec 2026)"
created: 2026-12-12
updated: 2026-12-12
type: event
tags: [framework, jax, pytorch, announcement, google, deep-learning, ai-infrastructure, ml-engineering]
sources:
  - raw/articles/2026-12-09_google-developers_tensorflow-2.22-maintenance-mode.md
  - https://developers.googleblog.com/whats-new-in-tensorflow-222/
confidence: high
---

# TensorFlow enters maintenance mode (2.22 release, Dec 2026)

On **December 9, 2026** Google shipped **TensorFlow 2.22** and, in the same release note, committed TensorFlow and *all future releases* to a **maintenance posture**: resources focused *"exclusively towards fixing critical bugs and updating dependencies."* The blog does not use the literal phrase "maintenance mode," but the framing — security/critical-bug fixes, dependency bumps, acceptance of community critical-bug patches, and an explicit recommendation to use **other frameworks for new Generative-AI work** — is a maintenance-mode declaration. This marks the formal end of TensorFlow as Google's forward-looking research framework.

## The release itself (TensorFlow 2.22)

- Python 3.14 support
- NVIDIA `tensorflow-cuda13` packages
- cuDNN 9.10 / 9.12 upgrades
- Intel oneDNN v3.14.1 upgrade

## The maintenance statement

> "For this and future releases, we will continue to focus our resources **exclusively towards fixing critical bugs and updating dependencies**."

Stated scope:
1. **Security & bug fixes** — rapid response to vulnerabilities/critical bugs, minor/patch releases as required.
2. **Dependency updates** — minor versions to track new Python releases etc.
3. **Community contributions** — review/accept **critical bug fixes** from open source.

No new-feature commitment anywhere in the post.

## Where Google points new work

While TensorFlow "continues to provide stability for production," for **new Generative-AI work** Google now recommends:
- **Keras 3** (framework-agnostic — runs on JAX/PyTorch/TF backends)
- **JAX** (Google's research-first array framework)
- **TorchTPU** — Google's own native **PyTorch-on-TPU** backend ([[concepts/torchtpu]]), open-sourced October 2026 as part of Google's PyTorch-first-TPU strategy

For **on-device ML**: migrate from **TensorFlow Lite → LiteRT**.

## Why it's notable

- **Framework succession.** TensorFlow was the dominant open-source DL framework (2016–~2020) before PyTorch won the research community. This release note codifies the transition: TensorFlow becomes a *stability/maintenance* layer while Google's new-framework investment concentrates on JAX + Keras 3 + TorchTPU.
- **The TorchTPU tell.** It is a strong signal that Google recommends its *own* TF users toward **PyTorch** (via TorchTPU) for new TPU-based GenAI work — the TPU, historically a JAX/XLA stronghold, is now sold as a first-class PyTorch device. This dovetails with the "PyTorch as reference language" thesis ([[concepts/pytorch-reference-language]]) and the broader PyTorch-as-default ecosystem consolidation.
- **Keras decoupling.** Pointing to Keras 3 (which no longer requires TensorFlow) further severs the Keras↔TF coupling that defined the original TensorFlow story.

## Caveats

- The phrase "maintenance mode" is the wiki's characterization of Google's "exclusively … critical bugs and dependencies" language, not a verbatim Google label. The factual maintenance commitments and the recommended-alternatives list are verbatim from the post.
- HN coverage was minimal (2 points) — the announcement's signal is the posture change, not the release contents.

## Related

- [[concepts/torchtpu]] — the PyTorch-on-TPU backend Google now recommends for new TPU work
- [[concepts/pytorch-reference-language]] — PyTorch consolidating as the ML reference language/lingua franca
- [[entities/google]] / [[entities/hugging-face]] — ecosystem actors in the framework landscape
