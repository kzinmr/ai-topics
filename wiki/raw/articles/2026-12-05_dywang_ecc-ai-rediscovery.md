---
title: Did AI rediscover a cryptographic attack NSA had known since 2015?
source: https://an.dywa.ng/ecc.html
hn: https://news.ycombinator.com/item?id=50762585
published: 2026-12-04
ingested: 2026-12-05
sha256: 825582ac94de91f648a4812ba777142f8f27cb9f880149835c98d336282bcb09
---

Did AI rediscover a cryptographic attack NSA had known since 2015? 

 Home 
 Did AI rediscover a cryptographic attack NSA had known since 2015? 

 2026-12-04 

 The NSA announced “recent discoveries that impact the security of some cryptographic systems currently in use” 1 , namely elliptic curve cryptography (ECC) 2 3 . This discovery is separate from the galactic quantum attack 4 on module lattice post-quantum cryptography (PQC) on Monday, and it does not affect RSA 5 . 

 I suspect the Recent Discovery is not new, but a rediscovery. There has been speculation that NSA had known of a weakness in ECC since 2015 at the latest, which allowed for expensive but feasible attacks on 256-bit curves 6 . This weakness can no longer be kept secret due to LLMs having demonstrated the ability to reproduce it, which makes the risk of continued public use of 256-bit curves outweigh its surveillance benefits to the agencies. 

 Unfortunately, 256-bit curves, Curve25519 in particular, are/were the default in Chrome, Firefox, WireGuard, Signal, WhatsApp and everywhere for a long time. The implication of this theory is that Five Eyes could have the capability to perform targeted decryption on captured internet traffic 7 . 

 Dropping P-256 in 2015 

 It’s most interesting to look at what haven’t been affected by the Recent Discovery. The NSA advisory says: 

 Enabling PQC settings where available; otherwise configure to the strongest approved classical options. See the Appendix for CNSA 1.0-approved algorithms. 8 

 CNSA 1.0 was NSA’s list of algorithms approved for use on information up to TOP SECRET. Released in 2015, it’s ancient. Somehow the cryptographic bombshell didn’t hurt these algorithms, they are still fine in the interim, even if Chinese models find the same Recent Discovery in a few months. 

 Here are the asymmetric algorithms in CNSA 1.0: 

 Algorithm 
 Minimum security level 9 

 Elliptic Curve DSA 
 192 bits (P-384) 

 Elliptic Curve DH 
 192 bits (P-384) 

 Modular exponentiation DH 
 128 bits (3072-bit modulus) 

 RSA 
 128 bits (3072-bit modulus) 

 Elliptic curves got singled out as needing 192 bits of security while modular exponentiation DH (which also relies on the hardness of discrete logarithm) and RSA got a pass with 128 bits. The previous version of the approved list, Suite B, had P-256 which “mysteriously vanished” 10 and RSA was added back by surprise. In 2017 NIST announced intentions 11 to standardise the 128-bit security level Curve25519 for US government use in alignment with commercial/open-source adoption. This did not materialise. 

 If the NSA were informed of a surprise practical elliptic curve attack a few weeks ago, how could they be so sure this attack won’t be optimised (as new attacks tend to) to break 384-bit or bigger curves imminently? Why would Chrome drop P-256 certificates only 3 , instead of making CAs move to RSA if PQC is not possible, when it costs the same to switch from P-256 to P-384 vs RSA-3072? My bet is that the Recent Discovery is not a surprise to the NSA. It’s something they’ve known about for years, and they’re confident it will not scale to 384-bit curves. 

 Statement to vendors 

 Also in 2015, the NSA told its vendors who were still using RSA to not bother with moving to ECC and instead wait for PQC. 

 For those partners and vendors that have not yet made the transition to Suite B elliptic curve algorithms, we recommend not making a significant expenditure to do so at this point but instead to prepare for the upcoming quantum resistant algorithm transition. 

 […] 

 Unfortunately, the growth of elliptic curve use has bumped up against the fact of continued progress in the research on quantum computing, which has made it clear that elliptic curve cryptography is not the long term solution many once hoped it would be. 12 

 And they brought RSA (already considered legacy) back to make it kosher for vendors to not move to ECC: 

 Since that time NSA has come to appreciate that some of these legacy systems will be around for much longer than we had planned. 13 

 This does not compute. While breaking ECC is estimated to require fewer qubits than RSA 14 , neither was remotely obtainable in 2015. If quantum computers were a real threat, why allow DH? Why add RSA back? Again, the only explanation is that there’s something about elliptic curves in particular NSA was worried about, and wanted to nudge vendors away from it. 

 Opposition to ECC & PQC hybrids 

 During the IETF’s standardisation of application-level PQC protocols, there had been some drama around (already widely accepted) hybrid schemes which use both ECC and module lattice PQC. On the surface, this is a no-brainer: if the brand-new PQC algorithm fails (which happened to SIKE ), we still have ECC to fall back on. 

 The NSA and GCHQ strongly resisted hybrid schemes, saying they will only buy software and hardware that supports solo-PQC, and possibly manipulated the standardisation process to push through a solo-PQC standard 15 . Their arguments against hybrids were they’re complicated to implement and less efficient 16 , which do not make sense given how simple and efficient ECC is compared to PQC, any cost is marginal but the upsides are massive. This has led to speculation that the real reason against hybrids was that they secretly know or anticipate module lattice PQC to be weak. 

 But now we know Anthropic’s galactic quantum attack on modular lattice PQC 4 is the best a frontier LLM can do, and I believe as of November 2026 an LLM is capable of producing all maths results humans have ever discovered , so it’s unlikely that NSA knew something Anthropic couldn’t find. 

 This leaves the possibility that Anthropic/OpenAI had found a better attack on PQC than what they’ve published, but the NSA issued a gag order. This would be extremely foolish because there are no maths secrets anymore . It’ll only be a matter of months to a year before a Chinese model finds the same result and use it against the civilian sector of Five Eyes. LLMs have changed the calculus of secrecy so drastically, that I think we have to take NSA’s word on cryptanalysis results including the lack thereof. 

 There is another explanation for NSA’s opposition to hybrids: that they knew ECC is weak and there’s no point bothering with it anymore. I suppose they could’ve opposed only X25519 hybrid but allowed P-384, but maybe they were worried about leaking too much information. 

 https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/   ↩ 

 https://words.filippo.io/nsa-advisory/   ↩ 

 https://blog.google/security/keeping-https-connections-safe-in-chrome/   ↩   ↩ 2 

 https://cirg.org/statements/1/   ↩   ↩ 2 

 https://www.ft.com/content/319cf763-44ce-4597-bfd6-518d73038f39   ↩ 

 Alfred Menezes who co-authored 10 suspect the same https://lnkd.in/p/efyAh_xy   ↩ 

 Under BULLRUN Five Eyes had the capability to perform live decryption, but presumably this was only achievable back when everyone was using long-lived public keys with no forward secrecy. With ECDH you have to perform a full attack each session. 10 speculates a 2 84 attack on Curve25519 which can only be done on high-value targets.  ↩ 

 https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF   ↩ 

 Elliptic curves with 256-bit key size have 128-bit security level assuming the n 1/3 attack in 10 doesn’t exist  ↩ 

 https://eprint.iacr.org/2015/1018.pdf   ↩   ↩ 2   ↩ 3   ↩ 4 

 https://csrc.nist.rip/News/2017/Transition-Plans-for-Key-Establishment-Schemes   ↩ 

 https://web.archive.org/web/20151123081120/https://www.nsa.gov/ia/programs/suiteb_cryptography/   ↩ 

 https://cryptome.org/2016/01/CNSA-Suite-and-Quantum-Computing-FAQ.pdf   ↩ 

 https://www.microsoft.com/en-us/research/wp-content/uploads/2017/09/1706.06752.pdf   ↩ 

 https://blog.cr.yp.to/20251004-weakened.html   ↩ 

 https://blog.cr.yp.to/20240102-hybrid.html   ↩


