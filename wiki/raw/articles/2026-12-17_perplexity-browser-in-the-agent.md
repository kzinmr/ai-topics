# Perplexity — Browser in the Agent API (announcement)

Source (primary, bot-blocked 403 — reconstructed): https://www.perplexity.ai/hub/blog/introducing-the-browser-in-the-agent-api
HN discussion (98p, 2026-12-15): https://news.ycombinator.com/item?id=50905922

> NOTE: Perplexity blog and r.jina.ai both returned HTTP 403 (Cloudflare bot block). This raw is
> reconstructed from the HN thread (title + OP + 58 top-level commenter summaries) per the
> auth-gated-SPA / HN-thread fallback recipe. Treat as PARTIAL — primary not captured.

## Title
Browser in the Agent API

## What the product is (from OP + commenter summaries)
Perplexity announced a 'Browser in the Agent API' — a hosted headless-browser capability exposed
through the Agent API so that agents can drive a real browser (navigate, click, read, extract) as a
tool, rather than the developer running their own browser infra. Positioned against DIY browser
stacks (Playwright/Puppeteer) and other agent-browser offerings.

## Notable commenter points (paraphrased)


[frabjoused]:
Claude, OpenAI, T3 code, hell even my startups harness can do the same thing already.

[markokevac]:
But none of these is Agent API.

[mritzmann]:
The very first example on the page is the reason why GitHub (and other sites) is constantly overloaded :-/

[spiderfarmer]:
And why the performance of online ads can no longer be trusted.

[fg137]:
Imagine using APIs to get (part of) the same data faster and more efficiently

[xnorswap]:
I just point claude to a ( scoped authenticated )  `gh` client and I assume that's making API calls more efficiently and narrower than page loads.
But what's weird is that, who is this example even aimed at? Who wants to wait 5 minutes for an overview of the daily trending repositories and a pointless read of the npm badge?
It's such a bad demo, I almost thought it was a set-up for what not to do.

[fg137]:
Yes, exactly. At least OpenAI's demo is somewhat real and relevant to the audience, and you can tell they put thoughts into the demo. This demo, on the other hand, feels like it's made up by agent and its only purpose is to burn more tokens

[nanomader]:
This vs codex 'computer use'? Or even better, much faster Skydive! I personally prefer computer use because it uses my personal browser but I guess it all depends on the needs

[dhruv3006]:
GPT-6.2 Sol: our harness 75.1% at $0.60 per task, OpenAI computer use 66.5% at $0.49. Difference: 8.6 ± 1.7 points,
You have compared in Bu Bench - any other benchmarks?

[elijahjohnston]:
Last year, I built a clunkier version of this for a client using browserless, Azure Durable Functions, and the Google Search API. The client had the Google Search query syntax as part of their previous process already, so it fit well. Unfortunately, Google deprecated the API and we were left to go with another 3rd party search vendor.
> A common challenge with search is that finding the right page doesn’t always reveal the information an agent needs.
We encountered this. We were given a hostname/site to keep our search bounded, and we were also tasked with finding as much information we could where outsiders had mentioned that hostname/site. One of the main issues that remained after I left the company was knowing the coverage of information left behind after the grand search was over for a session.
So this tool from Perplexity is cool and gives good direction.

[mrskitch]:
Hey I run browserless! That project sounds interesting if you wanted to share more?

[elijahjohnston]:
Essentially, we built an agent to craft the right search queries, use those search queries to collect a ton of urls from the Search API, use browserless to scrape+screenshot each one, and another agent would analyze the results. At a 500+ url scale via Azure DF.
The user's goal was quite business specific so we were able to set the workflow+instructions fairly deterministically and didn't have need for a model-driven system, whereas, Perplexity here looks like their model is driving things.

[wqtz]:
This company is still around huh? I wonder what is the headcount is right now and who will acquire them. My money is on databricks or google. Google has not made a large acquisition in some time and it would be a ironic PR stunt with Perplexity's offer to buy Chrome. Databricks just like meatgrindsausage companies, so it fits their bill

[tinyhouse]:
Having a browser capability is important. It's not efficient though so long term  it's better if most sites / data providers offer access programmatically.

[cmiles8]:
Honest question, what value add does Perplexity provide now?
The concept of AI-led search and summarization was an amazing new thing when Perplexity started taking it mainstream, but its standard everywhere now.
I just don’t understand the value proposition. They don’t own the search space and Google has decent AI search, don’t make foundation models, don’t make hardware or own compute, and don’t have some special walled off garden with data others don’t have.
Browser led actions also appear doomed to fail as every company is just putting up defenses to block 3rd party AIs from acting on behalf of users (ironically while the CEOs of said companies boast about how much they’re using AI, but I digress).
So it would appear they are just destined to drift into the wasteland of displaced middle-person players as AI consolidation rapidly accelerates in 2027.

[0gs]:
even setting value aside ... where is the revenue? the enterprise, maybe? but yeah i don't get it

[cmiles8]:
We’re still on the tail end of the bubble phase where the cool kids don’t care about boomer concepts like “revenue” and “profit” and “cash flow.”
2027 is looking like when the FO of the startup financial FAFO sets in.

[dofm]:
Ironic that it will come for the boomer (Oracle) first though, isn't it :-)

[bigbadfeline]:
Technically, Larry is  Silent Generation.

[Humans]:
People that listen to Joe Rogan.

[javier123454321]:
Yeah, they were so early that they had a chance to raise capital to become a frontier provider. Complete vertical integration to the hardware stack is the only moat for something like this.

[ggtgggy]:
Zero

[Rabbit504030201]:
https://okara.ai/blog/perplexity-revenue-growth
August 2026 - Reported annualized revenue passes $750 million
(I have no idea how truthful that site is)

[SilverSlash]:
It blows my mind, but I guess there are just so many people on Earth now that even capturing a very small fraction of a global market means very large revenues.

[mbesto]:
I used to use it simply because it acted as a single pane of glass for all of the SOTA models. Ever since the privacy debacle I no longer use it.

[aurareturn]:
I don't think browser use is going to survive another year.
There are too many captchas nowadays and AI models will not proceed if they encounter one. This makes automated browser use not an option in the near future.

[tasoeur]:
Random fact: Not sure how long it will last but the muse agent from meta (mobile app) happily went through 3 different captchas (google recaptcha, the cloud fare checkbox and some other one). I even pointed it out and it didn’t seem to bother him ahah.

[pvab3]:
It does seem to be going that way with the AI personal assistants.

[jasonriddle]:
This is the thing that boggles my mind. So OpenAI now has dots, and Meta has Muse, and other companies are creating their own, but more and more, websites in general are banning these personal agents, so how effective will your personal agent be if 1) websites are not allowing them to interact with their pages and 2) it's only helpful for very simple use cases.
Anytime you need to login with a username and password, that's already difficult enough. How do you pass in credentials in a secure way? And if a passkey or one-time passcode is required, it almost makes it impossible to automate.
Also, why would these websites want to work with these agents? Especially when these companies are already hammering their pages due to their web scraping.

[aurareturn]:
I think