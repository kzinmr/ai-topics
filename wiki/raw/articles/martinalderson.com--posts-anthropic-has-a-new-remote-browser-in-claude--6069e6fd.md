---
title: "Anthropic has a new remote browser in Claude"
url: "https://martinalderson.com/posts/anthropic-has-a-new-remote-browser-in-claude/?utm_source=rss&utm_medium=rss&utm_campaign=feed"
fetched_at: 2026-12-17T10:00:45.279928+00:00
source: "martinalderson.com"
tags: [blog, raw]
---

# Anthropic has a new remote browser in Claude

Source: https://martinalderson.com/posts/anthropic-has-a-new-remote-browser-in-claude/?utm_source=rss&utm_medium=rss&utm_campaign=feed

I just noticed Claude has quietly gained its own remote browser, complete with a tool that lets it sign in to sites with your username and password. It joins ChatGPT, which has had a
similar cloud browser
for a few months now. Combined with OpenAI's Skydive launch, I suspect 2027 is going to be the year agents start doing real work on the web on our behalf.
But there's a problem. To most websites, your customer's agent looks exactly like a scraper or an attacker, and a lot of sites are going to end up blocking their best customers without realising it.
Claude's new browser
I noticed in the past day or two that Claude now has a remote browser option. It looks like it's been
rolling out gradually
as a beta on the Pro, Max and Ultra plans, and has only just reached my account. Previously, Claude would nag you to connect your
real
Chrome browser and run commands via it, but now you don't need that.
It looks like a pretty standard Linux Chrome browser, with the tools matching roughly what Playwright offers (but no arbitrary JS execution that I can see), but with one twist.
browser_form_request
A really interesting tool it has is the
browser_form_request
tool that allows Claude to sign in with your own username and password. Anthropic says the agent doesn't see the password, though their own docs say not to rely on it entirely.
Claude's current system prompt tells it not to fill in credit card details, but it's easy to see how this could proxy real payment details.
Browser use is going to grow spectacularly
It feels over the past year that browser use - an agent controlling a real web browser - has got good enough that it can handle nearly any task without issues. I've actually been using my own CLI I built for this, as I really dislike Claude in Chrome's user experience creating separate tab groups.
But browser use in general is incredibly useful with interacting with systems that don't have APIs (or you use infrequently enough that setting up an API/MCP is not worth it).
A classic example is using it to find receipts and invoices and entering them into an accounting system. Anyone that has to do this knows how soul destroying it is clicking through dozens of websites and then trying to enter them with metadata and PDF receipts on some clunky legacy system for expenses or tax purposes. Agents are amazingly good at this now and turn a task most of us probably put off into a trivial prompt.
OpenAI just also launched their
Skydive
tool which allows ChatGPT to control your entire Mac, with impressive results. I haven't had chance to test it out yet being in the UK, but this combination of very fast LLM
and
driving a "standard" computer or browser is clearly getting a lot of traction.
This is going to break a lot of stuff
The problem really is though - much like how agents broke traditional corporate IT models - many security/scraping protections are going to really get in the way of this.
For example, currently it looks to me like Claude's remote browsers are entirely based in US GCP datacentres.
Many
websites fire security alerts when your IP changes; and especially when your IP changes to a different country. So you can easily see that a user might flip between a (say) UK and US IP address rapidly (with them browsing your website on their computer, and asking Claude to do changes at the same time). To most websites, that looks extremely odd, meaning the user has either been compromised - or at best is using a VPN on one device.
Either of these generally result in sessions being logged out, and additional security measures being applied. This is clearly going to result in an
awful
user experience for your users.
Equally; many sites have started adding
aggressive
bot protection to avoid being overloaded with scrapers. But these
same
bot protections are now going to start firing on your
real
users. And even worse, your users often won't notice, especially on ecommerce based flows. The LLM will just bail on sites that block it, and find someone else who
doesn't
block them, with your customers going elsewhere, to a provider that
doesn't
block them.
A case in point for this - nearly
every
hotel booking website I checked recently doing some research completely blocks "automated" browsers. This includes both the big OTAs (Booking.com, Expedia, etc),
and
hotels' own "direct" booking pages, provided by a smorgasbord of large and small providers.
Clearly they don't want their pricing information scraped. But increasingly your
real
users are going to want to book via an automated browser, which looks identical to a "scraping bot" browser.
And the labs know this. OpenAI's own help docs for its cloud browser say that some sites block automated agents - and suggest users try another website.
My recommendations
I think product and marketing teams need to really rethink their approach to blocking automated browsers, especially in B2C and ecommerce style flows.
If teams are blocking them because they simply can't handle the load, then you need to really think about how you can optimise the serving speed of your website so you
can
- using mostly static pages served off a CDN, for example.
But if teams are blocking because they don't want (for example) pricing data to be scraped, there needs to be a serious conversation about the commercial trade offs of this. You
cannot
assume that automated browsers are not real users now. And I suspect this change is going to happen very rapidly, as the frontier labs roll out tools like Anthropic has here. Are you willing to block an increasing amount of real traffic just because you don't want your already public data scraped?
There is a proposed fix here -
Web Bot Auth
, where agents cryptographically sign their requests so sites can tell a real user's agent from a scraper. But it's very new and still an IETF draft, and it's up in the air whether it'll actually keep scrapers out - nothing stops a scraper signing its own requests too. I also have serious concerns about a web where only the frontier labs' agents get to browse freely - though that's a point for a different post.
Then on the B2B/SaaS side of things, the same applies - though arguably easier to push back as users are likely more sticky. But I think those that go out of their way to make
real users'
lives difficult with bot protection will see increased churn and unhappy customers over time, plus agents skipping your product if it can't visit it on the user's behalf - hurting signups.
If I was running product at a B2C or SaaS company, I'd want answers to three questions in the new year:
What happens today when a customer's agent tries to buy from us, or sign up? Actually try it with Claude and ChatGPT - you might be surprised.
Are we relying on IP address changes to flag compromised sessions? If so, that signal is about to get a lot noisier.
Is our bot protection actually stopping fraud, or just stopping traffic? Credential stuffing and card testing are real problems, but blanket "block all automation" rules are a blunt instrument.
If 2027 really is the year of computer use, the sites that work well with agents are going to quietly pick up customers from the ones that don't. And most of them won't notice until it shows up in their conversion numbers.
