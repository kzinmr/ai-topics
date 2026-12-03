---
title: "Prepper Cryptography"
url: "https://www.johndcook.com/blog/2026/12/02/prepper-cryptography/"
fetched_at: 2026-12-03T10:00:45.096211+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Prepper Cryptography

Source: https://www.johndcook.com/blog/2026/12/02/prepper-cryptography/

The NSA is
urging
that everyone move to post-quantum cryptography (PQC) sooner rather than later. My hunch is that this is
not
because cryptographically relevant quantum computers (CRQCs) are around the corner. Rather it is because there are rumors of mathematical breakthroughs that could allow someone with a conventional computer to break the same encryption methods that we know could be broken by a CRQC.
To understand what is and isn’t supposedly at risk, we have to distinguish between symmetric (private key) and asymmetric (public key) cryptography.
The asymmetric encryption methods widely deployed today (e.g. RSA and ECC) depend on the difficulty of one of two mathematical problems: integer factoring or the discrete logarithm problem. Both would be broken with the advent of a CRQC, and potentially they could be broken via a mathematical breakthrough.
Nobody is suggesting that symmetric encryption (e.g. AES) is vulnerable to quantum machines or mathematical geniuses. So encrypting messages
per se
is safe, as far as we know. But the public key methods for exchanging symmetric encryption keys are subject to rumors.
Cryptography is a mixture of mathematics and muddle, as Ian Cassels put it. Asymmetric encryption is heavy on math and light on muddle. Symmetric encryption is light on math and high on muddle. That’s why there’s more FUD around asymmetric encryption: more math to potentially exploit.
Here’s the prepper part
. You could prepare for a cryptography apocalypse by exchanging keys before you need them. Say you fill two flash drives with identical lists of AES encryption keys and hand one to your buddy, i.e. you carry out manual key exchange. You could the exchange messages encrypted using these keys even if all public key cryptography is broken.
And how would you exchange your encrypted messages? Any way you want, because you’re not depending on the security of the transport medium. You could use email, snail mail, or courier pigeons. Encrypted messages are naturally binary, but you could encode the bits in plain text using
ASCII armor
. This would certainly be inconvenient, but it would be secure.
