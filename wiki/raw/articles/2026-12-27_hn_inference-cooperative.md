---
title: "Inference Cooperative (docs site + HN discussion)"
source: https://docs.inference.coop/
date: 2026-12-27
type: article
sha256: 56895fe359420c4c69b55da336c4c135d71f79b541611526816d74d8b5110b51
---

# Inference Cooperative (docs site + HN discussion)

Source: https://docs.inference.coop/
HN: https://news.ycombinator.com/item?id=51050669

## Article text (fetched 2026-12-27, stripped)

Inference Cooperative docs 

 Skip to content

 Inference Cooperative docs

 Home

 Initializing search

 Home

 Guides

 Operations

 Governance

 Background

 Inference Cooperative docs

 Home

 Home

 Table of contents

 Start here

 Key links

 Governance & legal

 Guides

 Guides

 Getting started

 Local chat apps

 Pricing

 Canceling your membership

 Guest access

 Models

 What happens with your data

 API access

 Energy & carbon

 Operations

 Operations

 Agentic systems

 Infrastructure

 Roles

 Steward Policy

 Working Groups

 Working Groups

 Community

 Design

 Infrastructure & Engineering

 Compute

 Governance

 Governance

 Charter

 Code of conduct

 Terms of Service

 Privacy Policy

 How to make a proposal

 Background

 Inference Cooperative docs ¶ 
 AI, governed together. 
 The Inference Cooperative is a member-governed project providing more ethical AI
inference. Members pay dues on a sliding scale and, in return, get AI
chat and API access through shared, cooperatively governed infrastructure. We
are fiscally sponsored by Metagov , a nonprofit, and
funded through our Open Collective . 
 Start here ¶ 

 New here? → Getting started — join, use the chat, and get involved in governance. 
 Why does this exist? → Background — a one-page summary of the mission and history. 
 Which models can I use? → Models — the full catalog of providers and models. 
 What happens to my data? → What happens with your data — what the gateway, the chat server and each provider keep. 
 Want API access? → API access — use our models programmatically. 
 What does it cost? → Pricing — dues, the monthly allowance, credit packs and what happens if dues stop. 
 Want community chat? → Getting started · Matrix — our federated Matrix server, including how to connect from any client and how to use an existing Matrix account. 
 Curious how it works? → Infrastructure — a map of the stack and the codebase. 
 Need help or have an idea? → Support & feature requests — open an issue. 

 Key links ¶ 

 Website: inference.coop 
 AI Chat: chat.inference.coop 
 Matrix chat: matrix.inference.coop 
 Member Dashboard: dashboard.inference.coop 
 Governance forum: forum.inference.coop 
 Co-op calendar: cloud.inference.coop 
 Source code: git.inference.coop 
 Fediverse: @inferencecoop@social.coop 
 Contact: info@inference.coop 
 Technical contact: infrastructure@inference.coop 

 Governance & legal ¶ 

 Charter — values, membership, and governance. 
 Terms of Service 
 Privacy Policy 

 Back to top

 Co-op homepage:
 inference.coop 

 Fediverse:
 @inferencecoop@social.coop 

 Documentation source:
 co-op/docs on Gitea 

 Made with

 Material for MkDocs

## HN discussion highlights (item 51050669, 426 pts)

[NickNaraghi] Vouch for Nathan + MetaGov. They’ve navigated waves of new technology with integrity and I trust them to steward this kind of project well. I contributed and hope it grows.
---
[unknownian] I’m all for open weight open source democratic AI. I use it myself. And I am not a fan of the big AI companies using all of our data to make themselves a privatized moat to gain monopolistic power and wealth. But how come the open weight orgs never talk about the responsibilities of AI users, only their rights? As far as I know, no open weight model complies with the EU’s text watermarking rules. Some of them don’t even watermark images. Your freedom to pass off computer generated text or images
---
[injidup] > Your freedom to pass off computer generated text as human generated is no longer a debate in the EU, it’s literally not allowed. That is a long stretch. The actual law is more specific than "it's literally not allowed". One of the key escape hatches is > Published text that has undergone human review or editorial control – does not need to be labelled. That is as long as a human takes legal responsibility then you don't have to disclose. https://digital-strategy.ec.europa.eu/en/faqs/transparen
---
[m4nu3l] Watermarking is not done by the models themselves; it's applied on top of the token probabilities the models spit out; hence, open models can't comply. But the companies providing them could (or must, if they operate in the EU). Existing laws aside, I believe, in the long term, you can only get bad regulations that favour selected businesses and disregard your rights (e.g. privacy) or laws that restrict the states themselves. I believe this is the case regardless of what the stated intention of 
---
[Wowfunhappy] > our freedom to pass off computer generated text or images as human generated is no longer a debate in the EU, it’s literally not allowed. This should just be, like, a basic ethical expectation, whatever your opinion on AI. Don't deceive people about how something was made. This doesn't mean you need to go out of your way to say "hey, I used AI" every time you use an LLM to proofread or brainstorm or whatever. But if AI writes an article wholesale and you publish it in a context where people wo
---
[8note] ai users dont particularly have new responsibilities than they did before, and not particularly different between using a hosted closed inference provider vs a local open one ordinary people font have liability sinks like that
---
[Surdaf-nuvdo7-w] It’s not bad. I’d prefer something more like some sort of distributed model. For instance I have a Dgx spark with qwen4 and glimmer 1.5. I wouldn’t mind making this available openrouter style. But I’d want to get paid obviously, but with my own personal use taking priority. If this could be done with proper routing and context management it would incentivize more people to buy their own hardware of the ROI became predictable (because they get paid). The next step would be baking things into more
---
[RobotToaster] Have you looked at ai horde? You don't get paid as such, but you get credits you can use for priority inference. https://aihorde.net/
---
[r_keller] Owner priority gets messy mid-stream. Preempting a remote request means dropping the stream or restarting it cold on a node without that KV cache.
---
[ntnsndr] We are exploring several options for hosting models on members' hardware, but we're not quite there yet.
---
[Aurornis] Several companies are trying to allow people to sell inference time on their own hardware. It’s a more difficult problem than it seems because there are so many incentives to behave badly. The most obvious problem would be people signing up to serve a large, expensive model but then serving requests with a small cheap model like Qwen 9B. When money is involved, some amount of users will start cheating any way they can to get more money. The other problem is privacy. The inputs and outputs would 
---
[deegles] i would never do this with anything but toy use cases. a single bad actor could trivially poison every tool response with anything, like executing a script to download malware to every machine that gets a prompt served to it.
---
[Self-Perfection] https://cocoon.org/ tried to be exactly what you asking for. Unfortunately it looks dead, there are no active providers: https://cocoon.doge.tg/
---
[derefr] The obvious problem with that being that 99% of consumer hardware that could be provided by members, doesn't have the (usually regarded as enterprise-server-y) features that would enable consumers of that capacity to trust that the hardware isn't being observed by said members. As the website says, the co-op picked providers that make this guarantee through some combination of technology and legal contracts (where the legal contracts are themselves grounded out in reputational value and having c
