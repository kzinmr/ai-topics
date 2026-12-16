---
title: "Introducing Pwned Rewind: Your Data Breach History in Review"
url: "https://www.troyhunt.com/introducing-pwned-rewind-your-data-breach-history-in-review/"
fetched_at: 2026-12-16T10:00:54.979925+00:00
source: "troyhunt.com"
tags: [blog, raw]
---

# Introducing Pwned Rewind: Your Data Breach History in Review

Source: https://www.troyhunt.com/introducing-pwned-rewind-your-data-breach-history-in-review/

I found my Spotify "Wrapped" review of 2026 kinda interesting. The Duolingo equivalent was also pretty neat. But given the current unprecedented climate of data breaches, where's my Have I Been Pwned version? Pondering this right as ChatGPT Astra 6.3 dropped and people started building (even more) amazing things with a few prompts, I decided to just get on and build it. Ok, have the AI build it, and here it is:
But a static image would never do it justice,
so here's a link to run the entire Rewind for one of my own email addresses
. Depending on how many breaches you've been in and when they occurred, you'll get a different timeline highlighting different things. You can easily run your own via the button we've just dropped in after
searching on the main HIBP website
:
And that's pretty much it - your pwned history rewound!
Techie Bits
If you want to skip my explainer,
everything is open source and available on GitHub
. Delve through what's there, and you'll see the way we pass the context of the breaches to show from the main site to Rewind is by representing each incident as a partial hash and base64 encoding it. What that means is that we're only passing over a list of breaches; there's no PII (such as an email address) sent to Rewind. And because it appears after the hash fragment in the URL, the list is never sent to the server and always just remains in the browser.
Speaking of the server, this is a static website served by Cloudflare Pages. Processing happens entirely on the client by pulling down
the total list of breaches from the HIBP API
and then matching them to the encoded list passed in the URL.
Here's a Copilot explainer:
That means you can share a Rewind URL that shows your breach history without disclosing your email address. That does, of course, show which breaches you've been in, so don't share it if that's a problem for you. Breaches flagged as
sensitive
never appear in public results so should also never end up in a Rewind link, but if someone reconstructs the URL and manually adds them in, they'll be filtered out before the Rewind plays anyway.
Building Rewind was just a fun little exercise to try and add a bit more interest to the way data breaches are presented at a time where everyone is talking about them. I don't know if it'll stick around after Xmas, we'll see what the feedback is like. Feel free to open issues or submit PRs in the repo too if you have any brilliant ideas. I've built all this with GitHub Copilot on Astra 6.3, but at the rate things are changing, there'll probably be an even better approach by the time you read this. Until then, have some fun with it, and I hope you enjoy this little project.