## HN discussion highlights

[IanCal] I can't map what I see to search very well, it's a very convoluted path between the two. Also, unless this was published somewhere, search doesn't help with rediscovery.

[ysleepy] I had the same thought in the context of the anti-hybrid push by nist/nsa combined with the current doubt abiut 256bit curves. They're always shfity. Either pushing backdoored crypto or protecting some kind of advantage. Instead of actually working with the open community.

[tptacek] There is no "anti-hybrid push". NSA believes hybrids to be silly and pointless, and NSA is the source of authority for USG IT. The USG is one of the largest IT shops in the world. The "push" was for a code point that allows USG IT to use non-hybrid MLKEM. Virtually everyone else is using hybrids. Note that the current advisory makes adverse inferences about this even more complicated and implausible! If it's an attack NSA already knows about, or now knows applies to sub-192-bit curves, then hybr

[dimator] If backdoors are introduced by design, why in the world does NSA think that other countries and their armies of crypto PhDs won't find them too? There must be some reasoning to what NSA is doing, but I don't understand it.

[tptacek] There is no such thing as a legally binding "gag order" on non-nuclear secrets; NSA has no mechanism to "gag" a frontier lab about cryptography releases, though there's obviously lots of social and commercial pressure they can exert.

[tgv] Wikipedia seems to disagree: https://en.wikipedia.org/wiki/Gag_order#United_States . Guantanamo Bay, anyone?

[showerst] I'm not saying they did, but couldn't the US government have agreements in place with Ant/OpenAI that make them subject to the Espionage act, like any other vendor that processes of classified information? That would be a legally binding 'gag'.

[notRobot] Not quite true. Legally binding gag orders, suppression orders, and confidentiality rules apply to plenty of non-nuclear secrets. https://en.wikipedia.org/wiki/Gag_order

[redwood] That really true? Are you sure that there is an argument to be made that emergency powers could leverage the nuclear association you describe through the argument that breaking worldwide encryption would also mean breaking nuclear sec?

[quotemstr] The constitutionality of the nuclear case is dubious as well. The government has no authority in any domain whatsoever to prevent the disclosure of scientific and mathematical facts.
