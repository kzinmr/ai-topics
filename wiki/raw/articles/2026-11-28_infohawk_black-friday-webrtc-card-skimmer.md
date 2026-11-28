---
title: "Black Friday WebRTC card skimmer on five major e-commerce sites"
source: "https://www.infohawk.com/news/2026-11-27-black-friday-webrtc-skimmer"
hn: "https://news.ycombinator.com/item?id=50668145"
collected: 2026-11-28
type: article
sha256: 7d7664a4f766c67e974b79a581f5bfd50063d2d5490558ccd8efddab9b0c7c8f
---

# Black Friday WebRTC card skimmer on five major e-commerce sites

Source: https://www.infohawk.com/news/2026-11-27-black-friday-webrtc-skimmer
HN: https://news.ycombinator.com/item?id=50668145 (542 points, 280 comments, Nov 27 2026)

## What was found

InfoHawk found a **card-skimming script planted on the online stores of Lascana, Samsonite, American
Tourister, Revolve and FWRD in the week before Black Friday**. After InfoHawk reported to the affected
companies, all five removed it (24 or 25 November) ahead of Black Friday. InfoHawk observed it working
on one site, **Lascana**, where it sent a test card's details to a third party.

The script reportedly captured card number, expiry and security code plus the shopper's name, address,
phone and email, and exfiltrated **as the user typed** — *before* the store checked the payment, so a
card could be taken even if the order was declined or cancelled, and nothing would look wrong to the
shopper. InfoHawk does not know how many, if any, shopper details or credentials were captured across
all five sites.

## Delivery vectors (the part that matters)

| Site | Delivery method | Status |
|---|---|---|
| Lascana (www.lascana.com) | **Altered Quorum\* marketing pixel** | Lascana and Quorum both replied and removed the code on the 24th |
| Samsonite (shop.samsonite.com) | **Edited Seers† cookie-banner setting** | Neither party replied; code removed 24 Nov 14:25 UTC |
| American Tourister (shop.americantourister.com) | **Edited Seers† cookie-banner setting** | code removed |
| Revolve | third-party tag | removed |
| FWRD | third-party tag | removed |

The two named third-party ecosystems — a marketing pixel vendor (Quorum) and a consent-management
platform (Seers) — are the reason the compromise reached five unrelated brands. The cookie-banner
configuration path is notable: the **consent tool itself** became the injection point.

## Exfiltration via WebRTC

The script used **WebRTC** rather than a fetch/XHR to move the data out. InfoHawk's recommended
mitigation is CSP: on every page that takes payment, set a `connect-src` rule listing only the hosts
you use — "Though you should really be setting a `default-src` that only lists `self`."

## HN discussion highlights (item 50668145, 542pts)

[deathanatos] WebRTC is just the exfiltration mechanism. The attack could have used a JSON/AJAX call, or even an img tag.

[afavour] Worth noting that this isn't really anything to do with the technical capabilities of WebRTC, it's just that it's less frequently monitored for nefarious behavior. Same reason they're only targeting mobile devices: harder to detect. No reason this approach couldn't be taken with simple HTTP requests. If you're embedding third party scripts on your site you're always vulnerable.

[deathanatos] From TFA: > On every page that takes payment, set a connect-src rule that lists only the hosts you use. (Though you should really be setting a default-src that only lists `self`.)

[fidotron] I do think it's fair to say if you were inventing WebRTC today the entire P2P and STUN/TURN aspect of it would need to go. (mdns also seems like a technology from a more naive time). The MoQ people are annoying, but in one respect they are right, and that is that having browsers have channels of communication outside of the usually expected HTTP is a recipe for trouble.

[cowlevel] No, you still need P2P for reasonably efficient video chat. Your options are P2P or millions of dollars and god knows the internet doesn't need more centralisation.

[sufianrhazi] Also, WebRTC is really hard to inspect even with devtools. Chrome DevTools just doesn't surface WebRTC connections or data transfer at all. There's just chrome://webrtc-internals/ and chrome://webrtc-logs/ which are very hard to use.

[pimterry] HTTP Toolkit can do it! [...] When you launch an intercepted Chromium there, it injects a browser extension which hooks webrtc and redirects all connections through a MITM for debugging & rewriting.

[lxgr] Sure, skimming card details would never happen via malicious collection scripts exfiltrating their data via plain old XHR over HTTPS...

[stryan] (quoting the report) "This form of attack appears to target mobile devices, and we only saw the server enable the skimmer on checkout pages, so desktop checks and homepage scans would likely not see it" — Finally, the millennial habit of making certain purchases from a desktop computer only pays off.

## Prior art the report cites

The Optimizely breach is the canonical precedent: a compromised third-party product added malicious
code to customers' projects and Optimizely's own servers delivered it to visitors of **178
organizations' sites, including Zoom, the BBC and CNN**, with no change to those sites' own code.
Also cited: Mastercard's digital-skimming guide (Oct 2024), Visa on account-data attacks, and the
**CISA/FBI E-Skimming fact sheet (2020)** — still, per the report, "the clearest government
explainer".

## Notes

- Vendor research report (InfoHawk); the observed-in-the-wild confirmation is limited to one site
  (Lascana) with a test card.
- The AI-relevance is indirect: this run's self-hosting debate (HN 50660180) and the
  "AI-accelerated attack surface" argument both cite this class of attack as the operating-cost side
  of the ledger. See `concepts/ai-assisted-self-hosting-renaissance`.
