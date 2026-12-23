---
title: "Post-quantum digital signatures"
url: "https://www.johndcook.com/blog/2026/12/22/post-quantum-digital-signatures/"
fetched_at: 2026-12-23T10:00:32.672944+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Post-quantum digital signatures

Source: https://www.johndcook.com/blog/2026/12/22/post-quantum-digital-signatures/

Nearly all digital signatures in use today depend on the difficulty of one of two math problems: factoring large integers or finding discrete logarithms in large groups. Both problems would be practical to solve if and when a cryptographically relevant quantum computer (CRQC) appears.
While few believe a CRQC is likely in the immediate future, the timeline for adopting quantum-resistant cryptography has been pushed up out of fear that an AI-assisted mathematical breakthrough could make digital signatures vulnerable to attacks using existing computers.
Post-quantum digital signatures are based on the difficulty of different problems, such as module learning with errors (module LWE) or reversing hash functions. The same problems are believed to be resistant to mathematical breakthroughs, especially the latter.
So why not move to post-quantum digital signatures ASAP? One of the trade-offs is the size of signatures. Post-quantum signatures are a couple orders of magnitude larger than elliptic curve-based signatures.
Zcash deployed NU8 (Network Upgrade 8) last week, which included the Bonsai post-quantum signature scheme. Zcash is the first cryptocurrency to deploy post-quantum signatures. The new signatures are 7812 bytes, about 122 times larger than previous signatures.
Zcash chose a hash-based signature scheme. The most commonly recommended post-quantum digital signature algorithm is ML-DSA-65, whose signatures take up 3309 bytes, about 50 times larger than current ECDSA signatures. I suppose the thinking in the Zcash community was that if you’re going to endure the overhead of much larger signatures, you might as well go all the way and adopt a signature scheme that isn’t vulnerable to any anticipated mathematical breakthroughs.
Although these signatures are huge, they probably will not be used much, and so they will not significantly increase the size of the blockchain. Bonsai signatures are available immediately, but they are not a long-term solution. As I understand it, the long-term vision is to post zero-knowledge proofs of the existence of signatures to the blockchain rather than the signatures themselves. But then these zero-knowledge proofs will need to be made quantum resistant.
