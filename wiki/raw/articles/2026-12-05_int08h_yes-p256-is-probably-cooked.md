---
title: "Yes, P-256 is probably cooked"
type: article
source: "https://www.int08h.com/post/how-cooked-are-your-keys/"
collected: 2026-12-06
publisher: "int08h"
sha256: ecb158063fdb6605ff376686506cfc1781b2290c35c3e17203fa2a63c79f57f7
---

Yes, P-256 is probably cooked - int08h 

 Yes, P-256 is probably cooked 

 December 04, 2026 

 CONTENTS

 There was a LOT to take in this week in cryptography. I’ve put together a timeline below . 
 Reading between the lines, the consensus is that P-256 probably offers significantly less than the 128 bits of security we’ve counted on. We don’t know how far that weakness extends. What about other curves? What about ECC goodies like FROST, VOPRFs, VRFs, BLS signatures, and pairings? 
 Be sure to read the other responses from around the net: see Appendix 1 . 
 How badly is P-256 cooked? 
 No idea . No public paper spells out what&rsquo;s happening to P-256 (or elliptic curves in general). So far, we have hints and secondhand reports. In Part 2 (sorry, this is Part 1), I’ll model the cookage under a few different scenarios. 1 
 First, let’s recap the week’s excitement. 
 What kicked this all off? 
 Enough people have covered “December 2 Doom Day” and the NSA’s newfound love of hybrid post-quantum and classical systems, so I’ll skip the recap. 
 There are still a few developments worth pointing out: 
 November 30: “OpenAI Tells Researchers to Steer Clear of Cryptography-Breaking Math” 
 On November 30, 2026, Stephanie Palazzolo and Amir Efrati published this gem in The Information . 
 
 OpenAI Chief Research Officer Mark Chen recently told researchers at the ChatGPT maker to stop using the company’s AI to solve mathematical or algorithmic problems that might break cryptography, &hellip;
