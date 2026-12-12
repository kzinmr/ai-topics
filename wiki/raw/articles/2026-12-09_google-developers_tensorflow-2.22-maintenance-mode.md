---
source_url: https://developers.googleblog.com/whats-new-in-tensorflow-222/
title: "What's new in TensorFlow 2.22"
author: Rodney Witcher (Product Solutions Engineer, Google)
date: 2026-12-09
type: announcement
ingested: 2026-12-12
hn: https://news.ycombinator.com/item?id=50853277 (2p, 2026-12-11)
---

# What's new in TensorFlow 2.22

Google Developers Blog, Dec 9 2026, by Rodney Witcher (Product Solutions Engineer). Posted in: Cloud, Announcements, TensorFlow Lite, TensorFlow Core, JAX, Keras, TorchTPU.

## Release contents

TensorFlow 2.22 released. Highlights:
- **Python 3.14 support**
- **NVIDIA `tensorflow-cuda13` packages**
- **cuDNN 9.10 / 9.12** upgrades
- **Intel oneDNN v3.14.1** upgrade

Full change list in the GitHub release notes.

## The maintenance-mode declaration

> "For this and future releases, we will continue to focus our resources **exclusively towards fixing critical bugs and updating dependencies**."

The stated scope going forward:

- **Security and bug fixes**: increased effort to quickly address security vulnerabilities and critical bugs, releasing minor and patch versions as required.
- **Dependency updates**: minor versions released as required to support dependency updates, including new Python releases.
- **Community contributions**: continue to review and accept **critical bug fixes** from the open-source community.

No mention of new feature development. This is effectively an entry into **maintenance mode** (the blog does not use the literal phrase "maintenance mode," but the "exclusively towards fixing critical bugs and updating dependencies" framing, repeated for "this and future releases," is the operative statement).

## What Google now recommends for new work

While TensorFlow "continues to provide stability for production," Google recommends for **new work in Generative AI**:
- **Keras 3**
- **JAX**
- **TorchTPU**

And for **on-device ML**: move from **TensorFlow Lite → LiteRT** (upgraded capabilities for emerging on-device workloads).

## Context

- The migration target list notably includes **TorchTPU** — Google pointing users toward PyTorch-on-TPU for new GenAI work, alongside JAX and Keras 3 (which is framework-agnostic and runs on JAX/PyTorch/TF backends).
- TensorFlow was the dominant open-source DL framework (2016–~2020) before PyTorch's research-community ascendancy; this release note codifies its transition to a maintenance/stability posture while Google concentrates new-framework investment on JAX, Keras 3, and TorchTPU.
- HN coverage minimal (2 points, 2026-12-11) — the story's real signal was the maintenance-mode framing rather than the release itself.
