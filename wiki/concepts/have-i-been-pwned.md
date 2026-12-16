---
title: "Have I Been Pwned"
type: concept
aliases:
  - have-i-been-pwned
  - HIBP
created: 2026-04-25
updated: 2026-12-16
tags:
  - concept
  - data-breach
  - privacy
  - security
  - developer-tooling
sources:
  - raw/articles/troyhunt.com--introducing-pwned-rewind-your-data-breach-history-in-review--28ca03b7.md
status: active
---

# Have I Been Pwned (HIBP)

**Have I Been Pwned** is Troy Hunt's breach-notification service: it aggregates confirmed data-breach datasets and lets anyone check whether an email address (or, via the k-anonymity password search, a password) appears in them. It is the de-facto public utility for breach *awareness* — referenced by browsers, password managers, and incident-response tooling — and, unusually for a public-interest service, is run with near-total operational transparency by [[entities/troy-hunt]].

## What it is

- **Breach search**: query an email address against a corpus of verified breaches; each incident carries the data classes exposed, the breach date, and a verification trail.
- **Password search**: the "Pwned Passwords" corpus, queried via k-anonymity (range queries on SHA-1 prefixes) so the plaintext password never leaves the client.
- **Sensitive-class separation**: breaches flagged *sensitive* (e.g. adult services, health, political affiliation) are excluded from public search results and require authenticated ownership proof — the classification framework is driven by Hunt's [[concepts/gdpr]] reading.
- **API-first**: the same data is available programmatically, which is what makes HIBP an upstream dependency for other products rather than only a website.

## Design notes worth copying: Pwned Rewind (Dec 16, 2026)

Hunt shipped a Spotify-Wrapped-style "Pwned Rewind" — an animated personal breach-history timeline — as a deliberately small side project, and published the interesting part: **how to hand breach context to a client app without ever shipping PII**.

- The main HIBP site encodes the list of breaches for an address as **partial hashes, base64-encoded**, and passes that list to Rewind **after the URL hash fragment**. Consequences: no email address is transmitted to the Rewind app, and because everything after `#` is never sent to a server, the breach list itself stays in the browser.
- Rewind is a **fully static site on Cloudflare Pages**; all processing happens client-side by pulling the full breach list from the HIBP API and joining it against the encoded URL payload.
- Sharing a Rewind URL therefore reveals **which breaches you were in** without revealing **who you are** — Hunt states the tradeoff explicitly rather than pretending it is free ("don't share it if that's a problem for you").
- **Defence in depth on the sensitive class**: sensitive breaches never appear in public results, and are *additionally* filtered out at render time in case someone hand-crafts a URL that includes them.
- Built with **GitHub Copilot on Astra 6.3**, open-sourced on GitHub, and explicitly framed as disposable ("I don't know if it'll stick around after Xmas") — a good example of Hunt's "AI as transformative tool, not replacement" posture: AI collapses the cost of an exploratory presentation layer on an existing data asset.

The privacy pattern (hash-encoded context in the URL fragment, static client-only rendering, server-side corpus joined client-side) generalises to any service that wants to let users *show* something derived from their private data without exposing the identifier it was derived from.

## Operational posture

- **Weekly public reporting** on HIBP's technical and business operations (the "Weekly Update" series) — costs, incidents, load, and process decisions are published, making the service's economics inspectable. See [[entities/troy-hunt]].
- **Breach verification methodology** is published rather than asserted — see [[concepts/breach-disclosure]] for Hunt's critique of how badly organizations handle the disclosure side.
- **2026 priority shift**: Hunt announced HIBP being built "AI/SI first" (Weekly Update 526, Oct 2026), re-orienting operating priorities toward AI and security-intelligence work.
- Relevance spikes with the breach climate: the December 2026 ARTEX wave (see [[concepts/agentic-attack-platforms]]) is exactly the kind of period in which HIBP traffic and the "why am I in all these breaches" question surge.

## Related Pages

- [[entities/troy-hunt]] — creator and operator
- [[entities/_index]]
- [[concepts/data-breach]] — the underlying phenomenon
- [[concepts/breach-disclosure]] — the accountability side Hunt keeps pushing on
- [[concepts/gdpr]] — basis for sensitive-breach classification
- [[concepts/credential-stuffing]] — why bulk leaked credentials get reused at scale
- [[concepts/privacy-ethics]] — universal-privacy stance behind serving stigmatized breach classes
- [[concepts/agentic-attack-platforms]] — the current driver of breach volume

## Sources

- [[raw/articles/troyhunt.com--introducing-pwned-rewind-your-data-breach-history-in-review]] — Troy Hunt, "Introducing Pwned Rewind" (Dec 16, 2026)
