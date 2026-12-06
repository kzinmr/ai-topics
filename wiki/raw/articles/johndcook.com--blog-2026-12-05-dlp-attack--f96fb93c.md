---
title: "Cryptography rumors are getting more specific"
url: "https://www.johndcook.com/blog/2026/12/05/dlp-attack/"
fetched_at: 2026-12-06T10:00:58.737973+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Cryptography rumors are getting more specific

Source: https://www.johndcook.com/blog/2026/12/05/dlp-attack/

Over the last couple weeks rumors of cryptographic progress have been getting more specific. At first there were vague posts saying “encryption is broken”, then “RSA and ECC are broken”, and now something more particular and more believable.
What I’m hearing now is speculation that a new algorithm reduces the security of an
N
-bit elliptic curve key from
N
/2 bits to
N
/3 bits, and that nothing has changed regarding RSA.
AES is the standard by which security is measured, so
x
bits of security means an attack would take as much computation as breaking AES with a key
x
bits long. Attacking a key with
x
+ 1 bits takes twice as much effort as attacking a key with
x
bits, so bits of security is a logarithmic scale.
What would this mean?
Most elliptic curve cryptography is currently based on 256-bit keys, which were believed to provide 128 bits of security. The energy required to mount a brute force attack on a system with 128 bits of security would boil all the water on earth. More on that
here
.
If the rumors are true, 256-bit ECC provides 85 bits of security rather than 128. This is a huge difference, but it wouldn’t mean that ECC is “broken” in the colloquial sense. Cryptographers are a very cautious lot, and so when they say something is “broken” they mean that it doesn’t provide as much security as initially believed, not that there’s an effortless attack.
Eighty five bits of security is still a lot. Breaking it would require enough energy to bring a lake to a boil. How big a lake would depend on specific assumptions, such as how specialized the hardware is for the task, but it’s safe to say “a lake”. The cost of that much energy might be around $100 million USD. I’ve done back-of-the-envelope calculations various ways and come up with numbers between $10 million and $1 billion.
Bitcoin security researcher Justin Drake said in a
post
“If you hold less than $10M in assets, no action is currently required. Sit tight, and do not fall for scams. Small wallets are safe.” His figure of $10M suggest he may have come to a similar conclusion, that mounting an attack on the elliptic curve signature used in Bitcoin would cost more than $10M.
Moving to 384 bits
The NSA has recommended for years that everyone move to curve P-384 for elliptic curve cryptography. There is speculation that they’ve known about the new attack for a decade. If the security of an
N
-bit elliptic curve key has dropped from
N
/2 bits to
N
/3 bits, a 384-bit key would provide 128 bits of security, exactly the level of security 256-bit keys were thought to provide.
Related posts
