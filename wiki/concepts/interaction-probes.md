---
title: "Interaction Probes: Open Activation Classifiers from Model Creators"
created: 2026-12-15
updated: 2026-12-15
type: concept
tags: [monitorability, ai-safety, interpretability, ai-security, model-integrity]
confidence: medium
related:
  - "[[concepts/monitorability-metrics]]"
  - "[[concepts/interpretability]]"
  - "[[concepts/cyber-frontier-models]]"
  - "[[entities/anthropic]]"
sources:
  - raw/articles/2026-12-14_interconnects_latest-open-artifacts-26--deepseek-v4.1-flash-1214.md
  - raw/articles/2026-11-27_malspark_gguf-hidden-malware-huggingface.md
  - raw/articles/2026-11-25_michaelharley_llm-agents-work-for-parent-companies.md
---

# Interaction Probes: Open Activation Classifiers from Model Creators

> Stub: short concept distilled from Interconnects' open-artifacts roundup; expand as more open probes appear.

**Reflection's Iris-Cyber-Probe** ([HF](https://huggingface.co/reflection/Iris-Cyber-Probe), Dec 14, 2026) is a **small classifier over a model's internal activations that detects offensive-cyber activations** for Reflection's Beam 1.0 model. Two facts make it notable beyond one model:

- Safety artifacts are **infrequent** in open-ecosystem releases, despite many AI-safety organizations depending on open models to do their work.
- It is **the first probe released by the model creator itself** — open-source probes have existed before (e.g., Anthropic's published classifier line), but not shipped first-party by a lab for its own model.

Why it matters: activation probes are a deployment-side monitorability instrument (an external, cheap detector of dangerous capability states) distinct from CoT monitoring — see [[concepts/monitorability-metrics]] for the metric layer and [[concepts/interpretability]] for the research lineage. A model-creator-released probe also sets a **release-hygiene precedent**: if labs publish probes with weights, third-party deployers of open checkpoints inherit some of the safety instrumentation the lab had internally. Cyber-domain activation detection connects to capability-withholding debates around releases like Kimi-K3.1-Pro (see [[concepts/cyber-frontier-models]]).

## Related

- [[concepts/monitorability-metrics]] — metrics for how monitorable a model is
- [[concepts/interpretability]] · [[concepts/mechanistic-interpretability]]
- [[concepts/cyber-frontier-models]] — the capability class the probe detects

## Sources

- `raw/articles/2026-12-14_interconnects_latest-open-artifacts-26--deepseek-v4.1-flash-1214.md` — Interconnects, *Latest open artifacts (#26)*, Dec 14 2026
- https://huggingface.co/reflection/Iris-Cyber-Probe