Chen told employees the company needed to “tread carefully,” as a breakthrough involving encryption could “melt the internet” even more than recent vulnerabilities that numerous websites have scrambled to fix,
He warned researchers about using AI, including models available only to OpenAI employees, to conduct research in fields important to protecting information, including integer factorization , discrete logarithms , lattice problems and Boolean satisfiability &hellip; 
 
 (Emphasis mine) 
 December 2: Matthew Prince weighs in and makes us more scared 
 
 Figure 1. Matthew Prince, Cloudflare’s co-founder and CEO. ( source ) 

 You caught the juicy part, right? “…maybe more appropriately called post-AI…standards” . 
 We were promised a quantum apocalypse. Instead, AI showed up and marked 2^128 down to 2^64. Some restrictions may apply. 
 December 2: The internet piles on 
 All your internet friends issue the same joint statement on post-quantum cryptography: Anthropic , OpenAI , Google , Amazon , and Cloudflare . 
 How cute . They’re really on the same page for once. 
 December 3: Bruce Schneier tries to calm us down and somehow makes it worse 
 In his post on the NSA advisory , Bruce pulls together a few reassuring updates. Then he adds this: 
 
 I just heard from a reliable source that ECC P-256 was broken. (Remember that cryptographers have a different definition of “broken” than normal people do.) I don’t know the details (and they matter), but other things are safe (for now). So that matches the collective hunches of the cryptographers. 
 
 Bruce is entirely correct: there is a big difference between a “big-B Break” and a “little-b break”; see this footnote. 2 
 What does this all point to? 
 What’s coming? 
 You couldn’t have missed the past month’s unrelenting AI progress on Math’s decades-long hard problems. 
 Well, it’s our turn . Any self-imposed pause on crypto research will be temporary. The question is: what structure results? Past vibes were not good: 
 
 In the 1980s, the NSA sought a standing committee for pre-publication/censorship of cryptographic academic manuscripts. 
 In the 1990s, the U.S. treated strong encryption software as a munition, and Phil Zimmermann spent three years under federal investigation after PGP spread overseas. Before the rules eased in 2000 , Phil Karn found the perfect illustration of their absurdity: he could export the book version of Bruce Schneier’s Applied Cryptography , but he needed a license to send the same code on a floppy disk . 
 
 The new joint announcements seem like good news. They point to a pragmatic relationship between the NSA and the AI community. But they still admit potential self-censorship/throttling between the two. We’ll see. 
 Specific to the past week 
 I suspect we’re seeing crisis communications ahead of news that’s going to be hard to explain outside the technical community. Whatever the technical details turn out to be, I’d bet on a three-word headline: “AI breaks encryption” . 
 P-256 is the only curve named consistently so far; one anonymous source also named Curve25519 . The question I wonder is: what else do you have to give the attack besides the public key? If the answer is “a pile of signatures from one device,” that’s one story. If it’s “a giant precomputed table we built once,” that’s another. If it’s “nothing, and it works on Curve25519 and pairings too,” head for the bunkers. 
 As Bruce says, “Attacks always get better, they never get worse.” The wildcard? Is AI doing to Cryptography what it’s done to Math: decades of progress in a year or two ? Is this the beginning for us? 
 Appendix 1: Other responses to this conundrum 

 Date (2026) 
 Source 
 Takeaway 

 Dec 2 
 Filippo Valsorda 
 Valsorda reads the advisory as evidence that classical attacks may have weakened P-256 and Curve25519. He urges a faster move to ML-KEM and ML-DSA. 

 Dec 2 
 Nadim Kobeissi / Symbolic Software 
 The NSA dropped P-256 from its suite a decade ago. Its omission alone is weak evidence of a new break. 

 Dec 3 
 Chrome Security Team 
 Chrome plans to distrust P-256 CA keys on March 15, 2027. It also encourages sites to replace their own P-256 keys. 

 Dec 3 
 UK NCSC briefing, via The Record 
 The NCSC confirmed a separate discovery affecting cryptography already in use. It distinguished that finding from Anthropic’s published lattice research and did not name the affected algorithms. 

 Dec 3 
 Let&rsquo;s Encrypt 
 Let’s Encrypt recommends P-384 and RSA-3072 as client defaults and aims to offer ML-DSA Merkle Tree Certificates in early February 2027. 

 Dec 3 
 NBC News, via Yahoo 
 An anonymous source named both P-256 and Curve25519, saying the research shortened the expected timeline for attacks. 

 Dec 3 
 Steven Bellovin 
 Some national-security secrets must stay secret for 75 years. That helps explain the NSA&rsquo;s urgency even while attack costs remain unknown. 

 Dec 3 
 OpenSSH 
 OpenSSH changed the default for new keys generated by ssh-keygen from Ed25519 to ECDSA on P-384. 

 Dec 4 
 Nick Rogers 
 Rogers identifies roughly 256-bit subgroup orders as a common thread. His estimate of 2^64 to 2^85 operations is conjectural. 

 Appendix 2: While the NSA was futzing around, the tech industry shipped 
 Hybrids everywhere . Companies shipped them early and kept updating them as the field evolved. 

 When 
 System 
 Hybrid deployed 

 2021–25 
 OpenSSH / GitHub 
 OpenSSH shipped X25519 + NTRU Prime in 2021, made it the default in 2022, and switched the default to X25519 + ML-KEM-768 in 2025. GitHub deployed the NTRU Prime hybrid in 2025. 

 2022–26 
 Cloudflare, Chrome, Firefox 
 Hybrid TLS became a Cloudflare default in 2022 and a browser default in 2024. By 2026, hybrid ML-KEM protected about 70% of browser traffic reaching Cloudflare . 

 2022–26 
 AWS 
 KMS and ACM offered opt-in ECDH + Kyber, BIKE, or SIKE in 2022. ECDH + ML-KEM later reached S3, IAM, and CloudFront. 

 2022–25 
 Mullvad VPN 
 Added a PQ-derived preshared key to WireGuard. The 2022 beta became a desktop default by 2025, using Classic McEliece + ML-KEM. 

 2023, 2025 
 Signal 
 PQXDH combined X25519 + Kyber for new chats in 2023. The Triple Ratchet rollout added PQ rekeying during conversations in 2025. 

 Mar 2024 
 Apple iMessage 
 PQ3 shipped in iOS 17.4 with P-256 + Kyber-1024 at setup and Kyber-768 for periodic rekeying. Authentication remained ECDSA. 

 By May 2024 
 Meta 
 X25519 + Kyber protected most internal service traffic. 

 May 2024 
 Zoom Meetings 
 Shipped X25519 + Kyber768 for end-to-end encrypted meetings when all participants used compatible clients. 

 AI Disclosure 
 I wrote all the words. 
 AI was used to help locate references, to check facts, and to assemble the Appendix tables. I used AI for light editing (typos, word choice, tighter phrasing). 
 The conclusions (correct, stupid, or brilliant) are mine alone. 

 And why does P-384 seem to be holding up? Koblitz and Menezes were asking a version of that question in 2015 .&#160; &#x21a9;&#xfe0e; 

 He’s absolutely right about distinguishing the specifics of a “break”: 
 
 A little-b “break” might cut work from 2^128 operations to 2^98 . That’s a billionfold speedup. It’s bad , but it still leaves us time to move to something better. Hopefully. 
 A big-B “Break” is like what happened to the SIKE PQ candidate. It was designed at the highest NIST quantum computer resistance level (~ 2^256 ), but apparently nobody told the laptop that broke it in 2 hours . 
 
&#160; &#x21a9;&#xfe0e;

## HN discussion highlights (item 50775795, 339pts)

# HN 50775795 (341 pts) Yes, P-256 is probably cooked

[gxs] Yeah and now that you mention it it sort of makes sense A lot of encryption is based on assumptions and some of those assumptions are very resource consuming to test - be it additional research into alternative algorithms / approaches or some form of brute forcing. Where in the past that type of research would have been less valuable and/or progressed too slowly for humans to tackle because of the perceived payoff, now that you have something that can go through and thoroughly test those assumptions it makes sense that it’s finding them. After all, it’s relentless, doesn’t tire, and your only constraint is how deep your pockets are Add that to whatever other novel approaches it’s found that 

