# New Collision Attacks on SHA-512 — IACR ePrint 2026/3595

Source: https://eprint.iacr.org/2026/3595
Category: Attacks and cryptanalysis (IACR Cryptology ePrint Archive)
Fetched: 2026-12-28 (active-crawl)
Type: paper (peer-venue archive; preprint)
HN: 618 points, Dec 27 2026

## Abstract (from ePrint)

SHA-512 is the 64-bit member of the NIST SHA-2 hash family (FIPS PUB 180-4). Evaluating collision
resistance on step-reduced SHA-512 is essential for understanding its remaining security margin.
Previous practical standard-IV collisions on SHA-512 reached **36 steps**, while attacks on 37-, 38-, and
39-step SHA-512 remained theoretical at 2^75.2, 2^99.0, and about 2^101 compressions.

This paper presents:

1. **First practical standard-IV collision attacks on 37- and 38-step SHA-512**, plus an improved
   theoretical collision attack on 39-step SHA-512.
2. For 37/38 steps: new message-difference structures that end one step earlier than previous work,
   paired with a **SAT-based characteristic search** that fixes early A-word differences to zero and
   controls step-12–17 conditions at 38 steps.
3. Dedicated **message-modification and table-matching algorithms**: fast early-abort filtering on CV[0]
   at 37 steps; cache-grouped window-bitmap matching at 38 steps.
   - 37-step complexity: **2^52.39 compressions (99.29 MiB)**
   - 38-step complexity: **2^53.58 compressions (7.06 GiB)**
   - Both verified by concrete colliding message pairs.
4. For 39 steps: extends two-word (W16, W17) pinning to 64-bit words by pairing a targeted SAT
   characteristic search with a free A3 choice and a bucketed bit-by-bit search — complexity
   **2^93.01 compressions (40 MiB, zero precomputation)**, verified by a concrete 39-step semi-free-start
   collision matching the exact fixed intermediate state.

## Analysis / significance

- Step-reduced SHA-512 margin shrinks by two practical steps in one paper (36 → 38). Full SHA-512 has
  80 rounds; these remain far from a full-round break, but 2^53-class is within reach of well-resourced
  attackers for the reduced variants — the classic "margin erosion" pattern (cf. SHA-0/SHA-1 history:
  step-reduced attacks preceded Wang et al.'s full SHA-1 break).
- This is the kind of *foundational, non-LLM* cryptographic research that sits at the center of the
  December 2026 AI-cryptanalysis policy debate: Anthropic's Dec 8 cryptanalysis usage ban and DeepMind's
  Dec 27 Gemini safeguards target "novel or improved methods to break widely used cryptography" — but
  classical step-reduced collision work like this, published openly on ePrint, is exactly the baseline
  that those policies implicitly assume continues to exist independent of AI.
- Whether/whether-not AI-assisted search contributed to the SAT characteristic search is not stated in
  the abstract — treat as unverified. The HN discussion (618 pts) connected it to the AI-vs-crypto debate.

## Wiki gap assessment

FULL gap: no SHA-512 / SHA-2 collision page in wiki. Creates concepts/sha512-collision-attacks.md,
cross-linked from the cryptanalysis policy cluster.
