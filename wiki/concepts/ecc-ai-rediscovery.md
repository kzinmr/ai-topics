---
title: "AI Rediscovery of a 256-bit ECC Attack (Dec 2026)"
type: concept
created: 2026-12-05
updated: 2026-12-06
tags: [cryptography, post-quantum-crypto, ai-discovery, vulnerability-discovery, controversy, lab-rumors, nsa, elliptic-curve-cryptography]
confidence: medium
sources: ["[[raw/articles/2026-12-05_dywang_ecc-ai-rediscovery]]", "[[raw/articles/2026-12-05_schneier_nsa-p256-transition]]", "[[raw/articles/johndcook.com--blog-2026-12-05-dlp-attack--f96fb93c.md]]"]
---

# AI Rediscovery of a 256-bit ECC Attack (Dec 2026)

On 2026-12-01 the NSA published an advisory about "recent discoveries that impact the security of some cryptographic systems currently in use", naming elliptic-curve cryptography (ECC) and specifically telling operators to fall back to CNSA 1.0-approved algorithms — where the only EC curves left standing are **P-384 and P-521**. Chrome removed P-256 certificates. Cloudflare CEO Matthew Prince tweeted that operators should assume **both RSA and ECC are affected**. This is a distinct event from the Anthropic lattice-attack leak (see [[concepts/anthropic-lattice-cryptography-result]]); it does not affect RSA per the NSA text, but the advisory's silence on RSA is contested.

## What the advisory actually says

The NSA's CNSA-1.0 approved list requires **192-bit** security for ECDH/ECDSA (P-384) but only **128-bit** for modular-exponentiation DH and RSA (3072-bit). That asymmetry — EC singled out while DLP-without-EC and RSA pass — is the central evidence for the "known weakness" reading. Suite B (2005) had P-256; P-256 "mysteriously vanished" from CNSA-1.0 (2015). NIST's 2017 attempt to standardize Curve25519 for USG use did not materialize. In 2015 the NSA also told its vendors to stop migrating to ECC and just wait for PQC, and quietly brought RSA back onto the approved list.

## The rediscovery hypothesis (an.dywa.ng)

The most-cited public reading (HN 917 pts / 627 comments) is that the "recent discovery" is not a surprise to NSA — it is a **known attack on 256-bit curves** (probably the ~n^(1/3) index-calculus family on certain prime-field curves) that frontier LLMs have now demonstrated they can reproduce. The article's argument: the weakness is only dangerous now *because LLMs can rediscover it*, which destroys the intelligence value of keeping it secret while the practical cost of the attack is still high enough that Five Eyes would rather quietly deprecate 256-bit curves than admit a break.

Supporting evidence cited:
- CNSA-1.0 dates to 2015 and already excluded P-256
- In 2015 the NSA told vendors not to invest in ECC at all, and restored RSA to make that advice "kosher"
- If the discovery were genuinely new, why is Chrome dropping *only* P-256 (not P-384)? Why is Curve25519 not called out?