[ytxm] I think ignoring details of individual incidents, the rate and breadth of incidents occurring is the bigger concern. I just hope by the end of this we can still use pre-AI hardware in some form without having to scrap it all. When cometh the next influx of CPU bugs after AI is applied to that domain? It's quite practical by now to make jokes about smart toasters modulating their relays to hack nearby smart TVs and whatnot. So many fixed function wireless devices turning out to be SDRs after a few hours of Clauding, etc. Straight out of Battlestar Galactica. A great time to be writing scifi!

[steinwinde] Can I ask... > OpenAI Chief Research Officer Mark Chen recently told researchers at the ChatGPT maker to stop using the company’s AI to solve mathematical or algorithmic problems that might break cryptography, … You seem to accept the explanation that OpenAI doesn't want to find more holes in currently employed encryption, which could have all sorts of detrimental implications. As such this doesn't make much sense to me, because China and others will catch up in the next months anyway. Is it not more likely that they are obliged to leave this work to the NSA, which (with its armee of mathematicians) probably has access to SOA internal models of the leading AI companies and is well aware of s

[charlieyu1] Maybe we should never rely on 128-bit security anyway. 2^128 always feels dangerously close to be breakable

[layer8] Breaking 85 bits is estimated at roughly $100 million in energy cost: https://www.johndcook.com/blog/2026/12/05/dlp-attack/ . 128 bits would be almost 9 trillion that amount. Give and take a few orders of magnitude, it’s probably fine for the time being.

[marcosdumay] That's the rationale for using 128 bits when 80 should be more than enough. Anyway, the minimum recommended for RSA was expected to have 1k-bit initially. I do think in classical asymmetric algorithms 256-bit levels are cheap enough to use everywhere, but it's hard to talk about general rules. (As in, I have little problem with 128-bit symmetric algorithms; 256-bit post-quantum is probably way too expensive for most things...)

[tntxtnt] Breakable by whom? By an average person with a PC or by a billionaire who want to waste $100 million to "break" into an average person with $1000 in bank account? If you want to impersonate me just give me $50 million, don't need to "break" anything. Even if it's Satoshi's wallet which might worth billions but when it's "cracked" no one will trust or use bitcoin anymore so it basically worths nothing. Good luck spending $100 mil to get back maybe $10 mil.

[anotherhue] The most important questions, as ever, are what did they know and when did they know it? We may just be the last to know.

[dragontamer] If P-384 is still safe and if NSA still recommends RSA 2k for legacy applications, this is a "little b" break. EDIT: the most surprising thing about this, that made me feel like the whole thing was fake, was that RSA 2k is sorta fine but ECC 256-bit was killed off. What kind of new math would kill ECC 256 but not RSA 2048? But the evidence really is pointing more and more towards an Elliptical Curve specific little-b break. Highly unexpected but everyone's reactions matches to this evidence.

[int08h] The "A Riddle Wrapped in an Enigma" paper (Koblitz/Menezes 2015), page 11 has and intriguing hint: <quote> 3.2. Does the NSA have a cube-root algorithm for finding elliptic curve discrete logs? The question arose when the NSA dropped P-256 from Suite B, leaving only P-384. If solving the elliptic curve discrete logarithm problem in a group of order n takes roughly the square root of n operations, then P-256 provides 128 bits of security. If it takes only the cube root of n operations, then P-384 would be needed for the same 128 bits of security. At Asiacrypt 2013, Bernstein and Lange presented an algorithm that could solve a discrete log in about n^(1/3) operations after an initial precomput

[fchicken] > But the evidence really is pointing more and more towards an Elliptical Curve specific little-b break. Highly unexpected but everyone's reactions matches to this evidence. So is Monero cooked?

[chasil] DJB's published opinion of P-384 is that it is unsafe (it fails in his categories of rigidity, Montgomery ladder/isomorphism, completeness, and indistinguishability). https://safecurves.cr.yp.to/ https://crypto.stackexchange.com/questions/117500/curve-comp... He has a higher opinion of P-521, to which I would personally defer. http://blog.cr.yp.to/20140323-ecdsa.html "To be fair I should mention that there's one standard NIST curve using a nice prime, namely 2^521 – 1; but the sheer size of this prime makes it much slower than NIST P-256."

[ls65536] > What kind of new math would kill ECC 256 but not RSA 2048? The "hard problem" that underlies ECC's security is the elliptic curve discrete logarithm problem (ECDLP), while RSA's is integer factorization. Mathematically, they're distinct problems, so it's entirely plausible that there can be a breakthrough in one without there being any impact on the other.

[zarzavat] > What kind of new math would kill ECC 256 but not RSA 2048 Historically ECC has been resistant to the techniques that work best for RSA. The two problems are related but only distantly. This has allowed ECC to be deployed with much smaller key sizes compared to RSA for the same security level. It seems that humanity did a good job optimizing the algorithms for integer factorization but we missed something with elliptic curve discrete log and deployed too small ECC, perhaps.