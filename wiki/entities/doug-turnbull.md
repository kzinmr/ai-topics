---
title: Doug Turnbull
type: entity
created: 2026-04-10
updated: 2026-12-10
tags:
  - person
  - developer-tooling
  - model
  - search
  - open-source
  - consultant
  - retrieval
  - rag
sources: []
---


# Doug Turnbull

| | |
|---|---|
| **X/Twitter** | [@softwaredoug](https://x.com/softwaredoug) |
| **Blog** | [softwaredoug.com](https://softwaredoug.com) |
| **GitHub** | [github.com/softwaredoug](https://github.com/softwaredoug) |
| **Role** | Search Relevance Expert, Author, Consultant |
| **Books** | *Relevant Search* (2016), *AI-Powered Search* (2025) |
| **Location** | Charlottesville, VA |

## Overview

Doug Turnbull (known online as **@softwaredoug**) is a **search relevance engineer, author, and consultant** who has been one of the most influential voices in the information retrieval and search engineering community since ~2013. He is the co-author of two landmark books: ***Relevant Search: With Applications for Solr and Elasticsearch*** (Manning, 2016) and ***AI-Powered Search*** (Manning, 2025).

His career spans the full arc of modern search evolution — from traditional lexical search engines (Solr, Elasticsearch) through learning-to-rank, vector/embedding search, and into agentic AI-powered retrieval. He has held senior engineering roles at **Reddit** (Principal Engineer), **Spotify** (Staff Relevance Engineer), **Shopify**, and **Daydream** (Principal Engineer), and spent ~8 years as **CTO of OpenSource Connections**, a search relevance consultancy where he advised dozens of organizations.

Turnbull is also a prolific open-source contributor, creator of tools like **Quepid** (search relevance testing workbench), the **Elasticsearch Learning to Rank plugin**, and **SearchArray** (pandas-based BM25 search library). He currently runs the **"Cheat at Search"** training course on Maven, teaching search professionals how to build effective retrieval systems in the age of LLMs.

His defining philosophy is that **search relevance is an engineering discipline, not magic** — it can be systematically improved through measurement, test collections, and iterative refinement. He frames search quality as a business problem: better search drives conversions, reduces support costs, and improves retention.

## Timeline

| Date | Event |
|------|-------|
| ~2013 | Enters search relevance field; begins consulting and writing about information retrieval |
| ~2013–2021 | **CTO at OpenSource Connections** — search relevance consultancy; advises dozens of organizations; builds open-source tools |
| 2016 | Publishes ***Relevant Search*** with John Berryman (Manning) — becomes the standard practical reference for search practitioners working with Elasticsearch and Solr |
| 2016 | Creates **Quepid** — open-source search relevance testing workbench; later released under Apache 2.0 license with free hosted tier |
| 2016–2022 | Develops and maintains **Elasticsearch Learning to Rank (ES-LTR) plugin** with collaborators; powers search at Yelp, Wikipedia, Snag, and others |
| ~2018 | Begins collaborating with Trey Grainger on what would become *AI-Powered Search* |
| 2021–2023 | **Staff Relevance Engineer at Spotify** — works on music search and recommendation relevance |
| Nov 2022–~2024 | **Principal Engineer at Reddit** — leads machine learning ranking efforts; creates a 2% increase in daily active users (DAU), the largest in Reddit search history |
| 2024 | Speaks at Berlin Buzzwords / Haystack EU on "Learning to Rank for Reddit Search: A Project Retro" |
| ~2024 | **Principal Engineer at Daydream** — builds hybrid search with CLIP models for AI fashion styling; doubles conversion rates (purchases vs. saves) |
| ~2024 | Works at **Shopify** — improves merchant search attributed revenue by 10% year-over-year |
| 2024 | Publishes ***SearchArray*** — open-source pandas extension for BM25 lexical search; makes search relevance experiments possible in Colab notebooks |
| Dec 2024 | ***AI-Powered Search*** published (Manning) — co-authored with Trey Grainger and Max Irwin; covers RAG, semantic search, learning-to-rank, hybrid retrieval, and LLM integration |
| 2025 | Launches **"Cheat at Search"** course on Maven — live, cohort-based training on search with LLMs and agents; rated 4.7/5 from 74+ reviews |
| 2025–2026 | Independent consultant and trainer; maintains the softwaredoug.com blog with daily search tips; explores agentic search workflows |

## Core Ideas

### Search Relevance as Engineering, Not Magic

Turnbull's foundational philosophy is that **search quality is not a mystical property — it is a systematic engineering problem** that can be measured, tested, and improved iteratively. His methodology emphasizes:

1. **Define "relevant"** for your specific use case and users
2. **Build test collections** — curated queries with human judgments (judgment lists)
3. **Measure continuously** — NDCG, precision, recall, and engagement metrics
4. **Iterate on signals** — adjust ranking features based on measurement feedback
5. **Start with naive baselines** — simple keyword search before complex ML

This approach democratized search relevance, making it accessible to organizations without dedicated IR research teams.

### The Judgment List Methodology

One of Turnbull's most influential contributions is the **judgment list** pattern: building curated collections of queries paired with human relevance judgments. These serve simultaneously as:

- **Test suites** — measuring whether configuration changes improve or degrade quality
- **Training data** — feeding learning-to-rank models
- **Communication tools** — aligning cross-functional teams on what "good" search looks like
- **Regression tests** — preventing quality degradation over time

He advocates for what he calls "grug-brained evals": don't spend months building perfect quality metrics. Start with simple 👍/👎 labels from coworkers and iterate.

### From Keyword to Semantic to Agentic Search

Turnbull has tracked and shaped the industry's evolution through search paradigms:

**Phase 1: Keyword Search (BM25, TF-IDF)** — Exact matching via inverted indices; works well for known-item searches; still the foundation of most production systems.

**Phase 2: Semantic Search (Embeddings)** — Vector representations capture meaning beyond keywords; dense retrieval via HNSW/ANN indexes; late-interaction models (ColBERT) score passages dynamically.

**Phase 3: AI-Powered Search (LLMs, RAG)** — Language models understand query intent, generate answers, and power conversational retrieval.

**Phase 4: Agentic Search** — LLM agents that iterate, refine queries, evaluate results, and recover from failures. "Agents put the Resilient in RAG."

In *AI-Powered Search*, he argues the future is **hybrid** — combining keyword precision, semantic understanding, and generative capabilities rather than replacing one with another. He has demonstrated this empirically, benchmarking Elasticsearch hybrid strategies (BM25 + KNN + RRF + boosting) to show that thoughtful hybrid construction outperforms any single approach.

### Learning to Rank (LTR)

Turnbull was an early and sustained advocate of **learning-to-rank**: using ML models (decision trees, XGBoost, LambdaMART) to combine multiple ranking signals (BM25 scores, field boosts, popularity, recency, personalization) into an optimal ranking function. His contributions include:

- The **Elasticsearch LTR plugin** — open-source integration enabling LTR within Elasticsearch
- **hello-ltr** — Jupyter notebook sandbox for learning and experimenting with LTR
- Production LTR systems at Reddit, where he scaled Learning to Rank to thousands of QPS
- Emphasis on the painful realities of LTR: garbage in, garbage out; the need for quality judgment lists; dealing with position bias and presentation bias

### RAG Isn't a Vector Search Problem

A central thesis in Turnbull's recent writing is that **the RAG community over-indexes on embeddings and under-appreciates classical IR**:

- Embeddings alone lack match/non-match awareness — a similarity score doesn't tell you if a document actually answers the query
- "Similarity floors don't work consistently" — a cutoff that works for one query may be disastrous for another
- BM25 and lexical matching remain essential complements to vector retrieval
- User engagement data (clicks, hovers, session behavior) is the most valuable signal for improving RAG quality — yet most RAG teams rely exclusively on human/LLM evaluation

He calls this gap **"RAG's big blindspot"** — the lack of engagement-based evaluation in an era obsessed with LLM judges.

### Query Understanding > Ranking

Turnbull consistently argues that **query understanding matters more than ranking algorithms**:

- "Content understanding IS query understanding"
- LLMs eliminate the excuse for unstructured query handling — all search is structured now
- Manual search management (synonyms, rules, boosts for specific queries) often outperforms algorithmic approaches
- At Shopify, the user segment with the highest conversions was the one with manually controlled results — proving that domain expertise beats generic ranking models
- "The dirty secret of Google and Amazon search is all the manual annotation, rules, etc they manage"

### Agents Turn Simple Keyword Search into Compelling Experiences

In September 2025, Turnbull published a landmark blog post arguing that **traditional "thick" search APIs are counterproductive for AI agents**. His central insight:

> "Because of this, I'd argue the traditional, thick search APIs are counterproductive to being used by agents. They may be too complex for agents to reason about effectively."

He demonstrated that agents perform best with **simple, predictable keyword search** (e.g., bare-bones BM25) because:

1. **Transparent reasoning:** Agents can understand exactly how results are produced, enabling them to iteratively refine queries
2. **Predictable behavior:** Simple APIs don't hide query understanding, synonym expansion, or reranking — the agent itself provides these capabilities
3. **Iterative adaptation:** Agents can test multiple queries, evaluate results, and learn from failures in real-time

His experiments showed agents successfully handling abstract queries like `"couch fit for a vampire"` or `"ugliest chair in the catalog"` by iteratively testing keyword variations and reasoning about results.

#### LLM-as-a-Judge and Semantic Caching

Turnbull introduced a pattern where agents **self-evaluate** their search results and log interactions:

```
Saved interaction: user_query='ugliest chair in the catalog'
search_tool_query='cow print chair'
quality='good'
reasoning="Returned an adult 'cow print task chair' that clearly fits a loud/novelty aesthetic..."
```

These logged interactions become a **semantic cache** — new queries are matched to past ones via vector similarity, surfacing what worked or failed before. The agent's interaction history evolves into a **knowledge graph of user intent**, connecting similar queries with performance notes.

#### The Clickstream Blindspot

Turnbull identified a critical risk in agentic search: **agents lack access to implicit human behavior signals**. Traditional search relies on decades of noisy but valuable clickstream data. An agent may rate highly engaging results as "meh" because they don't align with logical deduction — creating a mismatch between reasoning quality and actual user satisfaction.

### Semantic Search Without Embeddings

In January 2026, Turnbull published a provocative argument: **semantic search does not require embeddings**. He decomposed semantic search into three pillars:

1. **Representation** — A shared space mapping queries and content
2. **Similarity Function** — Measures proximity in that space
3. **Match Criteria** — Explicit inclusion/exclusion logic ("It is the thing, or it's not the thing")

Embeddings excel at the first two pillars but fail catastrophically at the third. Users reject "semantically close but wrong" results (e.g., baseballs appearing for fruit queries).

#### Hierarchical Taxonomies as the Alternative

Turnbull proposed using **managed hierarchical taxonomies** instead:

```
Baby & Kids / Toddler & Kids Playroom / Indoor Play / Rocking Horses / Novelty Rocking Horses
```

By tokenizing category paths hierarchically and feeding them into BM25, you get natural specificity scoring: root nodes have high document frequency (lower BM25 score), while leaf nodes have low document frequency (higher BM25 score). This provides **precise match criteria** — "it is the thing or it's not" — which embeddings fundamentally cannot do.

#### LLM-Augmented Taxonomy Building

Turnbull demonstrated a clever trick: prompt small LLMs to **creatively generate plausible taxonomy paths** for queries before mapping them to real ones:

> "Be creative and hallucinate a set of classifications for the query below that look like the real classifications... If you feel inspired, return many unique values in a list."

The hallucinated paths (e.g., `'Baby & Kids / Toys / Pretend Play & Dress Up / Hobby Horses'`) use natural language closer to the actual taxonomy, improving mapping accuracy. Small models suffice since creativity matters more than precision at this stage.

### Bayesian BM25 and Score Calibration

In 2026, Turnbull published work on **Bayesian BM25** — a method for calibrating BM25 scores into probabilities:

> `P(R) = prob(embeddings) × prod(lexical)`

This provides a principled way to combine lexical and embedding scores in hybrid search, treating them as probabilistic signals rather than arbitrary numbers. It addresses a long-standing pain point: BM25 scores are unbounded and hard to interpret (0.5? 5.1? 12.51?), making them difficult to fuse with vector similarity scores.

### Throwaway Code Over Design Docs

Reflecting on the AI coding revolution, Turnbull advocates for **rapid, disposable prototypes** over lengthy architecture documents:

> "If you have discipline to throw away your first idea, draft, throwaway code — you can move faster than any design doc."

With AI generating code, **tests become the most important artifact to maintain**: "The tests are the code now."

### SearchArray: Making Search Less Weird

Turnbull built **SearchArray** (304 GitHub stars) to make search relevance experimentation accessible:

> "Traditional search engines are weird. As my job looks more and more like ML engineering, these backend systems feel even stranger."

SearchArray is a pandas extension array backed by an inverted index. It lets practitioners run full end-to-end search relevance experiments in a single Colab notebook — no Solr or Elasticsearch instance required. Under the hood it uses Cython-optimized roaring bitmap intersections for phrase search.

> "If I had Relevant Search to write over again, I'd use a tool like this. Get lexical search away from the baggage of any one particular giant search stack."

### The Business Case for Search

Turnbull frames search relevance as a **business problem**, not a technical one:

- Better search → higher conversion rates → more revenue
- Better search → fewer support queries → lower costs
- Better search → improved user satisfaction → higher retention

His track record proves this:
- **Reddit**: 2% DAU increase from ML ranking improvements
- **Daydream**: 2× conversion rate improvement from CLIP-based hybrid search
- **Shopify**: 10% YoY revenue improvement from merchant search optimization

### Don't Have F-You Money? Build an F-You Network

Beyond technical work, Turnbull is known for pragmatic career advice:

> "Start with Who, not Why. Work with amazing people you love collaborating with, the rest falls out."

He advocates building a professional network through genuine service and deep expertise — a safety net that provides career resilience independent of any single employer.

## Key Projects & Works

### *Relevant Search* (Manning, 2016)
Co-authored with John Berryman, foreword by Trey Grainger. The definitive practical guide to search relevance engineering using Elasticsearch and Solr. Covers relevance scoring, query parsing, analyzers, synonym handling, learning-to-rank, and evaluation methodologies. 360 pages. Still considered essential reading for search practitioners.

### *AI-Powered Search* (Manning, 2025)
Co-authored with Trey Grainger and Max Irwin, foreword by Grant Ingersoll. 520 pages covering the integration of LLMs into search architectures: RAG, semantic search, hybrid retrieval, learning-to-rank, click models, knowledge graphs, multimodal search, and practical deployment patterns. Turnbull contributed chapters 10–12 on "Learning to Rank," "Automated Learning to Rank with Click Models," and "Overcoming Bias in Learned Relevance Models."

### Quepid (o19s/quepid)
Open-source (Apache 2.0) search relevance testing workbench. 339 stars. Supports Elasticsearch, Solr, OpenSearch, Vectara, Algolia, and custom backends. Features include test cases, human judgment gathering, NDCG calculation, query snapshots, and team collaboration. Originally a closed-source product, Turnbull's team at OpenSource Connections open-sourced it in 2019 with a free hosted tier.

### Elasticsearch Learning to Rank Plugin (o19s/elasticsearch-learning-to-rank)
Open-source plugin enabling machine learning-based ranking within Elasticsearch. Used in production at Yelp, Wikipedia, Snag, and others. Turnbull co-created it with Erik Bernhardson, David Causse, and Daniel Worley. Includes the hello-ltr sandbox for experimentation.

### SearchArray (softwaredoug/searcharray)
Pandas extension array for BM25-powered lexical search. 304 stars. Makes search relevance experiments possible in a single Colab notebook without standing up a search engine. Includes Cython-optimized phrase search with roaring-like bitmap intersections.

### Cheat at Search (Maven Course)
Live, cohort-based training course on search engineering with LLMs and agents. Rated 4.7/5 from 74+ reviews. Covers information retrieval as an agentic process, LLM query understanding, BM25 + lexical retrieval, embedding retrieval, hybrid search, evaluation/NDCG, and agentic search. Pricing rose from $1,300 to $1,450 per student on 2026-09-21 (announced by Turnbull on X); free "Essentials" lightning lessons remain available.

#### Lecture Transcripts (wiki)
- [[transcripts/2026-05-20_softwaredoug_cheat-at-search-llm-query-understanding-lecture|Lesson 2: LLM Query Understanding]]
- [[transcripts/2026-05-27_softwaredoug_cheat-at-search-steering-lost-agents-lecture|Lesson 3: Steering Lost Agents]]
- [[transcripts/2026-05-28_softwaredoug_cheat-at-search-llm-as-judge-lecture|Lesson 4: LLM as Judge]]
- [[transcripts/2026-06-02_softwaredoug_cheat-at-search-long-running-search-lecture|Lesson 5: Long Running Search Agents]]
- [[transcripts/2026-06-04_softwaredoug_cheat-at-search-coding-agents-lecture|Lesson 7: Coding Agents & Auto Research]]

### local-llm-judge (softwaredoug/local-llm-judge)
Python project enabling local LLMs to serve as search relevance judges. 28 stars. Runs hundreds of relevance judgment pairs per minute on a MacBook, democratizing search evaluation without cloud API costs.

### Consulting & Training
Turnbull offers $12,000 team training courses (up to 12 participants) covering:
- Traction on Search Relevance at Your Organization
- Lexical + Vector → Hybrid Search
- Generative AI Augmented Retrieval

He describes himself as available as a "fractional search team lead" for organizations needing search expertise.

### Build Production-Ready AI Agents for the Enterprise (Maven, 2026)

Maven course co-taught with Hugo Bowne-Anderson: building and reasoning about
enterprise agents grounded in a team's knowledge base. Enrollment closed late
Aug 2026 ("It's down to the wire folks :)", Aug 31).
https://maven.com/softwaredoug/build-enterprise-agents

### AI-Powered Search: late signup (Nov 3, 2026)

Posted a short-time **late-signup** window for the current cohort of **AI-Powered
Search: Modern Retrieval for Humans & Agents** (his month-long Maven course with
Trey Grainger, running Nov 3 – Dec 4). https://maven.com/search-school/ai-powered-search

### AI-Powered Search: Maven sale week (November 9–16, 2026)

Folded into one promotion cycle for the same course:

- **Nov 9** — "Maven is running a sale this week, including our AI-Powered Search course.
  It's a great time to get training with leftover training funds."
  ([tweet](https://x.com/softwaredoug/status/2122352089477079098))
- **Nov 12** — last-call post for that day's live session.
  ([tweet](https://x.com/softwaredoug/status/2120906921997967506))

Course page: https://maven.com/search-school/ai-powered-search. The promo-code link
`?promoCode=softwaredougblog` is now the canonical entry point from his own site.
This is the same course whose syllabus still teaches **LLM-as-judge** — worth reading
against his Nov 12 "Prefer synthetic traffic over LLM-as-a-judge" section further below,
where he reports his consulting practice has moved off judges entirely.

## Community Shout-outs

- **Sep 4, 2026:** promoted his "good friend" **Kim Falk**'s second book, *AI
  Recommender Systems* (Manning) — a guided tour of the new era of recommenders
  powered by LLMs, agents, and context engineering, from first introduction to
  production-ready systems. https://www.manning.com/books/ai-recommender-systems

## Speaking & Community

Turnbull is a regular speaker at search industry conferences:

- **Berlin Buzzwords / Haystack EU** (2024): "Learning to Rank for Reddit Search: A Project Retro" with Charles Njoroge
- **Elastic{ON}16** (2016): "The Ghost in the Search Machine"
- **MICES 2024** (Mix Camp E-Commerce): "Planning of E-Commerce Relevance Work"
- **Relevance Cornucopia** workshops: Intensive small-group training on "Think Like a Relevance Engineer" and "Hello LTR"

He maintains an active blog at softwaredoug.com with regular "daily search tips" — concise, practical observations about search engineering — and a newsletter with thousands of subscribers.

### Prefer synthetic agent traffic over LLM-as-a-judge (November 12–16, 2026)

Turnbull announced that **his search consulting has moved away from LLM judges**:

> "My search consulting moved away from LLM judges. Now I: * Vibecode a facsimile of my
> clients application * Let agents act as users to use the app to solve search use-cases
> When using agent evals, I stay in the lane of sessions, clicks, etc - not NDCG"
> — [tweet](https://x.com/softwaredoug/status/2122367009761497352), Nov 16

The write-up is **"Prefer synthetic traffic over LLM-as-a-judge"**
(softwaredoug.com, Nov 12 2026), subtitled in the site's own RSS: *"We don't need to stay
married to an old model of evaluation that silos the UI from ranking."*
⚠️ The article body could not be scraped on 2026-11-17 — every URL form returns the site's
Pelican 404 page even though `feed.xml` lists the post; see
[[raw/articles/softwaredoug.com--agent-search-traffic--2026-11-12]] for the capture log.

Method as described in the tweet, three moves:

1. **Vibecode a facsimile** of the client's real application — a working stand-in UI
   rather than a ranking-only harness.
2. **Let agents act as users**, driving that app through genuine search use-cases.
3. **Score sessions and clicks, not NDCG** — behavioural, session-level telemetry as the
   eval signal.

Why it matters: this is the same argument as his earlier "relevance judgments derived from
A/B tests" and "Search golden sets are anything but" posts, now taken to its conclusion —
the judge model is removed entirely and replaced by *agentic synthetic traffic* against a
UI replica. It also cuts against the LLM-as-judge thread running through his own Maven
course and AutoReSEARCH material, so the wiki should read it as a **revised position
(superseding, not erasing)** rather than a contradiction to discard. See
[[concepts/llm-evaluation]], [[concepts/evaluation/ndcg]], [[concepts/agentic-retrieval]].

### AI-Powered Search course promotion (October 22–23, 2026)

On 2026-10-22–23 Turnbull actively promoted the next cohort of **AI-Powered Search:
Modern Retrieval for Humans & Agents**, the month-long Maven course he co-teaches with
**Trey Grainger** (running **Nov 3 – Dec 4, 2026**, ~25 hours, hands-on labs, guest
instructors from Pinterest/Airbnb/Apple/Uber/Reddit/Amazon). Key posts:
- Co-authored a launch article with Grainger on what to expect from the course —
  "The Future of AI Search + AI-Powered Search" (aipoweredsearch.com). Includes a free
  9-session "The Future of AI Search" Lightning Lesson Series in the run-up.
  https://aipoweredsearch.com/articles/the-future-of-ai-search-ai-powered-search-modern-retrieval-for-humans-agents/
- Framing: the course "tries to get you beyond that surface level RAG view of chunking +
  embedding to give you a comprehensive view of retrieval" — i.e. past the "cursory view
  of RAG" that leads AI teams into trouble.
- Announced **Hamza Farooq** as the next guest speaker, presenting **MomentRAG** — a
  reference RAG implementation for querying videos + podcasts.
  https://maven.com/search-school/ai-powered-search
- Hosted a live "Future of AI Search" Lightning Lesson with **@marek_galovic** on **Top K's**
  latest multi-vector embedding models (Oct 22).
See [[events/kure-korea-retrieval-suite-2026]] for the related multi-vector embedding wave.
Sources: [tweet](https://x.com/softwaredoug/status/2113362280461320592),
[tweet](https://x.com/softwaredoug/status/2113681290008596886).

### Maven: Semantic IDs for Generative Recommender Systems (Dec 2, 2026)

Turnbull promoted a **free Maven lesson** with **Kim Falk** — author of the upcoming Manning
book *AI Recommender Systems* (and of *Practical Recommender Systems*, 2019) — on
**Semantic IDs for Generative Recommender Systems**, running Fri **Dec 4, 2026** (60 min,
175 students registered). Course outline as listed: when generative recommenders make sense;
how Semantic IDs turn catalog items into representations LLMs can *generate and reason over*;
how to train an LLM recommender (ID generation, fine-tuning, optimization); how to evaluate
generative recommendations.
[tweet](https://x.com/softwaredoug/status/2128143985029808493) ·
https://maven.com/p/5fb298/semantic-i-ds-for-generative-recommender-systems ·
raw: [[raw/articles/maven.com--semantic-ids-for-generative-recommender-systems--3000c36f]]

The framing worth noting is the syllabus's own: *"Recsys is moving beyond separate retrieval
and ranking models toward systems that can generate items directly."* That is the
generative-retrieval thesis applied to recommendation rather than search — the same argument
Turnbull has been making for agentic retrieval, now with a dedicated ID-vocabulary component.
See [[concepts/semantic-ids]].

### Maven: The Search Relevance Experiment Factory (Dec 2, 2026)

Turnbull announced he is speaking on **"The search relevance experiment factory"** using
**Turbopuffer + OpenCode**. The abstract is the sharpest available statement of his
agent-evals position and directly continues the "Prefer synthetic agent traffic over
LLM-as-a-judge" thread above:

> "Coding agents can experiment faster than humans. However naive autoresearch cheats -
> overfitting your eval set. This talk shows how to build a relevance factory where agents
> experiment freely on training queries while hidden holdouts determine which changes
> survive."

[tweet](https://x.com/softwaredoug/status/2128189186997985752) ·
https://maven.com/p/b8dc14/the-search-relevance-experiment-factory ·
raw: [[raw/articles/maven.com--the-search-relevance-experiment-factory--aea45047]]

Key concept: **"naive autoresearch cheats"** — name the failure mode of agent-driven
optimization loops (agents overfit whatever eval they can see) and fix it structurally with a
**hidden holdout** the agent never observes, rather than by asking the agent to behave. This
is the agent-era re-instatement of the train/test split as an *adversarial* control. Pair with
[[concepts/llm-evaluation]] and the benchmaxxing/eval-gaming literature.

- **Re-amplification (Dec 10, 2026):** Turnbull re-promoted the talk with a distinct, sharper framing aimed at professional identity rather than method: *"Don't expect in 2027, you, the search engineer is the one coming up with even the ideas for the big retrieval experiment ideas"* ([tweet](https://x.com/softwaredoug/status/2131042593857302965), 1.4K impressions / 32 bookmarks — his highest-bookmarked post of the cluster). The claim is not "agents automate ranking work" but that **idea generation itself is being agentified**: the 2027 search engineer's remaining contribution is proposing which retrieval experiments deserve to exist, with agents running them. That is the hidden-holdout argument's endpoint — once the *running* of experiments is cheap and guarded against eval-gaming, the scarce input is the hypothesis. Talk page: https://relevancefactory.com/let-s-build-a-search-relevance-factory-dec-2026/ (renders as *"Voyage rerank-3 over ANN + BM25 · 243.14 ms · NDCG@10 0.44762"*).
- **Flash sale: Build Your Own Vector Database (Dec 10, 2026):** last-minute **$150-off** Maven promo, *"Ends 5PM — Come hang out with me tomorrow and lets code some vector retrieval :)"* ([tweet](https://x.com/softwaredoug/status/2131044867702980632), 120 impressions, 0 likes — a low-reach utility post). [Course page](https://maven.com/softwaredoug/vectordb). Logged as promo; the course itself is the practical companion to the relevance-factory talk — one teaches building the index, the other teaches agent-driven ranking experiments. Folded here rather than given a section.

### AI as scientific method for climate problems (Nov 30, 2026)

Turnbull linked an Argonne Leadership Computing Facility project as an example of his
"grindable simulation" thesis:

> "It's not insane to think 'AI could solve climate change' The new scientific method is to
> make grindable, accurate simulations of problems so AI can create likely-to-work solutions
> carbon capture is actually one of those problems"

[tweet](https://x.com/softwaredoug/status/2127473724513194469) ·
https://www.alcf.anl.gov/science/projects/mofa-generative-ai-driven-mof-discovery-carbon-capture-exascale

**MOFA** is an exascale code for discovering metal-organic frameworks (MOFs) for carbon
capture, running on **Aurora and Frontier**, releasing a new MOF database via the Materials
Data Facility with exemplars resilient to humid environments and with enhanced CO2 affinity/
selectivity. Worth recording as a clean instance of the framing that matters for agents:
AI is not doing the science, it is *searching a fast simulator* for likely-to-work artifacts
— the same generate-and-test loop as the relevance factory above, pointed at materials
instead of ranking code. (⚠️ ALCF page returned HTTP 403 to the scraper; the wiki entry rests
on the tweet plus the ALCF project description.)

## Key Quotes

> "Agents put the Resilient in RAG."

> "Grug-brained evals: Big brain spend months building perfect quality metrics. Grug brain no trust, and just want dumb labels from coworkers 👍/👎."

> "The tests are the code now."

> "Content understanding IS query understanding."

> "All search is structured now — there's no excuse for unstructured search queries in the age of LLMs."

> "If you have discipline to throw away your first idea, draft, throwaway code — you can move faster than any design doc."

> "Start with Who, not Why. Work with amazing people you love collaborating with, the rest falls out."

> "RAG isn't a vector search problem. Through market forces, embeddings became the singular framework we understood RAG. It's the wrong lens."

> "Agents turn simple keyword search into compelling search experiences. Thick APIs hide the reasoning from the agent."

> "Semantic search needs three pillars: representation, similarity, AND match criteria. Embeddings fail at the third."

## Blog / Recent Posts

### Key Articles on softwaredoug.com

- **[Reasoning Agents Need Bad Search](https://softwaredoug.com/blog/2025/09/22/reasoning-agents-need-bad-search)** (Sep 2025) — Argues that traditional "thick" search APIs are counterproductive for AI agents. Agents perform better with simple, predictable BM25 keyword search because they can iteratively refine queries and reason transparently about results. Introduces patterns for LLM self-evaluation, semantic caching, and building a "knowledge graph of user intent" from agent interaction logs. Identifies the "clickstream blindspot" — agents lack access to implicit human behavior signals that traditional search relies on.

- **[Semantic Search Without Embeddings](https://softwaredoug.com/blog/2026/01/08/semantic-search-without-embeddings)** (Jan 2026) — Decomposes semantic search into three pillars: representation, similarity, and match criteria. Argues embeddings fail at the third pillar (explicit inclusion/exclusion). Proposes hierarchical taxonomies as the alternative — tokenizing category paths and feeding them into BM25 for natural specificity scoring. Demonstrates LLM-augmented taxonomy building: prompting small models to "creatively generate" plausible taxonomy paths before mapping to real ones.

- **[Three kinds of agentic search](https://softwaredoug.com/blog/2026-06-08/three-kinds-of-agentic-search)** (Jun 2026) — Proposes a practitioner taxonomy of three agentic search paradigms by degree of agent agency: (1) **Agent-Assisted** — agent improves queries, search engine unchanged (where most "AI search" is today); (2) **Agent-Driven** — agent orchestrates multi-step retrieval loops, mixing search with computation (Perplexity, AI Overviews); (3) **Agent-Native** — search infrastructure designed from scratch for agent consumption: structured results, APIs over scraping, semantic indexing at the fact level, provenance tracking, composable primitives. Key insight: organizations need all three simultaneously, and "search quality becomes agent quality" in the agent-driven paradigm.

- **[Prefer synthetic traffic over LLM-as-a-judge](https://softwaredoug.com/blog/2026-11-12/agent-search-traffic)** (Nov 12 2026) — "We don't need to stay married to an old model of evaluation that silos the UI from ranking." Body not yet retrievable (404 on every URL form as of 2026-11-17; indexed in `feed.xml`). See [[#Prefer synthetic agent traffic over LLM-as-a-judge (November 12–16, 2026)]].

## Related
- [[concepts/elasticsearch]] — Primary search engine in his early work
- [[concepts/apache-solr]] — Search platform he worked with extensively
- [[concepts/learning-to-rank]] — ML approach to combining ranking signals
- [[concepts/bm25]] — Probabilistic ranking function
- [[concepts/evaluation/ndcg]] — Normalized Discounted Cumulative Gain
- [[concepts/quepid]] — Open-source search relevance testing workbench
- [[concepts/searcharray]] — Pandas-based BM25 search library
- [[concepts/trey-grainger]] — Co-author of AI-Powered Search
- [[entities/john-berryman]] — Co-author of Relevant Search
- [[concepts/max-irwin]] — Co-author of AI-Powered Search
- [[entities/jo-kristian-bergum]] — Hornet CEO, former Vespa Chief Scientist, fellow search infrastructure veteran
- [[concepts/opensource-connections]] — Search relevance consultancy where he served as CTO

## Sources

- [softwaredoug.com Blog](https://softwaredoug.com)
- [Speaking Info & Bio](https://softwaredoug.com/speaking-info/)
- [Training Options](https://softwaredoug.com/training/)
- [Cheat at Search on Maven](https://www.maven.com/softwaredoug/cheat-at-search)
- [GitHub: @softwaredoug](https://github.com/softwaredoug)
- [X/Twitter: @softwaredoug](https://x.com/softwaredoug)
- [Relevant Search (Manning)](https://www.manning.com/books/relevant-search)
- [AI-Powered Search (Manning)](https://www.manning.com/books/ai-powered-search)
- [Quepid GitHub](https://github.com/o19s/quepid)
- [Elasticsearch LTR Plugin](https://github.com/o19s/elasticsearch-learning-to-rank)
- [SearchArray GitHub](https://github.com/softwaredoug/searcharray)
- [Berlin Buzzwords 2024 Talk](https://www.youtube.com/watch?v=gUtF1gyHsSM)
- [OpenSource Connections Blog](https://opensourceconnections.com/blog/author/doug-turnbull/)
- [AI-Powered Search Author Page](https://aipoweredsearch.com/people/doug-turnbull/)
- [Elastic Blog Author Page](https://www.elastic.co/blog/author/doug-turnbull)
- [Clay Profile](https://clay.earth/profile/doug-turnbull)
