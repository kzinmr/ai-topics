# Blog Ingest Report — 2026-12-04

- run_id: 20261204T100002Z
- scan reported 27 new items; 20 deduped new articles surfaced
- saved to `wiki/raw/articles/`: 16 by script + 4 recovered by agent = **20/20 saved, 0 unsaved**

## AI-relevant highlights (saved)
- **openai.com — How we measure alignment** (recovered): OpenAI's three-prong alignment measurement framework — static evals for known risks, production observation, adversarial elicitation by AI agents. Primary source for alignment-eval methodology.
- **openai.com — Intuit × OpenAI NightFalcon** (recovered): AI-powered cross-service security review system (Daybreak Red/Blue); Intuit reports 87% of findings confirmed vulnerabilities.
- **openai.com — Pillsbury / ChatGPT Enterprise** (recovered): law-firm knowledge management with Chief AI Officer Oz Benamram.
- **sierra.ai — Evolving Pinecone: The AI Agent Sierra runs on**: internal general-purpose agent, 95%+ employee weekly adoption, "company operating system" pattern.
- **seangoedecke.com — AI mathematics does not rely on brute force**: rebuttal of the "LLM math is just brute force" argument.
- **garymarcus.substack.com — Jensen Huang's timeline may be falling apart**: NVIDIA roadmap/AI infra skepticism.
- **anthropic.com — Joint Statement on Transition to Post-Quantum Cryptography** (relayed via daringfireball): AI-lab PQC commitment statement.
- **borretti.me — The LessWrong House Style**: analysis of rationalist-community writing norms (epistemics/communication).
- **simonwillison.net ×2** — datasette-graphql 3.1a0 release + Datasette Advent Day 3 (tables & data entry).

## Contextual / low-relevance saves (raw-only)
nesbitt.io (PURL/VERS digital preservation), johndcook.com ×2 (regular primes; curve P-384 rehabilitation — mild PQC/crypto relevance), shkspr.mobi (letterbox IoT review), dfarq (Apple IIGS anniversary), pluralistic.net (year in illustration), oldnewthing (Windows posix-style delete), entropicthoughts (stable element ids), merge.dev (Data Visualizer product post).

## Unsaved recovery
All 4 script-dropped articles (3 OpenAI News + 1 LWN.net) returned HTTP 200 on direct fetch with browser UA and were saved manually:
- `openai.com--index-how-we-measure-alignment--76e8e517.md`
- `openai.com--business-customer-stories-intuit--a0f10973.md`
- `openai.com--business-customer-stories-pillsbury--34afae1a.md`
- `lwn.net--articles-1111447--7bee9dbe.md` (short LWN brief; body = full available text)

Checkpoint `latest.json` + timestamped archive updated in place (unsaved_articles → saved_articles, `recovered_by_agent: true` flags).

## Notes
- `scan.blogs_scanned=0` with `total_new=27` — known blogwatcher reporting quirk; article list populated correctly.
- Downstream handoff: blog-triage should prioritize the OpenAI alignment-measurement post (candidates: `concepts/ai-evaluation`, alignment pages), the Sierra Pinecone agent post (`entities/sierra`-adjacent, agent-harness research), and the Goedecke math post.
