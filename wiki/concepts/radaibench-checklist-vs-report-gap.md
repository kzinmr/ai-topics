---
title: "RadAIBench — Checklist AUC vs Full CT Report Failure"
type: concept
created: 2026-12-16
updated: 2026-12-16
tags: [medical-imaging, llm-evaluation, benchmark, real-world-benchmark, radiology, ai-skepticism, llm-failure, benchmark-framing, healthcare]
sources:
  - raw/articles/2026-12-16_radaibench_org_radiology-ai-full-ct-reports.md
  - https://news.ycombinator.com/item?id=50917761
related_concepts:
  - llm-evaluation
  - benchmark-framing
---

# RadAIBench — Checklist AUC vs Full CT Report Failure

**RadAIBench** is an independent, **blinded, public** benchmark built by a practising radiologist, comparing **8 frontier and medical AI models across 356 scans** (X-ray, CT, MRI) plus real-radiologist dictation. Its release (December 2026, HN 50917761, 126 pts / 77 comments) landed on the tenth anniversary of Geoffrey Hinton's "stop training radiologists" line, which the author uses as the framing device because he is still asked weekly whether the job is ending.

## The headline finding

The same models, on the same scans, produce **excellent checklist scores and unusable reports**:

| Model (reasoning effort) | 6-finding checklist AUC | Full reports with **zero** major clinical errors |
|---|---|---|
| GPT-6.3 Astra (High) | **0.860** | **18.6%** |
| Claude Fable 5.2 (High) | 0.830 | 11.4% |
| GPT-6.2 Astra (High) | 0.827 | 10.0% |
| Gemini 4 Neon (High) | 0.794 | 7.1% |
| NV-Reason-CT (5B, native 3D) | — | (ran on full 3D volumes) |

On narrow tasks the models look deployable: ~**90% fracture detection** on the limb X-ray track, strong scores on obvious CT findings like pleural effusion and cardiomegaly. On the real task — writing a complete clinical report — **the best model is wrong or unsafe in 4 of 5 cases**.

The two measures are computed over the **same 70 scans** (30 non-contrast chest CTs + 40 ED abdominal CTs), so the gap is not a cohort difference. AUC and percentages are different scales, which the article states explicitly to pre-empt the obvious misreading.

## Methodology

- **Input**: 48 axial slices per scan, packed into **12 contact sheets**, at High reasoning effort.
- **Specialist control**: NVIDIA's **NV-Reason-CT** (5B, native-3D) was run directly on the full 3D volumes rather than on contact sheets — the fair comparison for "the 2D-slicing is what's hurting them."
- **Task**: produce a normal, full clinical CT report **with zero access to the original report**.
- **Judge**: an automated clinical judge (**Claude Opus 5.5**) compared each draft to the original radiologist report on three axes: **missed actionable findings, fabricated abnormalities, wrong locations**.
- **Author's stance**: explicitly pro-AI — uses frontier models daily for non-image medical questions (histories, notes, guidelines) and for differentials on findings he has already spotted, and builds clinical tools in his spare time. He reports being "always very impressed" on the text side; it is "actually interpreting the images themselves that's been hit and miss."

## The evaluation-design lesson

RadAIBench is a clean instance of a general benchmark failure: **narrow discriminative tasks and holistic generative tasks do not transfer, and the industry reports the former.**

A six-item yes/no checklist scores on **recall of present salient findings**. A full report additionally requires:
- **localisation** (right finding, wrong location counts as an error)
- **absence discipline** (no fabrication — the false-positive axis, invisible to AUC on a positive-only checklist)
- **completeness** under no prompt about what to look for
- **report structure** a human reader will act on

AUC on a six-item checklist measures roughly the first of these four. The 0.86 → 18.6% collapse is the gap between them.

Note the second-order problem the benchmark has about its own judge: an **LLM (Claude Opus 5.5) grades the drafts**, including drafts from competing frontier models. The author's three-axis rubric (missed/fabricated/mislocated) is checkable against the ground-truth report, which mitigates this, but judge-model preference remains an unquantified confound.

## HN reception

- The most-upvoted comment reproduced the author's own framing — that the weekly "is AI about to put radiologists out of business?" question is prompted by headlines claiming parity on scans, while working radiologists' "feel is that it's still really off the mark."
- The main objection was a **fairness** one: "It's a little unfair to stock, unannealed LLMs for this. Performance would improve by a lot if they were trained for this specifically, and I doubt Astra and such were." This is a legitimate scope limit — RadAIBench measures **generalist frontier models on a clinical task they were not trained for**, not the ceiling of purpose-built radiology models. NV-Reason-CT is the only specialist in the set.

## Assessment

- **Confidence: medium-high** on the observed numbers (independent author, blinded design, public benchmark, disclosed slice counts, disclosed judge).
- **What it establishes**: generalist frontier models are **not** safe for autonomous CT reporting, and published checklist AUCs do not license that claim.
- **What it does not establish**: that no model can do this task. The contact-sheet input format is itself a design choice that may disadvantage models, and the specialist-3D arm is only partially comparable.
- **Durable takeaway**: when you see a medical-AI parity headline, ask whether the task was a **checklist** or a **report**. That single distinction, not the AUC number, is the predictive variable.

## Related

- [[concepts/llm-evaluation]] — methodology this critiques
- [[concepts/ai-benchmarks/judgebench]] — how metric choice manufactures parity claims
- [[concepts/ai-benchmarks/tau-bench]] — the task-realism axis
- [[concepts/evaluation/llm-as-judge]] — the automated-judge confound
