---
title: "220 million autonomous miles: What insurance claims data shows about Waymo's safety (Swiss Re)"
source: https://www.swissre.com/reinsurance/insights/waymo-safety.html
domain: swissre.com
captured: 2026-12-10
captured_by: x-accounts-scan (@emollick link-share)
type: industry-study
---

# Swiss Re: 220 million autonomous miles — insurance claims data on Waymo's safety

**Publisher**: Swiss Re (reinsurer), Motor/Casualty Underwriting team — Donato Genovese (Senior Motor Underwriter), Sophia Reich (Head Motor CUO, P&C Reinsurance).
**URL**: https://www.swissre.com/reinsurance/insights/waymo-safety.html
**Published**: 10 December 2026
**Amplified by**: Ethan Mollick (@emollick), 2026-12-10 — https://x.com/emollick/status/2131093049547612349 (bare "Report" link-share, replying to his own "At some point, expanding autonomous vehicles in some form as fast as possible has to become a public health issue")

## What the study is

Swiss Re's **third and largest** study of the Waymo Driver. It analyses **third-party auto liability claims across 220.7 million fully autonomous miles** driven in five major US metropolitan regions: **Atlanta, Austin, Los Angeles, Phoenix, and the San Francisco Bay Area**.

Methodologically the key choice is the denominator: claim frequency is evaluated against **Swiss Re's proprietary benchmark of more than 300 billion insured miles**. Liability claim frequency is one of the primary drivers of motor insurance risk, so this is an actuarial rather than a marketing measure. The study is more than **8× the scale of Swiss Re's previous Waymo study**.

## Key takeaways (verbatim from the publication page)

- **93.7% fewer property damage claims** and **95.2% fewer bodily injury claims** compared with the overall human driving population **in the same zip codes** where Waymo operates.
- **A 90%+ advantage against the toughest benchmarks**: the reduction remains **above 90%** even when the comparison cohort is narrowed to (a) newer-generation vehicles (model year 2020+) equipped with ADAS, (b) the best-performing automaker cohort, and (c) the lowest-risk human driver demographic (ages 35–65).
- **Insurance data as a complementary lens**: unlike raw collision counts, third-party liability claims isolate incidents where a driver may be responsible for damage or injury *to others* — the responsibility-conditioned measure that matters for liability pricing.
- Independent actuarial evidence is positioned as a **transparent baseline for insurers, regulators, policymakers and the public** as autonomous mobility scales.

## Limits stated by the publisher

Swiss Re itself caveat-locks the generalisation: *"while this study shows clear evidence for outperformance of Waymo driver vs human benchmark, different AV providers, different jurisdictions and geographies may see different impacts and additional research is required to make generic conclusions around AV safety."* Ongoing research is framed as necessary as operational, insurance and regulatory questions evolve.

## Why it matters

Two things make this more than another Waymo-press-friendly statistic:

1. **The source is not Waymo.** A reinsurer with 300B insured miles of its own loss data has an incentive structure opposite to a manufacturer's — its job is to price liability, not to market a product. That makes it the strongest *independent* quantitative datum the wiki has on AV safety, alongside the qualitative skepticism recorded on [[entities/cory-doctorow]] (GM/Cruise forced disclosure: one low-wage cabbie replaced by 1.5 engineers earning 10× more; opaque "driverless" balance sheets, remote-driving questions).
2. **It hardens the safety case that the deployment-speed argument rests on.** Mollick's framing — that expanding AVs "as fast as possible has to become a public health issue" — depends on exactly this kind of responsibility-conditioned, cohort-matched evidence, because a raw collision rate cannot separate "fewer crashes" from "operating in easier geographies." The **same-zip-code** comparison is what closes that gap.

Note the wiki already carries the opposite-direction caution about aggregate AV metrics: [[concepts/ai-index-report-2026]] records Waymo at ~450K trips/week across 5 cities but flags that service is **limited to good weather and requires remote monitoring** — a capability caveat the claims study does not address, since a remotely-assisted mile still counts as an autonomous mile in the dataset. Retain both.

## Capture log

- `curl -sL -A "<Chrome UA>" https://www.swissre.com/reinsurance/insights/waymo-safety.html` → HTTP 200, 142,607 bytes; full text extracted by tag-strip (page is server-rendered; no JS-only content missed).
- Parent tweet lookup: `xurl /2/tweets/2131092205037297966` → Mollick's framing tweet ("At some point, expanding autonomous vehicles in some form as fast as possible has to become a public health issue", 154 likes / 10.4K impressions), which itself replies to `2131091377408876851` (not fetched — budget).
