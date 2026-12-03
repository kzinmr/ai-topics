---
title: "Anthropic Lattice Cryptography Result (CIRG assessment)"
type: concept
created: 2026-12-02
updated: 2026-12-03
tags: [post-quantum-crypto, cryptography, quantum-computing, ai-discovery, vulnerability-discovery, controversy, lab-rumors]
confidence: medium
related: ["[[concepts/ai-cryptographic-vulnerability-discovery]]", "[[concepts/cryptographic-capability-concealment]]", "[[concepts/cryptography-patterns]]"]
sources: ["[[raw/articles/2026-12-02_cirg_anthropic-lattice-initial-assessment]]", "[[raw/articles/2026-12-02_scottaaronson_lattice-title-leak]]", "[[raw/articles/simonwillison.net--2026-dec-3-matthew-prince--1fbdff90]]"]
---

# Anthropic Lattice Cryptography Result (CIRG assessment)

In late November 2026 Anthropic reportedly produced a cryptanalytic result against **lattice-based cryptography** — the family behind the NIST-standardized post-quantum algorithms ML-KEM and ML-DSA. The result spread in two waves: first as a **leaked paper title** (Scott Aaronson's "Now It Can Be Told" thread, ~558 pts), then as an **initial independent assessment by CIRG** (Center for AI Safety-aligned Crypto Impact & Rapid Response Group, ~804 pts). It is a flagship case for AI-driven cryptanalysis and for the *social* dynamics of AI capability claims.

## The reported result

The (leaked) paper title: *"Quasi-polynomial quantum algorithms for integral lattices and module lattices of small rank over power-of-two cyclotomic rings."* This describes a **quasi-polynomial-time** quantum attack on a specific, narrow slice of lattice problems — not a polynomial-time break, and not a practical attack against deployed parameter sizes.

## The title-leak episode

Before the paper existed publicly, two people each posted hashes (SHA3-256 and SHA2-256) of a paper title to "prove" exclusive access. HN quickly reconstructed the title by hashing candidate strings (`saifelse` confirmed the reconstructed title matched both hashes). Key skepticism:

- **`snowl`**: "the end result of all those doomsday tweets is that there's a theoretical breakthrough in something no one can break anyway, and existing algorithms have held up to AI attempts."
- **`mswphd`** / **`EGreg`**: unlike the earlier **HAWK** attack (which was *practical*), this is a "**galactic algorithm**" — a theoretical result whose constants make it "utterly uncompetitive" for any real attack today.
- **`humblefly`**: the whole news cycle was amplified by "Scott Aaronson irresponsibly gossiping about AI apocalypse"; the parallel RSA-2048 rumor (Musk-adjacent) "turned out to be dead wrong."

## CIRG's assessment

The CIRG statement (signed, independent) is more measured than the Twitter storm but raises concrete concerns:

- It recommends NIST **standardize additional PKC based on diverse designs**, because **TLS currently offers only ML-KEM** as a post-quantum key-agreement option — a single point of failure. If ML-KEM is compromised, there is no drop-in fallback (unlike classical crypto's X25519/P-256/P-384/P-521).
- The **harvest-and-decrypt-later** threat is the reason Google/Cloudflare/Amazon deployed X25519MLKEM768; if lattices weaken, that migration decision must be revisited (`collinmanderson`), possibly toward NTRU or HQC.
- **`adrian_b`** noted SSH already has a lattice-diverse alternative (`sntrup761x25519-sha512`, RFC 9941, NTRU Prime) designed to resist exactly this class of attack.

## Industry response: the 8-company joint post-quantum statement (Dec 2026)

On December 3, 2026 Cloudflare CEO **Matthew Prince** amplified a **joint statement from Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle on the transition to post-quantum cryptography** — the first time this particular set of eight (which includes both the frontier labs *and* the three hyperscalers that operate most of the world's TLS terminations) signed a single migration call. Prince's framing is notable for collapsing the quantum and AI threat models into one:

> *"Do not ignore this. Do not underestimate it. Yes, we were briefed on something. Yes, it's a big deal. No, we can't give you all the details yet. But it is urgent to move encrypted systems to post-quantum (maybe more appropriately called post-AI) standards."*

Why this matters for the Anthropic lattice case above:

- **"post-AI" as a synonym for post-quantum** is the first time a major-CSP CEO publicly fused the two threat narratives. It lands within days of the leaked Anthropic lattice result and CIRG's assessment, i.e. the practical-security conversation is now being conducted in AI-capability terms even though the CIRG assessment rated the lattice attack *theoretical/galactic*.
- **"Yes, we were briefed on something" / "can't give you all the details yet"** is the disclosure posture of a lab-adjacent insider, which is exactly the pattern [[concepts/cryptographic-capability-concealment]] documents — capability knowledge circulating through briefings ahead of public artifacts.
- **The joint statement operationalizes CIRG's recommendation** (standardize *additional, diverse* PKC rather than relying on ML-KEM alone) at the industry level: eight of the parties that actually control deployed TLS stacks are jointly urging migration, which is a stronger signal than any research statement.

Confidence: the quote and the eight-signatory list are directly quoted from Prince's post (Simon Willison quote-post, Dec 3, 2026) — **high**. Whether the briefing Prince references is the Anthropic lattice result specifically is **not established** by any source; treat as unresolved.

## Assessment

Confidence split (per security-report policy):
- Anthropic produced *some* cryptanalytic artifact on lattices → **high** (multiple independent hashes + CIRG engagement).
- The result is a *practical* threat to deployed ML-KEM → **low/unknown** (consensus: theoretical, quasi-polynomial, galactic constants).
- Whether it constitutes a genuine AI capability breakthrough vs. incremental cryptanalysis amplified by hype → **contested**; this is the live debate.

This is the companion case to [[concepts/ai-cryptographic-vulnerability-discovery]] (AI finding flaws) and [[concepts/cryptographic-capability-concealment]] (labs withholding capability findings).

## Policy aftermath: NSA advisory + 8-company joint statement (2026-12-02)

One week after the result leaked, the NSA advised **immediate** transition to NIST PQC algorithms (HN 50730738, ~2,360p), and Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle issued a joint statement supporting accelerated migration. WireGuard v2 shipped post-quantum handshakes and OpenSSH published a PQC roadmap page the same week. The episode is the clearest case to date of an AI-produced cryptanalytic result (theoretical, "galactic" per CIRG) directly moving security policy. See [[concepts/nsa-post-quantum-migration-advisory]].
## Related Pages

- [[concepts/ai-cryptographic-vulnerability-discovery]]
- [[concepts/cryptographic-capability-concealment]]
- [[concepts/cryptography-patterns]]

## Sources

- Raw: [[raw/articles/2026-12-02_cirg_anthropic-lattice-initial-assessment]]
- Raw: [[raw/articles/2026-12-02_scottaaronson_lattice-title-leak]]
- CIRG: https://cirg.org/statements/1/
- Aaronson: https://scottaaronson.blog/?p=10405
- HN (CIRG): https://news.ycombinator.com/item?id=50707834
- HN (title leak): https://news.ycombinator.com/item?id=50701252
- Simon Willison quote-post of Matthew Prince (Cloudflare CEO) on the 8-company joint post-quantum statement (Dec 3, 2026): https://simonwillison.net/2026/Dec/3/matthew-prince/ — raw: `raw/articles/simonwillison.net--2026-dec-3-matthew-prince--1fbdff90.md`
