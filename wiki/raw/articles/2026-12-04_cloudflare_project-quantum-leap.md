---
title: "Project Quantum Leap: Cloudflare will be fully post-quantum in 2027"
source: https://blog.cloudflare.com/project-quantum-leap/
author: JP Aumasson, Mari Galicer, Sharon Goldberg, John Graham-Cumming (Cloudflare Blog)
published: 2026-12-03
fetched: 2026-12-04
type: article
sha256: dcd6c4e901c67885aa8827e770538e0f4d2e7a1956212b65938776e810ba3821
---

Ten years ago, and just two years after having dramatically improved security on the Internet by rolling out Universal SSL, Cloudflare decided that the future was post-quantum and that, given our scale, we had a responsibility to be part of leading the process of helping build a post-quantum Internet. Our first blog post on post-quantum encryption, announcing open-source post-quantum code, dates to 2017. Four years ago, we allowed our customers to enable post-quantum encrypted TLS on their domains. Three years ago we made post-quantum encryption available to all customers, for free. We've also played a large role in standardizing post-quantum cryptography through Merkle Tree Certificates.

Today, 73% of browser-generated connections to Cloudflare are post-quantum encrypted. Earlier this year we announced we planned to be fully post-quantum by 2029. We are accelerating that plan to complete the work next year, 2027.

When we started upgrading to post-quantum cryptography in 2016, the reason was quantum computers. AI-accelerated research has given us a second reason, and a reason to move faster. Our own analysis of the risk over recent months, and yesterday's joint statement from the National Security Agency, the Cybersecurity and Infrastructure Security Agency, and the Office of the National Cyber Director, have led us to bring the date forward. The joint statement says that new discoveries "impact the security of some cryptography currently in use." Its current assessment is that recent advances "do not present an immediate and widespread threat to that cryptography." It also says the government has further accelerated the move to post-quantum cryptography, and that industry and government need to "expeditiously upgrade our digital infrastructure."

That means moving every system that depends on RSA or elliptic curve cryptography to post-quantum cryptography, two years sooner than we'd planned. In 2019, we began the migration of TLS to post-quantum encryption. In 2022, we started collaborating on redesigning the WebPKI around post-quantum certificates. Today, 73% of human connections to Cloudflare's network use post-quantum encryption. But those connections still use classical certificates to prove who's on the other end.

Encryption protects what you send. Authentication proves who you're talking to. We upgraded encryption first, and that was deliberate. Someone can record encrypted traffic today and store it until they find a way to break it, so traffic that has to stay private for years needs post-quantum encryption now. Authentication is different. Breaking it in the future doesn't expose conversations that have already happened. So authentication could come second, as long as it was done before anyone could break it. AI-accelerated research changed that, and replacing all systems across the Internet could take years. So we're hitting the gas on post-quantum authentication.

Timeline:
- Done by end of 2026: All key system components (like our internal certificate authority) support post-quantum cryptography, unblocking the migration for the rest of the company.
- Q1 2027: Cloudflare is ready to issue post-quantum MTC certificates, to support the WebPKI and our future Certificate Authority.
- Q2 2027: Internal and customer-facing interfaces all support post-quantum JWT tokens and post-quantum encrypted and authenticated TLS and SSH.
- 2027: All Cloudflare products post-quantum.

## HN discussion highlights (item 50744609, 868pts, 430c)

[synack] It's great to see vendors taking this seriously, but I'm worried about too much centralization. If Cloudflare issues all of your certs, proxies all your traffic, controls your DNS and domain registrations… then they are the biggest threat to your security.
[ChemSpider] Their CEO posting "crypto is dead" FUD on X does not inspire confidence. Scaring people as a marketing move? And THIS company is responsible for a large part of Internet infrastructure?
[rkozik1989] The NSA hasn't been storing every bit of encrypted public data in Utah for decades for no reason.
[jasongill] Do you really think that the only use for quantum computers is to break encryption?
[ironborn123] Even ignoring molecular simulations, quantum computers still provide a quadratic speedup using Grover-style algorithms; if one can control the overhead that's not insignificant.
[solyin] Basically we want to give drugs to humans without giving drugs to humans — simple physical simulations aren't simulate-y enough with traditional computing.
