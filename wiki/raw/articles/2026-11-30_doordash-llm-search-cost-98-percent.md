---
title: "How DoorDash Reduced LLM Search Costs by 98% Without Losing Accuracy"
source: https://careersatdoordash.com/blog/how-doordash-reduced-llm-search-costs-by-98-without-losing-accuracy/
published: 2026-11-30
collected: 2026-12-01
type: hn-discussion
hn: https://news.ycombinator.com/item?id=50703563
notes: "Primary returned HTTP 403 to urllib; content reconstructed from HN thread + title."
sha256: 884ff17736a0b25b08a888084b20444212e0d8d72bf6420145564b1a2810f78c
---
# How DoorDash Reduced LLM Search Costs by 98% Without Losing Accuracy

PRIMARY SOURCE UNAVAILABLE (HTTP 403). Reconstructed from the HN discussion (item 50703563, 229 pts, 186 comments).

Headline claim (from title + top comments): DoorDash replaced LLM "native search" (retrieval decisions kept inside the model provider's API) with a dedicated semantic retrieval layer, cutting search costs by ~98% while matching or slightly exceeding native-search accuracy.

Key facts surfaced in the thread:
- Native search made grounding easy but "kept retrieval decisions inside the model provider's API". DoorDash wanted to choose search providers, reuse evidence across applications, tune retrieval depth, and measure search cost and latency independently of the reasoning model.
- Commenters note it implements a semantic layer not available in plain ElasticSearch/Lucene (which are string-based, though Lucene supports dense vectors for hybrid BM25+vector search).
- "Native search" here refers to their existing hosted-LLM QIU architecture, not classic text-index search.
- Skeptics: the cost comparison vs ElasticSearch/Lucene would not be nearly so favorable; a classic search engine lacks the "intent understanding" that layering an LLM on top provides.
- Tavily listed as a search API (search engine for AI agents).

## HN discussion highlights (item 50703563)
 (id=50703563, 229pts, title='DoorDash reduced LLM search costs by 98% without losing accuracy')
[ex1fm3ta] I feel like we keep re-inventing the wheel. How is this different from what we were able to do with a apache lucene engine (or ElasticSearch) ?
[CodingJeebus] This architecture implements a semantic layer that you don't get with plain ElasticSearch or Lucene. Those engines are built specifically for string-based comparison (which is often all you really need)
[plant-ian] That didn't cost $20 for 1000 requests. If you make something that costs that much then when you optimize it to be sane and ... then you can produce this blog post to talk about how much money you saved.
[tessierashpool] first paragraph says "matched or slightly exceeded native-search accuracy while reducing search costs" so it's slightly better, and cheaper. plus it has additional benefits, e.g. in the third paragraph: Native search made grounding easy to enable, but kept retrieval decisions inside the model provider’s API. We needed to choose search providers, reuse evidence across applications, tune retrieval depth, and measure search cost and latency independently of the reasoning model.
[dcrazy] “Native search” in this case is referring to their existing hosted-LLM QIU architecture, not a text-index search. I suspect the cost comparison would not be nearly so favorable against ElasticSearch or Lucene, but it also wouldn’t do the whole “intent understanding” bit unless you built an expert system in top of it… which is basically what layering an LLM on top does for you.
[mrweasel] That is not how I read that, but the article is incredibly badly written, so who knows. My take was that they were using LLMs, as a search engine, for god knows what reason. I assume that's what they mean by "kept retrieval decisions inside the model provider’s API", because I never encountered anyone talking about models within a normal search engine. They also list Tavily as a search API, which seems to be a search engine for AI agents. One good reason for using an LLM is the intent understanding, because they are good at that, a classic sear
[liveoneggs] lucene supports dense vectors so you can use it to do a "hybrid" search of BM25 + the more "natural language" aspect of vector search. https://lucene.apache.org/core/9_0_0/core/org/apache/lucene/...
[QuarterReptile] Can't you just go to the store yourself? I don't get excited about middlemen that don't block me out of direct access (by that heuristic, waiters are much worse). The main downside is the rush of impolite drivers charging restaurant counters at dinner time.
[mradonic] They ruined in-restaurant dining for me as well. I come to an empty burger place expecting my burger in 5-10min, but end up waiting 45min because of all the wolt/bolt deliveries that might have been ordered before I came. Or might have gotten the priority for some other reason…
[fantasizr] insane fees for food that'll come slower and colder than if you had just gone and picked up yourself. Good use cases are a) disability b) being drunk c) with children d) weather (but then you must tip 200x for karma).
[iekeb] What exactly is "sleazy" about a food delivery service? Do you think transportation of goods has no value or...?
[jazzyjackson] a food delivery service, fine This particular food delivery service, the way it treats employees, strike that, independent contractors and their clients, totally fucked up. VC capital to undercut restaurants ability to handle their own deliveries if they want that clientele. Some stranger making 5 bucks shows up irate at front of house because they’re going to get penalized by the algorithm if they don’t make quota, a dozen other reasons it’s a lose lose lose creating an underclass of undesirables (that is, people you are ostensibly paying for 
[Larrikin] I would argue they provide no value and foods that delivered well were better served by in house delivery drivers. There was some lack of innovation in the US, but in other countries they had custom scooters with hotboxes on the back to expand the types of deliverable food. Other foods that traveled well, like sushi and most Indian food, were usually more focused on creating a slightly finer dining experience and just didn't offer it. Now you just get cold food that has been sitting waiting for the driver, made even colder by the fact they comb
[weird-eye-issue] Seems like a valuable service otherwise people wouldn't pay for it Also don't some huge companies like Chipotle directly integrate it into their own official apps so that they don't have to manage the delivery stuff themselves? Seems like genuine value I'm certainly not saying it's perfect or anything though
