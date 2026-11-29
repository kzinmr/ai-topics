---
title: "Cryptography in the Age of AI"
url: "https://www.johndcook.com/blog/2026/11/28/cryptography-and-ai/"
fetched_at: 2026-11-29T10:00:17.461537+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Cryptography in the Age of AI

Source: https://www.johndcook.com/blog/2026/11/28/cryptography-and-ai/

There is speculation that AI labs are sitting on cryptography results that are too dangerous to publish. One bit of
evidence
for this suspicion is that cryptography is conspicuously missing from the list of areas of math that have published AI-assisted proofs recently. But supporting evidence is not proof.
It is well known that public key cryptography based on the difficulty of factoring integers or on the difficulty of the discrete logarithm problem will break if and when a cryptographically relevant quantum computer is constructed. But what if someone discovers radically more efficient classical algorithms that break public key cryptography?
Ian Cassels once said:
Cryptography is a mixture of mathematics and muddle, and without the muddle the mathematics can be used against you.
Variations on RSA and ECC have lots of mathematical structure that could be exploited by someone with access to a quantum computer, or possibly by a mathematical discovery. Symmetric encryption algorithms (such as AES) and secure hashing algorithms (such as SHA256) have a high ratio of muddle to mathematics, and few people believe the security of these algorithms is threatened by quantum computers or mathematical breakthroughs.
Lattice-based cryptography also has a lot of mathematical structure, but is believed to be immune to attacks from quantum computers. I don’t see why it should be immune to new mathematical discoveries.
Maybe one of the big AI labs has discovered a way to break public key cryptography and is keeping it under wraps, but here’s a reason to think this might not be the case: proving a widely-believed theorem, such as the Riemann Hypothesis, will not break encryption. A cryptographic attack requires a new idea, not confirmation that an old idea is correct. AI may very well assist someone in coming up with a new encryption-breaking idea, but that requires more creativity than settling conjectures.
Related posts
