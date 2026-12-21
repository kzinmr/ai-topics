---
title: "How I Got a Live Feed of Everyone's Gemini Chat Titles (Paul Koeck, $31,337 VRP)"
date: 2026-12-19
type: article
source: https://paul.koeck.dev/writeups/gemini-chat-titles
fetched: 2026-12-21
sha256: cd755dc8109c24fd73192bca68f9d70f8b405260744e4c9fe73407ca8e496796
---

# How I Got a Live Feed of Everyone's Gemini Chat Titles

Source: https://paul.koeck.dev/writeups/gemini-chat-titles (Paul Koeck, Vienna security researcher; published Dec 19, 2026; reward $31,337)

## TL;DR

"If Gemini sent a title update for your chat over this feed, it could show up in my browser. I didn't need your user ID, a link to your chat, or even a Google account."

## The bug

Paul Koeck was doing standard IDOR checks on gemini.google.com. Long-running Gemini tasks push completion updates to the browser via Google's Punctual service: the browser registers a "watch" on an object path (a list of typed values), and Punctual streams matching change events back.

- The watch registration the browser sent contained the user's own user ID as part of the object path used for matching.
- Koeck removed the filter for his own account. The watch opened fine, and updates started arriving for chats that were not his.
- Repeating the same requests fully signed out — no cookies, no OAuth token — produced the same feed.
- The PoC was four HTTP requests: two to set up a Punctual session and open a WebChannel (session token + channel ID, still signed out), one watch registration (where the subscription scope changed), and a separate read request that returned the actual chat titles.
- The access check existed and worked for private objects: asking for private objects while signed out returned `[16] UNAUTHENTICATED`. But Gemini's per-user notifications had their Punctual object owner set to `is_public`. The user ID in the match path did not make the events private.

## What titles leak

[yuvalr1, HN] "find <competitor> available jobs page" "Does X mean cancer?" "I hate my manager, what to do?" "Private detective nearby" — Ideas are endless.

[hn_throwaway_99, HN] The writeup's own example: "If you saw Vienna to Zurich by Train in someone's Gemini sidebar, you might ask when they're going on holiday. Now scroll back up and click Zurich Salary After Tax. Then Notice Period in Austria. ... Same user." — chained titles can reveal a job change in progress. Remember the AOL search scandal, adds jacquesm: that's how much someone could do with a couple of words.

## Disclosure timeline

- Sep 7, 2026 — reported the leak to Google
- Sep 10, 2026 — Google accepted, filed a bug with the product team
- Nov 19, 2026 (70 days) — Google marked the issue fixed
- Nov 28, 2026 — fix confirmed with the original test
- Dec 3, 2026 — Google's Vulnerability Reward Program confirmed the reward ($31,337)
- Dec 12, 2026 — Koeck notified Google of planned publication

## HN discussion highlights (item 50980867, 794pts)

[Shank] can we just pause for a moment and consider why these numbers are not adjusted for the times? This seems relatively low for a very consequential issue that could have been a PR nightmare for Google.

[eraclide] It's not complete chats. How much can someone do with a 5 word title?

[ozim] Reward is symbolic... there's a very thin line between researcher wanting to be compensated and extortionist. (pushed back on by others: sending the FBI for a disclosure is ridiculous)
