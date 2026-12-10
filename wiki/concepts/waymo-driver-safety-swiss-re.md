---
title: "Waymo Driver safety — Swiss Re 220M-mile claims study"
type: concept
created: 2026-12-10
updated: 2026-12-10
tags:
  - autonomous-driving
  - ai-safety
  - evaluation
  - metrics
confidence: medium
status: active
sources:
  - raw/articles/www.swissre.com--reinsurance-insights-waymo-safety--2026-12-10.md
  - https://www.swissre.com/reinsurance/insights/waymo-safety.html
related:
  - concepts/ai-index-report-2026
  - concepts/waymo-effect-research-collaboration
---

# Waymo Driver safety: the Swiss Re 220M-mile claims study

On **10 December 2026 Swiss Re published its third and largest study of the Waymo Driver**: an analysis of **third-party auto liability claims across 220.7 million fully autonomous miles** in Atlanta, Austin, Los Angeles, Phoenix and the San Francisco Bay Area, benchmarked against **Swiss Re's proprietary corpus of 300+ billion insured miles**. More than **8× the scale** of the reinsurer's previous Waymo study.

## Headline results

| Comparison | Property damage claims | Bodily injury claims |
|---|---|---|
| vs overall human driving population **in the same zip codes** | **−93.7%** | **−95.2%** |
| vs newest benchmarks (MY2020+ ADAS vehicles, best-performing automaker cohort, lowest-risk drivers aged 35–65) | **>90% reduction** | **>90% reduction** |

The second row is the one that survives scrutiny. Comparing against "all humans" is trivially favourable — the general population includes unlicensed, elderly, and high-risk drivers. The reduction holding **above 90% against ADAS-equipped new cars, the best automaker cohort, and the 35–65 lowest-risk demographic** is what makes the result hard to discount as a selection artifact.

## Why the *measure* matters more than the magnitude

Two methodological choices do the work:

1. **Third-party liability claims, not collision counts.** A claim is filed against a driver *who may be responsible for harm to others*. Raw collision counts conflate being hit with causing harm; liability claim frequency is also the variable that actually prices motor insurance, so the metric and the incentive are aligned.
2. **Same-zip-code matching.** Restricting the human baseline to the zip codes where Waymo operates controls for the obvious confound that robotaxi fleets drive curated, easier geographies.

Both were missing from most prior AV-safety statistics, which is why an *actuarial* source moves the debate further than another press release would.

## Independence, and its limits

The publisher is a **reinsurer**, whose business is pricing liability rather than marketing a product — an incentive structure close to opposite the manufacturer's. That makes this the strongest independent quantitative datum the wiki holds on AV safety. Swiss Re nonetheless limits its own generalisation:

> "while this study shows clear evidence for outperformance of Waymo driver vs human benchmark, different AV providers, different jurisdictions and geographies may see different impacts and additional research is required to make generic conclusions around AV safety."

Read as: **this is a Waymo-specific, US-metro-specific result**, not an AV-safety law.

## Retained counter-evidence

Do not let the headline retire the qualitative record the wiki already carries:

- [[concepts/ai-index-report-2026]] — Waymo at ~450K trips/week across 5 cities, but **limited to good weather and requiring remote monitoring**. A remotely-assisted mile still counts as an autonomous mile in the claims dataset, so the operational caveat is invisible to this metric.
- [[entities/cory-doctorow]] — GM's forced disclosure showed Cruise replacing one low-wage cabbie with **1.5 engineers earning 10× more**, and Waymo's balance sheet staying opaque about how often a "driverless" car is remotely driven. Economic-displacement and automation-depth questions are orthogonal to claim frequency.
- [[concepts/waymo-effect-research-collaboration]] — the operational-field-as-research-lab reading of the same fleet.

## The deployment-speed argument

Ethan Mollick link-shared the study (https://x.com/emollick/status/2131093049547612349) replying to his own framing: *"At some point, expanding autonomous vehicles in some form as fast as possible has to become a public health issue."* That argument depends precisely on responsibility-conditioned, cohort-matched evidence — a raw collision rate cannot distinguish "fewer crashes" from "easier roads," which is the gap the same-zip-code, liability-claim design closes. The study supplies the evidence class the acceleration case needs; it does not settle the economics, the remote-monitoring caveat, or the jurisdictional-generalisation question.

## Related

- [[concepts/ai-index-report-2026]] — aggregate AV deployment figures
- [[concepts/waymo-effect-research-collaboration]] — organisational reading of the Waymo fleet
- [[entities/cory-doctorow]] — labour-displacement and opacity counter-record
