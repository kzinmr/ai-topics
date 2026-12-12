---
title: "STOP CSAM Act — AI-Powered Cloud Scanning via Liability Removal"
type: concept
created: 2026-12-12
updated: 2026-12-12
tags: [csam, surveillance, cryptography, privacy, ai-regulation, regulation, policy, ndaa]
sources:
  - raw/articles/2026-12-12_cryptographyengineering_stop-the-stop-csam-act.md
  - https://news.ycombinator.com/item?id=50854703
  - https://news.ycombinator.com/item?id=50852427
related_concepts:
  - ai-policy
---

# STOP CSAM Act — AI-Powered Cloud Scanning via Liability Removal

Matthew Green (Johns Hopkins cryptographer, *A Few Thoughts on Cryptographic Engineering*, Dec 11, 2026) argued against the **STOP CSAM Act** (HN item 50854703, ~784 pts / ~370 comments), which he characterizes as **mandating AI-powered mass surveillance of cloud content through a liability workaround rather than a scanning mandate**. The same week, 460+ named cryptographers (incl. Diffie-Hellman's Martin Hellman, the AES team, Boneh, Schneier) issued "A Statement from Cryptography Researchers" (HN 50852427, 460 pts) opposing restrictions on cryptographic research access.

## The mechanism Green identifies

The government *can't* directly force providers to scan customer data without converting them into government agents. The bill's innovation is to **remove Section 230-style liability protections instead**:

- If providers don't scan content, **third parties can sue them into the ground** — the practical result (mandatory scanning) is the same as a direct order, with "cleaner hands" for Congress.
- **Minimal exceptions for end-to-end encrypted data**: even non-shared personal backups that happen to contain CSAM expose the provider to crippling liability.
- Effect: **a voluntary scanning regime becomes mandatory**. Every provider offering encrypted/private cloud must add some scanning system, and *"most who comply will use AI to monitor your data. It will be the beginning of the US's era of AI-powered mass surveillance, running on your phone."*
- Scanning uses **non-public rules that can be updated later**; matches require manual provider review then **mandatory reporting to NCMEC**, which triages and refers to police.

## Why it matters this time

- **Riding the NDAA**: prior versions of such laws failed; the novel move is to attach the bill to the **bipartisan, near-certain-to-pass NDAA**.
- **2021 Apple precedent**: Apple's voluntary iCloud Photos CSAM-scanning plan was overwhelmingly rejected and abandoned; Green argues Congress is now delivering the same capability by a route that keeps legislators' hands clean.
- **FISA 702 entanglement**: the bill is temporarily held in the House alongside the **FISA Section 702 renewal**; Green names **Mike Rogers and Adam Smith** as the House figures with the most influence, plus Senate sponsors (Hawley, Durbin, Klobuchar, Kelly, Grassley).

## HN thread nuance

- **Good-faith counterweight**: *"[asr] The goal of this bill is, in fact, to stop CSAM. And its support comes from organizations dedicated to fighting sexual assault"* (RAINN, Thorn, IJM) — and a caution that Green makes "quite a leap" from *take-down-or-liability* to *mandatory scanning*.
- **Charity dispute**: Green says *"the folks in Congress who push these ideas genuinely don't understand this fact"*; *"[autuni]/[falcor84]"* push back that infantilizing politicians is a comfort — they may simply be dishonest about intent.
- **Demand reality**: *"[lern_too_spel]"* lists the real advocacy groups behind it (Tebow-affiliated, IJM, RAINN, Thorn) — *"There are real people asking for this, so it's going to keep coming up. The solution is to negotiate with these parties to get carve-outs."*
- **Surveillance normality**: *"[pigpag]"* on Nextdoor Flock-camera enthusiasm, and *"Your phone is not your device"* — the practical advice is local encryption + user-controlled OS (GrapheneOS/LineageOS).

## Assessment

Green is a credentialed, consistent privacy advocate; his technical characterization of the liability mechanism is high-confidence. The bill's full text and scope remain the open variable, and good-faith supporters (RAINN/Thorn/ijm) dispute the surveillance-sliding-scale inference. Rate the *mechanism* high, the *"AI mass surveillance begins here"* prediction **contested**, and note the bill is **not yet law** (held over FISA 702).

## Related

- [[concepts/ai-policy]] — policy context.
- [[concepts/trace-act]] — same-week surveillance-adjacent AI legislation (open-weight KYC).
- [[concepts/ambient-surveillance-privacy-redefinition]] — adjacent surveillance/privacy framing.
- [[concepts/privacy-engineering]] — E2E-encryption / liability workaround context.
