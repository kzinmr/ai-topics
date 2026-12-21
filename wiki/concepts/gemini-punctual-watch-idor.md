---
title: "Gemini Punctual watch IDOR (chat-title live feed, $31,337)"
type: concept
created: 2026-12-21
updated: 2026-12-21
confidence: high
tags:
  - google
  - gemini
  - vulnerability
  - privacy
  - data-exposure
  - security-research
  - hn-popular
sources:
  - raw/articles/2026-12-21_paul-koeck-gemini-punctual-chat-titles-idor.md
related:
  - "[[concepts/data-breach]]"
  - "[[entities/google]]"
---

# Gemini Punctual watch IDOR (chat-title live feed, $31,337)

Security researcher Paul Koeck (Vienna) showed that **anyone, with no Google account, no cookies, and no user ID**, could receive a live stream of every Gemini user's chat titles — four HTTP requests to Google's **Punctual** push-notification service. Reported Sep 7, 2026; fixed Nov 19; reward $31,337 confirmed Dec 3; published Dec 19, 2026 (HN 50980867, 794 pts).

## Mechanism

- Long-running Gemini tasks push completion updates to browsers via Punctual: the client registers a "watch" matching a prefix of an **object path** (a list of typed values), and Punctual streams matching change events.
- The user's own user ID sits inside the matched object path — but it is a **matching field, not an access control**. Koeck simply omitted the account filter; the watch opened and foreign chat-title events streamed in. Repeating fully signed out changed nothing.
- Punctual's per-object ownership check *worked* (requesting private objects signed out returns `[16] UNAUTHENTICATED`) — but Gemini had registered per-user notification objects with owner **`is_public`**. The failure is a tenant's metadata choice over a shared infrastructure service, not a broken auth layer.

## Why titles matter

Titles are short but chained they are revealing: the writeup's own demo follows one user's titles — "Vienna to Zurich by Train" → "Zurich Salary After Tax" → "Notice Period in Austria" — reconstructing a job change in progress. HN adds the categories: competitor job searches, health anxieties ("Does X mean cancer?"), manager complaints, private-detective lookups (yuvalr1); jacquesm invokes the AOL search-queries scandal as precedent for inferring lives from fragments. This is the same inference surface as telemetry-style exposures, one layer up the stack.

## Assessment

- Fix verified by the researcher with the original test; disclosure timeline is unusually clean (accept in 3 days, fix in 70).
- Generalizable lesson for agent/product platforms: in pub/sub and watch APIs, **the default value of the owner/visibility field is the access control**; path components that look like identifiers (user IDs) invite a false sense of scoping.

## Related

- [[concepts/data-breach]] — exposure class
- [[concepts/ambient-surveillance-privacy-redefinition]] — inference-from-fragments framing
- [[entities/google]] — the affected product surface (gemini.google.com, Punctual, WebChannel)

## Sources

- raw/articles/2026-12-21_paul-koeck-gemini-punctual-chat-titles-idor.md (paul.koeck.dev, Dec 19 2026)
- HN: https://news.ycombinator.com/item?id=50980867
