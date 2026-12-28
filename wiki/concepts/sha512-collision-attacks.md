---
title: "SHA-512 Collision Attacks (2026)"
type: concept
created: 2026-12-28
updated: 2026-12-28
tags: [cryptography, security-research, ai-security, controversy, cybersecurity]
confidence: high
sources:
  - raw/articles/2026-12-27_iacr-3595_new-collision-attacks-sha512.md
related:
  - concepts/cryptanalysis-research-restrictions
  - concepts/ai-cryptographic-vulnerability-discovery
  - concepts/nsa-post-quantum-migration-advisory
---

# SHA-512 Collision Attacks (2026)

On December 27, 2026, "[New Collision Attacks on SHA-512](https://eprint.iacr.org/2026/3595)" (IACR ePrint 2026/3595) hit 618 points on Hacker News. The paper **halves the practical security margin of step-reduced SHA-512**: the first *practical standard-IV* collision attacks on **37- and 38-step SHA-512** (previous practical record: 36 steps), plus an improved theoretical attack on 39 steps.

## Results

| Variant | Before | After (this paper) | Verified? |
|---|---|---|---|
| 37-step | theoretical, 2^75.2 | **2^52.39 compressions (99.29 MiB)** | concrete colliding pair |
| 38-step | theoretical, 2^99.0 | **2^53.58 compressions (7.06 GiB)** | concrete colliding pair |
| 39-step | theoretical, ~2^101 | **2^93.01 compressions (40 MiB, zero precomputation)** | semi-free-start, matches exact fixed intermediate state |

Full SHA-512 (80 rounds, FIPS PUB 180-4) is **not** broken; this is margin erosion on step-reduced variants — the same trajectory that preceded Wang et al.'s full SHA-1 break via step-reduced predecessors.

## Technique

- **New message-difference structures** ending one step earlier than prior work.
- **SAT-based characteristic search** fixing early A-word differences to zero, controlling step-12–17 conditions (38-step case).
- Dedicated message-modification + table-matching: fast early-abort filtering on CV[0] (37-step); cache-grouped window-bitmap matching (38-step).
- 39-step: two-word (W16, W17) pinning extended to 64-bit words via targeted SAT search + free A3 choice + bucketed bit-by-bit search.

## Why it mattered in December 2026 (policy context)

The paper landed three weeks after [[concepts/cryptanalysis-research-restrictions|Anthropic's Dec 8 cryptanalysis usage ban]] and the day before Google DeepMind shipped equivalent Gemini safeguards ([[concepts/cryptanalysis-research-restrictions#Google DeepMind follows suit (Dec 27, 2026)]]). The HN thread read it against that debate:

- Classical step-reduced collision research continues openly on ePrint, independent of frontier-lab AI policy — the labs' bans cover *AI-assisted* novel attack methods, not the human/SAT pipeline that produced this result.
- Whether AI assistance contributed to the SAT characteristic search is **not disclosed** in the paper (unverified either way).
- The result keeps the "AI cryptopocalypse" question concrete: progress here is incremental cryptanalysis, not an AI leap — a counterpoint to both the [[concepts/ai-cryptographic-vulnerability-discovery|AI-breaks-crypto fear cycle]] and the labs' capability-concealment posture.

## Related

- [[concepts/cryptanalysis-research-restrictions]] — the Dec 2026 lab-side usage bans (Anthropic, DeepMind)
- [[concepts/ai-cryptographic-vulnerability-discovery]] — AI-assisted vulnerability discovery in crypto
- [[concepts/nsa-post-quantum-migration-advisory]] — Dec 2 tri-agency PQC advisory that triggered the policy wave
- [[concepts/post-quantum-cryptography]] — the migration target

## Sources

- [IACR ePrint 2026/3595 — New Collision Attacks on SHA-512](https://eprint.iacr.org/2026/3595)
- [HN discussion (618 pts, Dec 27 2026)](https://news.ycombinator.com/item?id=51076118)