Counter-evidence / open questions (from the HN thread):
- tptacek: the "anti-hybrid push" framing is wrong — NSA considers hybrids pointless for USG IT but "virtually everyone else is using hybrids"
- If NSA already knew, the current advisory makes backdoor inference *less* plausible (why publish it at all?)
- "Broken" in crypto means a realistic attack complexity reduction, not necessarily practical decryption — one HN commenter estimates the n^(1/3) attack at ~2^85 ops (billions of dollars of compute + substantial precompute), not a Chrome-breaking break
- OpenAI reportedly told its researchers to stop doing cryptography (archive.ph/NgmHY per Bruce Schneier's follow-up), which HN reads as either defensive caution or as an implicit confirmation

## Practical status (Dec 4-5, 2026)

- **Chrome**: P-256 certificates dropped
- **Advisory recommendation**: enable PQC where available, otherwise configure to the strongest CNSA 1.0-approved classical options (P-384 / P-521 for EC, 3072-bit RSA/DH)
- **Seth Larson** published a key-rotation guide for P-256 / ED25519 / Curve25519 holders (HN 280 pts)
- **PQC rollout pain** is now visible: "What broke when I enabled PQC for Git and SSH" (HN 135 pts), "Post-Quantum GitHub SSH" (55 pts)
- Cloudflare's "Project Quantum Leap" fully-post-quantum-by-2027 plan (see [[concepts/cloudflare-post-quantum-2027]]) cites the AI-accelerated cryptanalysis directly, making this a second event that made PQC timing inseparable from AI capability claims
- **Bitcoin wallets, most Bluetooth pairing, and long-lived secrets above the "worth attacking" threshold are widely judged still safe *for now***
- **Cost-of-attack estimate (John Cook, Dec 5).** Cook's back-of-envelope analysis of the n^(1/3) hypothesis puts the work at **~2^85 operations**, and — because bits of security are logarithmic (each +1 bit doubles the effort) and AES is the yardstick — translates 85 bits as "enough energy to bring a lake to a boil," costing **somewhere between $10M and $1B** depending on hardware specialization. For scale he notes 128 bits would take enough energy to boil all the water on Earth.
  - **Justin Drake's practical threshold:** the Bitcoin security researcher said *"If you hold less than $10M in assets, no action is currently required. Sit tight, and do not fall for scams. Small wallets are safe."* Cook reads Drake's $10M figure as implying a similar conclusion — that attacking Bitcoin's EC signatures would cost **more than $10M** — and warns that the rumor cycle itself is now a scam vector. Drake's threshold is a *personal-asset* rule of thumb, not a cryptographic boundary.
  - Cook also notes the NSA has recommended **P-384** for years, with speculation it has known of the attack for a decade; under n/2→n/3, a 384-bit key restores exactly the 128 bits 256-bit keys were thought to provide. Raw: `raw/articles/johndcook.com--blog-2026-12-05-dlp-attack--f96fb93c.md`.

## Assessment (confidence split)

- **Observed**: NSA advisory text, Chrome P-256 removal, Cloudflare tweet, CNSA-1.0 algorithm list — high confidence
- **Attribution to LLM rediscovery of a 2015-era weakness**: **medium** — argued convincingly by one article and Schneier's commentary, but no artifact, publication, or confirmation from any frontier lab is public; the author himself writes "I suspect"
- **Backdoor theory** (NSA knew via design weakness): explicitly *lowered* in plausibility by the advisory per tptacek
- **NSA capability to gag frontier labs**: contested on the HN thread; "born secret" doctrine exists but applying it to a mathematical fact is constitutionally dubious (per quotemstr)

## Independent cryptanalysis write-up: P-256 is probably cooked (Dec 5, 2026)

A practitioner analysis of the same event, independent of the advisory reporting
(int08h, Dec 5 2026; HN 50775795, 339 points), works out what "256-bit curve, weakened"
means in practice for ordinary key holders.

- The framing the thread endorsed: much of public-key security rests on assumptions that
  are **expensive to test** — either research into alternative algorithms or brute-force
  work — and the concern is not any single incident but the **rate and breadth** of
  incidents now that AI is applied to finding them.
- Cost-of-attack arithmetic discussed in-thread: breaking 85 bits was estimated at roughly
  **$100 million in energy cost** (citing John Cook), with 128 bits *nearly nine trillion
  times* that — the standard "the margin is still enormous" rebuttal, i.e. the practical
  exposure is at the reduced 256-bit curve, not at symmetric 128-bit primitives.
- The thread pressed on a detail the advisory coverage left soft: that OpenAI's Chief
  Research Officer reportedly told researchers to **stop using ChatGPT on mathematical or
  algorithmic problems that might break cryptography** — an unusual disclosure of a
  deliberate capability-suppression decision by a lab.
- Threat-model objection: "Breakable by whom?" — an adversary spending $100M to attack an
  account holding $1,000 is irrational; direct social engineering dominates for all but
  the largest holders. This is the same threshold logic as Justin Drake's $10M rule of
  thumb above, reached from a different direction.

Source: raw/articles/2026-12-05_int08h_yes-p256-is-probably-cooked.md

## Related

- [[concepts/anthropic-lattice-cryptography-result]] — the "other" December 2026 cryptanalysis event, on the lattice/ML-KEM side
- [[concepts/nsa-post-quantum-migration-advisory]] — the same NSA advisory, read from the PQC-migration-policy angle
- [[concepts/cloudflare-post-quantum-2027]] — Cloudflare's response plan citing AI-accelerated cryptanalysis
- [[concepts/ai-cryptographic-vulnerability-discovery]] — prior pattern of AI-driven cryptanalytic findings (zkVM CVE-2026-46669)
- [[concepts/cryptographic-capability-concealment]] — the disclosure-timing dynamics frontier labs are navigating
- [[concepts/complexity-theory-ai-breakthrough-2026-11]] — Aaronson's "labs are sitting on a crypto break" rumor this event partially vindicates

## Sources

- https://an.dywa.ng/ecc.html (HN 50762585, 917 pts / 627 comments)
- https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html (HN 50767100, 458 pts)
- NSA advisory (media.defense.gov, 2026-12-01) via HN thread
- https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys (HN 50767789, 280 pts)
- https://www.johndcook.com/blog/2026-12-05/dlp-attack/ (John Cook — cost-of-attack estimate, Justin Drake threshold)
