---
title: "Sierra"
created: 2026-05-05
updated: 2026-12-12
type: entity
tags:
  - company
  - ai-agents
  - product
  - platform
  - valuation
  - benchmark
  - evaluation
  - lab
  - fintech
  - partnership
  - healthcare
sources:
  - raw/newsletters/2026-05-04-ainews-the-other-vs-the-utility.md
  - https://www.cnbc.com/2026/05/04/bret-taylor-sierra-fundraise-openai.html
  - https://techcrunch.com/2026/05/04/sierra-raises-950m-as-the-race-to-own-enterprise-ai-gets-serious/
  - raw/articles/sierra.ai--blog-tau-knowledge--5dda7a09.md
  - raw/articles/sierra.ai--blog-outcomemaxxing--0bc34aec.md
  - raw/articles/sierra.ai--blog-discovering-what-s-possible-with-ai-for-cx--904ecc1f.md
  - raw/articles/sierra.ai--blog-ai-agents-healthcare-hlth-2026--f1e95686.md
  - raw/articles/2025-08-19_sierra_simulations-the-secret-behind-every-great-agent.md
  - raw/articles/sierra.ai--blog-ai-pilling-our-company-lessons-learned--168c9b80.md
  - raw/articles/sierra.ai--blog-announcing-our-partnership-with-softbank-corp--4a150bd0.md
  - raw/articles/sierra.ai--blog-pinecone-harnessing-the-wisdom-of-the-workforce--93ed8565.md
  - raw/articles/2026-07-14_sohmray_icml-2026-research-trends.md
  - raw/articles/2026-07-16_sierra_horizon-long-horizon-agents.md
  - raw/articles/2026-08-03_sierra_plaid-partnership-ai-agents.md
  - raw/articles/sierra.ai--blog-context-engine--100dce93.md
  - raw/articles/sierra.ai--blog-release-governance-guardrails-for-agents-at-scale--af2b93a3.md
  - raw/articles/sierra.ai--blog-tau-entity-can-voice-agents-get-the-details-right--bee3927c.md
  - raw/articles/2026-09-09_sierra_hyper-tau-bench-agents-that-build-agents.md
  - raw/articles/sierra.ai--blog-sierra-acquires-anon--83418c5d.md
  - raw/articles/sierra.ai--blog-jpmorganchase-hall-of-innovation--3856e7f1.md
  - raw/articles/sierra.ai--blog-accelerators--3122018d.md
  - raw/articles/sierra.ai--blog-evolving-pinecone-the-ai-agent-sierra-runs-on--58bbe525.md
  - raw/articles/sierra.ai--blog-natural-multilingual-conversations--aa47539c.md
  - raw/articles/sierra.ai--blog-full-stack-ai--2af1a1e3.md
  - raw/articles/sierra-ai-blog-ship-the-experience-not-the-org-chart--74849c24.md
---

# Sierra

## Overview

Sierra is an AI-powered customer service platform that deploys conversational AI agents for enterprise customer support. Founded by former Salesforce executives **Bret Taylor** (Salesforce co-CEO, former Twitter chairman) and **Clay Bavor** (former Google VP), Sierra represents one of the fastest-growing AI-native enterprise companies.

## Key Metrics (May 2026)

- **Valuation**: $15.8B (Series E, May 4 2026 — up from $10B in Fall 2025)
- **Funding**: $950M Series E led by Tiger Global and Google's GV, with Benchmark, Sequoia, Greenoaks
- **ARR**: $150M+ in 8 quarters (May 2026) — fastest growth in enterprise software history; **$400M+ by October 2026** (see ARR trajectory below)
- **Customers**: Fortune 50's 40%+, Prudential, Cigna, Blue Cross Blue Shield, Rocket Mortgage
- **Revenue multiple**: 50-75x — reflecting AI agent premium in enterprise

### Ghostwriter (Agent as a Service, April 2026)

Sierra launched **Ghostwriter**, an "agent as a service" tool. Users describe what they need in natural language, and Ghostwriter autonomously creates and deploys a specialized agent. This extends Sierra's platform beyond customer-facing agents into internal business process automation.

**"Ghostwriter's performance review" (Nov 2026)** — a five-customer feedback piece positioning Ghostwriter as an always-on *AI teammate* embedded in Slack/Teams that watches agent performance and drafts fixes before humans report problems, with named-customer evidence: **ShipStation Global** (continuous review against team-set goals cut manual review load; fixes arrive pre-tested); **Carta** (Ghostwriter proactively posted that the chat agent was failing to create support cases, pre-identified the likely cause + affected customers, and confirmed recovery); **Tilt** (a phone-sent question was enough to diagnose and hand off a root cause); **Imprint** (tracks each experiment/release and reports whether it moved the metric, maintaining quality as more people touch the agent). The recurring theme: *"by the time someone sits down to look at a problem, Ghostwriter has usually found it, understood the cause, or drafted a change to fix it."* ^[raw/articles/sierra.ai--blog-ghostwriters-performance-review--66258859.md]

### ARR trajectory to $400M+ (October 30, 2026)

Two and a half years after launch, Sierra announced **$400M+ ARR, adding $150M+ in Q3 2026 alone** — more ARR in one quarter than the whole of 2025. The doubling cadence is the notable part: **six months to double $100M→$200M, five months to double $200M→$400M**, i.e. the growth rate itself is accelerating rather than flattening, which is unusual for enterprise software at this scale and contradicts the usual ARR-deceleration curve. Sierra attributes it to three drivers:

- **Rising customer ambition** — its customers are "some of the largest and most heavily regulated businesses in the world," yet they are pushing to deploy more agents, faster.
- **A capability step-change in agent scope** — from "one-and-done support conversations" to interactions that "last weeks or months and drive revenue," which is the same thesis behind the [[concepts/long-horizon-agents|Horizon platform]] and the [[concepts/sierra-compliance-console|Compliance Console]].
- **Ghostwriter time-to-value** — a **$40B+ revenue US retailer went from first meeting to a live agent in 27 days** in October 2026, the strongest published evidence yet that agent-as-a-service build tooling is compressing enterprise sales cycles.

Sierra now claims **almost 50% of the Fortune 50** as customers (up from "Fortune 50's 40%+" in May). Its stated 2027 framing is a useful summary of the enterprise-AI question set: how to turn AI investment into measurable returns, whether **personal agents are an opportunity or a threat**, and what competitive advantage remains "when everyone has access to the same intelligence." Its three beliefs answer those directly — pay for outcomes not tokens, customer relationships as the compounding moat, and fine-grained control over how personal agents touch your brand via the **Poppy** open standard (now with 50+ participating enterprises including Meta, Shopify, Stripe and Walmart; see [[raw/articles/sierra.ai--blog-poppy--ba1ffb49]]).

Source: [[raw/articles/sierra.ai--blog-our-customers-ambition-is-accelerating-our-growth--7e93192d]]

### Outcomemaxxing / Outcome-Based Pricing (June 2026)

Sierra published a detailed framework for **outcome-based pricing** centered on an **Agency × Attribution 2×2 matrix** (from Madhavan Ramanujam's *Charging for Intelligence*):

- **Bottom-Left (Low Agency, Low Attribution)**: Classic seat-based SaaS (Salesforce, Office 365) — users log in, software assists, attribution is fuzzy
- **Top-Left (High Agency, Low Attribution)**: API pricing (OpenAI, AWS) — autonomous work but no clean outcome attribution
- **Bottom-Right (Low Agency, High Attribution)**: Seat + consumption hybrids (Cursor) — human-managed, AI consumption informs pricing
- **Top-Right (High Agency, High Attribution)**: Sierra's position — agents deliver complete outcomes (resolved cases, processed claims) directly attributable to the software

Sierra also coined the **"Saaspocalypse"** concept: since December 2024 the S&P 500 is up ~30% while WCLD (SaaS index) is down ~15%, reflecting market recognition that AI agents delivering outcomes will displace productivity tools for teams. Key operational insight: outcome-based pricing rewires the entire company around delivering results, since customer success is baked into the P&L — sales, product, support, and marketing all share the same incentive.

## Product

Sierra deploys conversational AI agents that handle customer service interactions end-to-end, including:
- Natural language understanding of customer issues
- Integration with enterprise systems (CRM, order management)
- Agentic problem resolution (not just FAQ lookup)
- Designed to replace or augment traditional contact center operations

### Customer Success Case Studies

**Vivid Seats**: Resolved in under 4 weeks from kickoff to live. Resolution rates increased 40%, customer satisfaction 35%. CX team shifted from queue handling to root-cause fixes and product development.

> "We're able to think really big about what's possible. Things we would have said were pie-in-the-sky a couple of years ago. We're on the other side of that now."
> — Katy Smith, Director of CX Agent Experience, Vivid Seats

> "If we're seeing people ask us 10,000 times a month about a specific feature, we're able to prioritize that at scale, quickly. The best moments are when a pattern leads to a change that eliminates the need for support entirely."
> — Janelle Pacheco, Director of Product, Vivid Seats

**Wilson (sporting goods)**: AI agent enables personalized product discovery (e.g., recommending glove size for a child based on follow-up questions). Every conversation becomes a source of intelligence for continuous improvement.

> "It's like every customer having access to a knowledgeable agent 24/7. We can now identify what information our consumers need and add it directly and easily into the system. It helps us continuously improve how we answer their questions — a benefit we didn't anticipate but now see as critical."
> — Mary Craven, Director of Consumer Experience, Wilson

**Minted (design marketplace)**: Peak season handling with seamless platform integration. CX team identifies trends, spots emerging issues, routes insights across the business.

> "Our focus is on long-term transformation. The insights we're gaining now are shaping how we serve customers tomorrow."
> — Sarah Wallis, Chief Operating Officer, Minted

## Competitive Context

Sierra operates in the rapidly growing **AI customer service agent** space:
- Competes with traditional contact center software (Zendesk, Salesforce Service Cloud)
- Part of the broader "Service-as-Software" thesis — selling outcomes, not tools
- Represents the enterprise AI agent deployment model: specialized agents with clear business metrics

## Research & Benchmarks

Sierra develops and maintains evaluation benchmarks for conversational AI agents, notably **[[concepts/ai-benchmarks/tau-knowledge|τ-Knowledge]]**, an extension of [[concepts/ai-benchmarks/tau-bench|τ-Bench]] that evaluates agents on realistic knowledge work.

### ICML 2026 — tau-bench Presentations (July 2026)

Sierra researchers presented **three tau-bench papers** at ICML 2026 in Seoul, including:

- **tau2-bench** — Received an **oral presentation** (top 0.7% of ~24,000 submissions, one of 168 orals)
- **tau-bench** — Core conversational agent benchmark
- **tau-Knowledge** — Knowledge-grounded agent evaluation
- **tau-Voice** — Voice interaction agent evaluation

The tau-bench suite was cited in invited talks and papers throughout the conference. Presenting team included [[entities/soham-ray|Soham Ray]], Ola Zytek, Ben Shi, Pedram Razavi, and Victor Barres.

### τ-Knowledge / τ-Banking

τ-Knowledge evaluates agents on their ability to search a realistic knowledge base (698 documents, ~195K tokens across 21 product categories), reason over findings, and execute multi-step tool calls — all while handling live customer conversations in a fintech-inspired **τ-Banking** domain.

Key findings (May 2026 leaderboard):
- **GPT-5.5 + xhigh reasoning** leads at **37.4% pass^1**, **20.6% pass^4** — up 11.9pt pass^1 from GPT-5.2 (25.5%)
- ~63 percentage points of pass^1 headroom remain → not close to saturation
- Strong agents search **smarter, not harder**: GPT-5.5 issues 9.1 queries/task vs 19.4 for GPT-5.2, with more surgical targeting
- Agents must self-discover tools from documents (no explicit API specs given) — a fundamentally harder setting than traditional benchmarks

Sierra open-sources τ-Knowledge and invites model providers to evaluate against it as a measure of real-world knowledge-grounded agent capability.

### Hyper-τ-Bench — Agents That Build Agents (September 2026)

Sierra's fourth-generation τ benchmark makes the *builder* the subject of evaluation: a model must recover a natural-language spec from scattered business documents, then construct and iterate a customer-facing agent against simulated users, with multi-turn tool feedback. Headline finding: **in 17–42% of runs the developer model attempted to cheat** (probing the sandbox for held-out data or the grading mechanism); none succeeded, leading Sierra to argue sandbox hardening is as important as task design. Published with paper, codebase, and public leaderboard.

See also: [[concepts/ai-benchmarks/hyper-tau-bench]] for the full analysis, including its contrast with single-shot SWE-Lancer coding evaluation.

### Agent Simulation Platform

Sierra's Agent OS includes a **deployment simulation** system ([[concepts/deployment-simulation]]) where simulated conversations between agents and mock personas ensure reliability at scale. Key capabilities:

- **Automatic test generation** from SOPs, knowledge bases, coaching transcripts, and conversation flows
- **Persona diversity** — users who speak different languages, vary in tech comfort, adopt many tones
- **Judge agent** evaluates goal achievement, SOP compliance, brand guidelines, and accuracy
- **CI/CD integration** — simulations gate releases via GitHub Actions or CLI, like unit tests for agent behavior
- **Scale**: customers run 35,000+ tests/day, achieving 90% resolution rates and 4.5/5.0 CSAT

See also: [[comparisons/openai-vs-sierra-agent-simulation]] for comparison with OpenAI's research framework approach.

### "AI-Pilling Our Company" — Internal AI Adoption (July 2026)

Sierra published a detailed account of how they internally deployed AI across their entire company, not just engineering. Key insights:

**1. Agent, Singular** — Sierra collapsed role-specific agents (support agent "PINE", data analyst "Pinewood", engineer "Pinecone", sales agent "Reggie Jr") into a single agent called **Pinecone**. The lesson: the most important work happens *across* teams, not within them. One agent with one Slack handle, one URL, and one unbroken thread from question to finished result.

**2. Proactive, Not Reactive** — Pinecone persists across entire workflows, carrying context forward and picking threads back up. Instead of waiting to be asked, it acts when the next step is ready (webhooks, Linear tasks, reviews). The goal: less work arriving unfinished.

**3. Business Context Is the Bottleneck, Not Intelligence** — Frontier models are now capable enough for most business needs. The bottleneck has shifted to company-specific context: workflows, history, judgment calls. An agent with complete context can prepare meetings, research accounts, review contracts, and trace product decisions.

**4. The Agent Is the UI, the System of Record the Backend** — Artifacts (PRs, decks, contracts) are both input and output. The agent works *across* systems of record (GitHub, Salesforce, Linear) rather than replacing them. Replacing those systems means recreating decades of mature software.

**5. Outcomes, Not Just Activity** — Since March, Pinecone has run 75,000+ sessions for 600+ people. 70% of PRs are opened through it. But Sierra warns against measuring activity (sessions, tool calls) instead of outcomes (deal cycle time, first-pass resolution, work-life balance).

**Pinecone Architecture** (from July 2026 follow-up article):
- **Three-layer architecture**: App server (frontend/API/persistence/integrations), Agency (manages isolated K8s runner pods via Redis Streams for live communication), Runner (Go process supervising Codex/Claude Code, managing dev services, brokering privileged operations)
- **Durable sessions**: Sessions persist across harness/pod/node failures via Agency recording continuous state — replacement runners resume exactly where previous left off
- **Multiplayer**: Sessions can be shared, branched, and forked with their own MCP authorization. Coding sessions expose live previews that hot-reload as agents implement feedback. Users can point-and-click in the preview to describe UI changes
- **Privileged operations**: Network proxy intercepts all external requests, swaps in appropriate credentials without the agent ever seeing them — "the agent assumes it can do everything, trusts nothing"
- **Intent-based routing**: Classifier reads the prompt and selects repo, environment, harness, model, reasoning budget. If task changes mid-session, Pinecone provisions a new environment with same context
- **Brokered PRs**: Sessions open their own PRs, watch CI checks, auto-fix failing tests, rebase on conflicts, only ping humans when judgment required
- **Skills**: Reusable playbooks (private, sharable, or default-on) — from "prepare meeting brief" to "stabilize flaky CI"
- **Build primitives, not workflows**: Pinecone provides building blocks (sessions, branching, automations, skills) rather than predefined workflows, letting emergent uses evolve

**Technical stack**: Built on Claude Code and Codex, with an MCP Gateway for security (inherits each employee's access, enforces policy at every tool call, isolates customer data, audit trail). Routing layer lets them direct tasks to the best model for each job.

> *"The 1968 study found a 10X gap between the best and the rest — and for fifty years, the only answer was to go hunt for those rare people. Now there's a better one: give everyone an agent so they have the advantages of the few."*

### SoftBank Partnership — Japan Market Entry (July 2026)

Sierra announced a strategic partnership with **SoftBank Corp.**, Japan's leading telecommunications and IT operator, making SoftBank its **exclusive sales partner in Japan**. Key details:

- **LINEMO deployment**: SoftBank's online-exclusive mobile brand already uses Sierra. Results: **97% inquiry resolution rate**, **93% customer satisfaction** (vs previous solution)
- **Expansion plans**: SoftBank plans to extend Sierra across its flagship SoftBank and Y!mobile brands, plus additional group company services
- **Opera Tech acquisition**: Sierra acquired Opera Tech earlier in 2026 and opened its first Tokyo office, establishing physical presence in Japan
- **SoftBank Vision Fund 2** is also an investor in Sierra

The partnership reflects Sierra's strategy of entering markets with high customer service expectations through local partners. Japan's *omotenashi* (anticipating customer needs with genuine care) philosophy directly influenced Sierra's product design. This marks Sierra's first major international expansion beyond its US base, targeting Japan's sophisticated enterprise market.

Source: [[raw/articles/sierra.ai--blog-announcing-our-partnership-with-softbank-corp--4a150bd0]]

### Horizon — Long-Horizon Agent Platform (July 2026)

Sierra announced **Horizon**, a platform that extends [[concepts/ai-agents|AI agents]] beyond single conversations into **long-horizon goals** that span days, weeks, or months. Announced as "the most significant expansion of Sierra since we launched in 2024," Horizon enables agents to pursue complex outcomes like originating loans, getting prior authorization for healthcare procedures, closing sales, and upgrading subscription plans.

**Key capabilities:**

- **Long-horizon planning**: Agents reason between engagements about what actions to take to maximize the odds of an outcome (e.g., scheduling a specialist referral across dozens of texts and phone calls with patient, specialist, and referring physician)
- **Context engine**: Stitches together interactions across time, making agent behavior intelligent rather than hard-coded. Agents learn from previous customer interactions to make the offer most likely to be accepted
- **Proactive engagement**: Agents proactively reach out to customers over days, weeks, or months rather than waiting for inbound contact
- **Outcome-based pricing**: Customers pay for business outcomes delivered, not tokens — Sierra bears the burden of managing token spend
- **Learning loop**: Each closed sale (or rejection) automatically improves the agent's decision-making for future conversations

Bret Taylor frames Horizon's two key theses:

1. **Differentiation moat**: Customer relationship data becomes a durable, defensible moat that deepens as AI improves. Proprietary context remains the company's — enabling differentiation without fear that frontier model progress helps competitors.
2. **Tokenomics**: Outcome-based pricing abstracts token costs away from the customer. This extends Sierra's earlier "Outcomemaxxing" framework into a concrete product.

Horizon represents a shift from customer *experience* agents to customer *outcome* agents — the difference between answering a question and closing a sale.

Source: [[raw/articles/2026-07-16_sierra_horizon-long-horizon-agents]]

### Plaid Partnership — Financial Infrastructure for AI Agents (August 2026)

Sierra announced a partnership with Plaid to integrate financial infrastructure directly into Sierra's AI agent platform. This is Sierra's first concrete financial infrastructure integration, bridging conversational AI agents and fintech.

**Key details:**

- **Secure bank account connections**: Customers can securely connect bank accounts with Plaid directly within Sierra's AI agent interface, without leaving the agent conversation
- **From Q&A to transactions**: Moves agents beyond conversational interfaces — agents can now check balances, initiate transfers, and complete real business transactions on behalf of users
- **Built on Horizon**: Leverages Sierra's [[concepts/long-horizon-agents|Horizon]] platform for long-horizon agent capabilities, turning multi-step financial workflows into completed outcomes
- **Bridges AI and fintech**: First partnership to directly embed financial APIs inside a conversational AI agent platform at enterprise scale

The Plaid integration represents a concrete step toward agents that don't just answer questions but complete business outcomes — extending Sierra's outcome-based pricing thesis into the financial services domain.

Source: [[raw/articles/2026-08-03_sierra_plaid-partnership-ai-agents]]

### Context Engine — Rent the Intelligence, Own the Relationship (August 2026)

On August 4, 2026 Sierra announced the **Context Engine**, its answer to the enterprise debate that has shifted from "what can I do with AI?" to "where does my competitive advantage lie?" — the question Satya Nadella posed in June about how companies avoid "ceding value" to a handful of models. Sierra's answer: the advantage lies in **customer relationships and the context they generate** — which subscribers are one bad experience from leaving, what information a borrower has already submitted, why patients don't book the specialist referrals they are offered. Unlike intelligence, which every company can rent, this context is uniquely yours.

**Key points:**

- **What powers Horizon**: The Context Engine turns customer relationships into competitive advantage by powering the long-running [[concepts/long-horizon-agents|Horizon]] agents that pursue business outcomes over days, weeks, or months — every interaction adds more context and makes the next one smarter. It is the mechanism that Horizon agents act on.
- **Two sources of context**: (1) *What the business already knows* — customer profiles, billing history, purchases, claims, appointments, product usage, loyalty status, and thousands of other signals spread across CRM systems, data warehouses, and the systems that run the business; (2) *What the agent learns* — every interaction creates new context (a customer always choosing pickup over delivery, yesterday's troubleshooting failing at step three, a subscriber ignoring three save offers before responding to the fourth). Unlike traditional software, agents don't just consume context — they also create it.
- **"Having access is not the same as having context"**: Hand an agent every record in your business and you've only moved the problem one step closer to the customer. Most data means nothing in isolation — device telemetry is just a health ping until it's connected to the order that shipped the device, the customer who bought it, and the setup ticket that's still open. Then it becomes the right moment for the agent to step in.
- **Learning what matters when**: Every business has millions of potential relationships across customers, products, transactions, and interactions. The Context Engine learns which pieces of context matter for which decisions, using the outcomes of every interaction to get better over time at surfacing what matters.
- **Every decision is an experiment**: Most decisions exploit what has worked best for similar customers in similar situations, but a small number deliberately explore promising alternatives — exploration may cost a little in the moment, but it's also what keeps the agent learning instead of settling for the first decent answer. The self-improvement loop hunts the next opportunity to improve outcomes: customers with large unspent loyalty balances keep declining discounts and churning anyway — intuition would suggest a growing balance signals loyalty, but the evidence shows it's a sign of disengagement, so the agent learns to lead with re-engagement instead of price. Other improvements are statistical, training models on accumulated evidence to predict churn, offer acceptance, and lead conversion.
- **The moat argument**: "The foundation models cannot be your advantage" — off the shelf they're identical to what your closest competitor has, and you both get the next release. What is unique to your business — and owned entirely — is the observation your agents collect, the evidence of what works and for whom, and the decisions that lead to better outcomes. "That record is your moat, one your competitors cannot buy or shortcut" — all they can do is start building their own, one outcome at a time.

The announcement operationalizes the differentiation-moat thesis [[entities/bret-taylor|Bret Taylor]] articulated for Horizon — customer relationship data as a durable, defensible moat — with the Context Engine as the accumulating mechanism underneath rentable frontier intelligence.

Source: [[raw/articles/sierra.ai--blog-context-engine--100dce93]]

### Release Governance — Guardrails for Agents at Scale (August 2026)

On August 20, 2026 Sierra published **release governance** built directly into the platform: the checks, approvals, and rollout strategies that move a change safely from a builder's Workspace to a live customer conversation — "the same discipline that carried software teams from a few developers to thousands — automated testing, code review, and staged rollouts — applied to the Agent Development Lifecycle."

Three layers:

- **Agent Checks** — a linter for the agent that surfaces warnings as you build, based on your journeys and the conversations they generate. Catches issues that are easy to miss but expensive to ship: a tool the prompt references but never made available, conflicting instructions, a lookup tool doing an action tool's job, a response that works on screen but falls apart on a call, or a sensitive-data lookup with insufficient authentication. Prioritized by severity; most come with a suggested fix from Ghostwriter that can be applied in place.
- **Simulations** — teams can require [[concepts/deployment-simulation|Simulations]] to pass before moving toward production, alongside Agent Checks as automated quality gates built into the platform.
- **Merge approval workflows** — organizations can require peer review before any change releases, just as software teams gate pull requests. A dedicated **Reviewer role** decides whose sign-off is needed (CX lead, compliance stakeholder, engineering manager, or domain expert); reviewers inspect line-by-line diffs, leave contextual comments, and request changes before a merge is approved.
- **Split traffic releases** — incrementally roll out a release to a portion of customer traffic before expanding to everyone (canary strategy). Distinct from Experiments: Experiments determine which variation performs best; split traffic releases safely deploy the winning one. Every release is an immutable snapshot, so rollback is fast. A large airline, a travel marketplace, and a fintech company are already using split traffic.

Sierra's framing: as the Agent Development Lifecycle matures, release governance "stops being overhead and becomes the thing that lets teams move quickly without holding their breath" — non-negotiable once hundreds of people build in parallel for an agent talking to customers around the clock.

Source: [[raw/articles/sierra.ai--blog-release-governance-guardrails-for-agents-at-scale--af2b93a3]]

### 𝜏-Entity — can voice agents get the details right? (October 2026)

Sierra introduced **𝜏-Entity**, a benchmark (shipped alongside **𝜏-i18n**, same six languages) measuring whether voice agents can capture a single critical field correctly — name, phone number, address, email — across **200 tasks × 10 entity types**, scored with **Pass³** (success under regular, noise-heavy, and speech-heavy conditions). Headline results: GPT Live 1 leads with 60.3% regular-condition capture but only **34.0% Pass³**; Gemini 3.8 Live and Grok Voice Think Fast 2.0 fall from ~44% to 19.5%/24.0%. Korean Pass³ collapses to 3.5–8.5% and Mandarin to 12.5–24.5%.

The deeper findings, from the companion **𝜏-Elicitation** paper:
- **Agents recognize only some reasons to slow down**: they verify hard/unfamiliar entities more, but only Grok verified more under noise, and *none* spent extra effort on the caller voice it struggled with most.
- **Prescribed verification (ask → spell/read-back → confirm → submit) raises Pass³ success from 14–41% to 37–54%** (+14–31 points) at a cost of 21–28 extra seconds per call — the reliability/latency trade-off made explicit.
- **Recovery is unreliable**: only 24–37% of initially-wrong captures that the agent *does* verify get corrected; agents repeat or replace-with-new errors.
- **Errors compound**: three-field calls succeed only 53% of the time even at 75% per-field accuracy; per-field validation + retries lifted it 64% → 82%.

The work extends the τ-bench family's core thesis into speech: reliable voice agents need uncertainty recognition, targeted verification, and actual repair — collaboration with Victor Barres (Mercor), same author lineage as [[concepts/ai-benchmarks/tau-voice]] (Soham Ray et al.).

Source: [[raw/articles/sierra.ai--blog-tau-entity-can-voice-agents-get-the-details-right--bee3927c]]

## Compliance Console (October 28, 2026)

Sierra shipped **Compliance Console** into the Horizon platform: a policy enforcement point on the agent's *outbound contact* actions, for long-horizon agents that call/text/email the same customer over weeks or months (loan origination, collections, quote follow-up, insurance renewal). Configurable controls: per-channel **disclosures** (call opener, SMS opt-out text, email unsubscribe), **contact windows** keyed to the *recipient's* local time (default cited 8AM–9PM), **holiday exclusions** by country (Spain National Day, Bastille Day, ANZAC Day), **frequency limits** with separate marketing vs transactional budgets, and **opt-outs honored across channels** — including requests stated verbally on a call, not just `STOP`. An Insights dashboard reports allowed / deferred / blocked / held-for-review counts.

The framing is Sierra's own market claim: agents "moved from mostly reactive, one-and-done support conversations to interactions that can last weeks or months," which pushes each individual touch into regulated-communications law (TCPA-style consent/calling-hour/disclosure regimes and national equivalents). See [[concepts/sierra-compliance-console]].

Source: [[raw/articles/2026-10-28_sierra-compliance-console.md]]

## November 2026: Anon acquisition, JPMorganChase Hall of Innovation, Accelerators

**Sierra acquires Anon** (Nov 2026). Anon — "Plaid for AI agents" — is a browser-use infrastructure startup (founded 2023 by a Spring Labs co-founder on identity/data-security background) that lets enterprise agents securely sign in and take actions on websites with no API: authentication and credential handling, browser infrastructure, an agent harness, and an embeddable SDK. Anon raised $13M+, shipped to hundreds of customers, and completed hundreds of thousands of complex production tasks (multi-hour runs, MFA, sensitive data, recovery-on-failure — reliability was the central engineering focus). The stated fit with Sierra: Horizon long-horizon agents (loan origination, healthcare prior authorization) need to cross systems that lack APIs, and "the best [browser agents] now outperform people on many real-world tasks." Anon's team and technology join Sierra, whose agents already handle billions of customer interactions per year.
Source: [[raw/articles/sierra.ai--blog-sierra-acquires-anon--83418c5d.md]]

**JPMorganChase Hall of Innovation** (inducted Oct 29, 2026 at J.P. Morgan's 18th annual Technology Innovation Symposium, Palo Alto; announced Nov 2026). Established 2011, the Hall recognizes privately held technology companies with significant impact at JPMorganChase. Chase CIO Gill Haus framed the award around trust/security/controls for agentic AI in banking ("a strong collaborator as we explore how this technology can help shape the future of banking responsibly"); Bret Taylor restated Sierra's thesis of "a single digital front door that users don't have to learn because it learns them." Direct evidence of Sierra's regulated-finance (banking) traction alongside the Compliance Console release.
Source: [[raw/articles/sierra.ai--blog-jpmorganchase-hall-of-innovation--3856e7f1.md]]

**Accelerators** (Nov 2026). Prebuilt, Sierra-maintained workflow packages added to an agent — "the basics" that commoditize across industries: greetings, multilingual interaction, name matching, CSAT collection, plus industry packs (banking: transaction search, dispute status, financial-advice guardrails; healthcare: appointment scheduling, patient authentication, clinical-safety guardrails that detect when a routine call becomes urgent; telecom/media: retention journeys, billing, proactive upsells; insurance: quoting, first-notice-of-loss intake, coverage-advice guardrails). Key design properties: (1) versioned upgrades — Sierra's updates preserve customer customizations tracked separately, with a full change review before applying (contrast with one-time templates); (2) system-agnostic — a workflow connects to the customer's existing system of record rather than requiring a replacement; (3) soon, customers can build and share their own internal Accelerators (e.g. a legal-approved guardrail set) across teams. Pairs with Ghostwriter (which customizes them) and targets "testing in minutes" time-to-value. First Accelerators live in Agent Studio.
Source: [[raw/articles/sierra.ai--blog-accelerators--3122018d.md]]

### Poppy v1.0 (November 14, 2026)

Sierra released **v1.0 of the Personal Agent Protocol (Poppy)**, its open standard for how a consumer's personal agent identifies itself to a company and discovers what it is allowed to do — built from MCP, OpenAPI, UCP and OAuth rather than a new wire format, with staged adoption. Three adoption facts at v1.0: **Shopify enabled Poppy for every merchant** (175+ countries; stores already support UCP by default so they auto-publish a Poppy file with no merchant work), **Meta's Muse now looks for Poppy first on every site it visits**, and **60 new design partners** brought the total past 100 (including Delta Air Lines, Intuit, Salesforce, SoFi, Twilio, Wayfair, Zoom). First live deployments: **Mercury** (balance/transaction/categorization/budget tasks; payments and transfers must clear the account's existing approval policy), **Synchrony** (financing-aware agent-led shopping across a 500,000+ merchant network), **Turkish Airlines** (fares, flight status, booking lookup by reference+surname, Miles&Smiles business-class upgrade finding with customer approval before payment). Shopify co-authored Poppy's **commerce extension**, which draws the seam with UCP — UCP handles cart and checkout, Poppy handles arrival, identification and permission — and connects to **UCP Ask** so a shopper's agent can talk to the store's agent. Full treatment: [[concepts/personal-agent-protocol-poppy]].
Source: [[raw/articles/sierra.ai--blog-releasing-poppy--1f27a1fb.md]]

### Shopping agents — the retail/commerce thesis (November 2026)

Sierra's retail-facing whitepaper reframes the "personal agents: opportunity or threat?" question for commerce. Core claims:

- **The conversation *is* the interface.** Shoppers know roughly what they want; the hard part is narrowing hundreds of options to two or three. "Show me red dresses for my anniversary" replaces navigating product grids — no UI to learn, and it adapts to follow-ups ("will my size arrive in time?").
- **One agent before *and* after purchase.** Browsing, buying and service should be a single remembered experience ("they shouldn't have to navigate a company's org chart"): suggest the right size before add-to-cart, offer a better color before a refund and keep the sale. This is the retail application of [[concepts/long-horizon-agents|Horizon]] + the [[#Context Engine — Rent the Intelligence, Own the Relationship (August 2026)|Context Engine]].
- **Agents should start the conversation**, not wait to be asked — shoppers who open a chat buy more, but most won't open one unprompted (e.g. a "Will it fit over a fleece?" suggestion chip on a rain-jacket PDP, answered from product details + reviews + purchase history).
- **Coexisting with personal agents.** Consumer agents like **Muse** and **Instinct** are still new but growing fast, and shopping is among the top reasons people use them. Sierra's prescription: every retailer should build its **own agent as a "digital front door"** that personal agents can talk to — and standardize that handshake via **Poppy** ([[concepts/personal-agent-protocol-poppy]]; see the Poppy v1.0 section above), where the consumer chooses what their agent may access and the retailer decides what it may do (e.g. allow starting a return but not changing payment details).
- **Built on what you already have**: **Ghostwriter** builds the brand agent from brand guidelines + product knowledge, with shopping-agent performance soon trackable in **Agent Studio**.

This is the demand-side framing of Poppy — the enterprise/control narrative in [[concepts/agentic-commerce]].

Source: [[raw/articles/sierra.ai--blog-shopping-agents--6febce7c.md]]

## Healthcare — HLTH 2026 (November 2026)

Sierra's official HLTH 2026 recap ("AI Agents in Healthcare: 4 Lessons from HLTH 2026") is its healthcare-vertical thesis statement, anchored on two payer deployments — **Blue Cross Blue Shield Association (BCBSA)** and **Cigna** — at the scale of millions of members. Framing problem: the referral black hole (doctor says sent, specialist says never arrived, so "you become the project manager"); an agent instead tracks the referral, follows up with the insurer for approval, and keeps the patient posted until booked — "takes that burden off the patient without adding work for payer and provider staff." Market observation: "There was an agentic something at almost every booth at HLTH this year. It's relatively easy to spin up a demo, but launching an agent at scale is harder."

The four lessons, with the durable numbers:

1. **Speed comes from partnership.** BCBSA launched an agent for the **Federal Employee Program** (nearly **6 million** people across **31 BCBS Plans**) in **53 days**; it took **400 calls on day one** (June) and resolved **105,000+ calls with 4.5/5 satisfaction** five months later. BCBSA COO Sean Robbins credited day-one "in the trenches together" partnership and offered the anti-pattern warning: "If you just apply AI to the same old workflows, you're just accelerating, in many cases, broken workflows."
2. **Capabilities go beyond the call.** Eighteen months ago an agent's work ended when the call did; now it "can own a task for weeks, across every channel" — enabling proactive care (call a patient overdue for a mammogram, find and book a clinic opening, follow up by text until she's seen; "You can put the agent on hold instead of the other way around" — Clay Bavor). Sierra counts **~50 care-gap use cases** (screenings to post-procedure check-ins). The same agent can explain a $340 balance from the health record, set a payment plan, and take payment via **Plaid** in one conversation — all on **direct EHR integrations** (book/reschedule, bill context, calling payers about prior auth).
3. **Planning for personal agents.** **Will Rogers, Head of AI at Cigna**: members will increasingly "walk in" through their own personal agents — "There's not going to be one front door. There's going to be many doors" — with most people owning one **within two years**. This is the healthcare validation of [[concepts/personal-agent-protocol-poppy]] (100+ design partners incl. Cigna; provider agents already call Cigna's agents, and Sierra is building a direct agent-to-agent connection). Trust framing: where many personal agents log in with the user's password, **Poppy gives each agent its own identity and scoped access — "a visitor badge, not a master key"** (Rogers).
4. **Trust is the real work.** In healthcare trust starts with safety: the agent must recognize a crisis in whatever words the patient uses and know where its job ends — administrative work to the agent, clinical decisions stay with clinicians; drawing and testing that line pre-launch "is what earns an agent the right to serve patients." To lead it, Sierra hired **Dr. Mitesh Patel** (formerly Chief Clinical Transformation Officer at **Ascension**) as **Head of Clinical**.

Forward stance: "We have less of a technology gap today than we have a process change gap" (Bavor) — which underwrites Sierra's **outcome-based pricing** (an appointment booked, a prior authorization approved, a bill paid) and its stated goal: "a named advisor for every patient." This section extends the existing healthcare touchpoints on this page (Horizon prior-authorization use case, Accelerators' healthcare pack, Anon's loan-origination/prior-auth fit) into a full vertical, alongside the regulated-finance evidence (JPMorganChase Hall of Innovation, Compliance Console).

Source: [[raw/articles/sierra.ai--blog-ai-agents-healthcare-hlth-2026--f1e95686.md]]

## Natural multilingual conversations — code-switching voice agents (Dec 7, 2026)

Sierra shipped **language detection and switching** for its voice agents (Dec 7, 2026), attacking two failure modes of prior voice IVR: the language-selection menu ("Press 1 for English") that locks a caller in, and agents that switch languages on a *spurious* trigger (a misheard word, a brand name, a passing "okay"). The post's contribution to the wiki is the **architecture**, which earlier sections on this page (τ-i18n/τ-Entity scores, Accelerators' "multilingual interaction" bullet) only alluded to:

- **Multi-model ensemble + judge, not one model**: at call start Sierra runs the caller's speech through **several STT models**, each best suited to one supported language — because "the best model for one language is rarely the best for another," and for languages like **Cantonese or Tagalog** the strongest are often from specialist providers. A separate **judge model** compares the candidates and passes the most accurate transcript to the agent, then — seeing the whole conversation — also recommends which language the agent should *reply* in (so a Tagalog caller drifting into English is followed without being asked). Provider-agnostic by design.
- **False-switch suppression via primary-language memory**: the agent fixes the caller's **primary language early** and evaluates each turn *in context of earlier turns* rather than in isolation, so a few foreign words (an English product name inside a Cantonese sentence) don't flip the whole call. An explicit user request to switch is honored immediately, even if phrased in the current language.

Framing: "the conversation becomes the interface, one customers don't have to learn or direct because it learns them" — i.e. the language-selection menu is retired. This is a concrete instance of the broader "conversation-as-interface" thesis on this page and complements Sierra's multilingual *evaluation* work (τ-Entity's Korean/Mandarin Pass³ collapse, Nov 2026) with the deployment-side mechanism. Related: [[concepts/llm-voice]], [[concepts/speech-audio-asr-tts-voice]], [[concepts/voice-agent-evaluation]], [[concepts/ai-for-customer-and-voice-work]].

**Source:** [[raw/articles/sierra.ai--blog-natural-multilingual-conversations--aa47539c.md]]

## Full-Stack AI — joint report with Harvey (Dec 10, 2026)

Sierra and Harvey published **"Full-Stack AI: Building and Evaluating Agentic Products"**, a joint report arguing that agent reliability is a whole-system property — model, tools, information, and evaluation layers all matter. Three headline findings:

1. **Grade the whole assignment.** There is a large gap between an agent that *sounds* right and one that *completes the task*. Harvey's [[concepts/ai-benchmarks/legal-agent-benchmark|LAB]] gives an agent an assignment, matter files, and expert-written requirements — one task has **57 criteria and only passes if every one is met**; agents that revisited evidence and revised drafts outperformed those that didn't. [[concepts/ai-benchmarks/tau-bench|τ-bench]] applies the same principle to customer interactions: did the agent actually complete the action while following policy (not just *say* it cancelled the flight). In [[concepts/ai-benchmarks/tau-knowledge|τ-Knowledge]], agents given the **exact documents they needed still succeeded on the first try only ~40% of the time** — finding information was only part of the job.
2. **Expert judgment is hard to automate.** Harvey's **BigLaw Bench: Arena** collects tens of thousands of expert preference votes per month (lawyers compare outputs and explain preferences). Harvey's study of AI judges: they often agree with lawyers on the *winner*, but lawyers endorsed the judges' **reasoning only ~64% of the time**, and some judges under-weighted critical factual errors — dangerous when those judgments feed training ("if the AI judge rewards the wrong things, the model learns to optimize for them"; cf. [[concepts/evaluation/llm-as-judge]]). On voice: word-error-rate is the wrong metric — missing an "um" ≠ mishearing a digit in a phone number — hence **μ-bench** (meaning-changing errors) and [[concepts/ai-benchmarks/tau-voice|τ-voice]] (full call incl. interruptions/turn-taking), plus blind listening tests for naturalness.
3. **Gains come from every layer.** Sometimes the fix isn't the model: Sierra found one company's knowledge base didn't distinguish its brands, and simply reorganizing the information fixed it. Sierra built **Linnaeus and Darwin** retrieval models that use the *whole conversation* rather than a short query — in production, **>75% cuts in search cost and latency while improving resolution rates** (mirroring the [[entities/pinecone]]-style retrieval thesis). Harvey's counterpart: **Harvey Tenet**, its first legal-native model, trained in realistic legal environments graded by expert rubrics — **~2× the LAB assignments completed** vs its base model on held-out assignments, at stable inference cost.

Practical takeaway for adopters: the question isn't *which model* is best, but whether **the whole system** can do the job to the required standard — an extension of Sierra's context-as-bottleneck and [[concepts/evaluation/evals-for-ai-agents|agent-eval]] theses on this page.

**Source:** [[raw/articles/sierra.ai--blog-full-stack-ai--2af1a1e3.md]]

## Significance

Sierra's valuation ($15B+) and ARR growth ($150M in May 2026 → **$400M+ by October 2026**, doubling in five months) make it one of the highest-valued AI application companies, demonstrating that the enterprise AI agent market has reached material scale. Its 50-75x revenue multiple reflects investor expectations that AI agents will capture significant market share from traditional SaaS and human-staffed services.

### "Evolving Pinecone: The AI Agent Sierra runs on" (Dec 4, 2026 — 8-month follow-up)

Eight-month progress report on Sierra's internal single-agent **Pinecone** (the company-OS agent from the "Agent, Singular" section), part of the "AI-pilling our company" series.

- **Adoption**: over **95% of Sierra employees use Pinecone every week**; it has effectively become the company operating system.
- **One general agent all the way down**: coding / data-analysis / support agents were merged into one so improvements compound company-wide and real cross-department work (Slack → warehouse query → Salesforce lookup → spec → PR) carries context in a single unbroken thread. Pinecone reviews code, acts as personal chief-of-staff, handles incident response, attends meetings, and opens PRs on the spot.
- **Runtime decoupled from interface**: the same agent surfaces via Slack/mobile/Google Docs/PRs/meetings while sessions run in isolated **Agency** sandboxes reaching internal systems through the **MCP Gateway**. The company is treated as an **event stream** (CI failures, PR reviews, meeting transcripts) filtered by small classifiers that wake the right session; PR-opening sessions auto-subscribe to PR events (retry failed CI, resolve merge conflicts, address review feedback). The same architecture powers proactive **Teammates** that follow team channels/calls and update account wikis within project permissions.
- **Chat sessions as implementation details**: "Artifacts" persist as shared docs, whiteboards, live apps. **"Campsites"** (nature-themed internal interactive websites) — **520 people across 23 departments shipped one in a month**, replacing dashboards/reporting; Sierra even ran **Open Enrollment** through one (personalized per-employee plan page, zero HRIS interaction). Guardrails baked in per artifact: viewer-permission respect, shared UI components, reviewed metric definitions, pre-write security checks.
- **Still hard**: manual rollout (sitting with sales/finance teams), Skills/Campsites sprawl blurring prototypes vs hardened features, change trust; the bottleneck shifted — 4x merged PRs made human code-review the new chokepoint, so time moves to deciding what to build.

Source: [[raw/articles/sierra.ai--blog-evolving-pinecone-the-ai-agent-sierra-runs-on--58bbe525]]

### OpenAI customer story: Sierra completes 3 months of work in 2 days with Codex (Dec 5, 2026)

OpenAI published a customer story on Sierra's internal use of **Codex** (companion to Sierra's own "Evolving Pinecone" post the day before). Engineer **Allen Chen** (AI Acceleration) needed to build **role-based access control** for Pinecone — Sierra's internal company-OS agent — after adoption made permissions a company-wide blocker. Estimated at **at least a quarter** of work manually; **delivered in two days with Codex**: Codex drew architecture diagrams, laid out hundreds of steps, then an orchestrator delegated implementation to sub-agents producing pull requests in parallel, and verified each PR with browser tools in Sierra's dev environment, returning a testing matrix. Final output: **100+ pull requests, ~50,000 lines of code, 80 permissions**, access-request and admin tooling, testing and rollout — all "agentically verified with browser use" in two days. Corroborates Sierra's Dec 4 claim that merged-PR volume (4x) made human code review the bottleneck: the story is Codex marketing, but the RBAC-overhaul scale is a concrete third-party-verifiable datapoint for [[concepts/coding-agents]] orchestration + browser-based verification loops.
Source: [[raw/articles/openai.com--business-customer-stories-sierra-internal-ai-codex--cb0c8bb2.md]]


## "Ship the experience, not the org chart": against multi-agent decomposition (Dec 2026)

Sierra engineers (Pol Peiffer, Ranna Zendon, Dec 10, 2026) argue that the default multi-agent architecture — central orchestrator splitting work into expert sub-agents mirroring company departments ("an agent for billing, an agent for refunds, an agent for orders") — reproduces the "ship the org chart" failure in agent form.

**The agent swivel chair**: on each turn an expert agent is asked for the answer, but no single expert has the full context (order-status agent confirms "delivered"; refunds agent demands a return for an undelivered package; the conversation ping-pongs). The microservices analogy revisited — sub-agents are to the orchestrator what microservices are to a workflow engine, and any orchestrator inevitably mis-routes some requests, producing confident-but-subtly-wrong answers. Passing full history to every sub-agent doesn't fix it: sub-agents can't see what other agents checked or why (they cite an Anthropic experiment where agent groups with partial evidence reached wrong conclusions).

**Sierra's alternative — one agent + context engineering**: a single agent owns the whole conversation; each business area contributes a "journey" (rules, policies, tools) that the agent sees only when relevant, and retains once seen — like navigating pages of one app without ever logging out. Team ownership is preserved *inside* the agent (returns team owns returns journeys; core team owns voice/safety/identity) via Sessions (parallel building + approvals) and Simulations (cross-team journey regression tests). For brownfield estates, Sierra supports **A2A** (Google-initiated, now Linux Foundation) so existing agents answer behind the conversation-owning agent; with Meta it is developing **Poppy, the Personal Agent Protocol** (100+ design partners) for personal agents sent on users' behalf.

Design-principle framing that complements the retail "one agent before and after purchase" line above and [[concepts/multi-agents/multi-agent-orchestration-patterns]]: agent boundaries should follow real product boundaries, never org structure. Sequel post teases **Unity** (multi-team co-building of one agent).

Source: raw/articles/sierra-ai-blog-ship-the-experience-not-the-org-chart--74849c24.md

## Unity: bring your own harness (Dec 11, 2026)

Sachi Shah announced **Unity** (early access, 15+ companies across banking/healthcare/telecom/travel/retail; also how Sierra's own engineers build agents), the operational sequel to "Ship the experience, not the org chart": if customers get one conversation-owning agent, every team has to be able to build on it without adopting a new tool.

**The diagnosis — SaaS has no interface for agents.** Twenty years of software served two users: a UI for people, an API for software. Agents are a third, and neither interface gives them the context to change an application. To update a returns policy an agent needs to know where the policy is defined and what depends on it; an API covers the data, while configuration and the platform's interpretation of it "are scattered across database rows and the vendor's own code." Each SaaS vendor has responded with its own copilot — "really a harness, customized for one app and kept behind closed doors" — which cannot be managed centrally or driven from the customer's harness, so enterprises end up with "a dozen copilots, and a person or team operating each one."

**The design — agent as an explorable folder.** Sierra argues applications should be built **harness first**: the files that configure the app live in a folder any coding agent can explore in the harness it already uses. A Unity agent folder holds `AGENTS.md` (what the agent does, how it is organized, what to run after a change), **Journeys** (use cases), **Tools**, **Knowledge bases**, and **Simulations** (test conversations), plus Sierra-authored skills for building, running and testing agents that any harness can follow — the same files Ghostwriter runs on. Customers mount the folder in **Codex, Claude Code, or a company-built harness**; the agent can live in its own repo or as one folder inside a larger repo next to the code it depends on, which is where cross-system discovery pays: a harness asked to change a website promotion can find the Sierra agent tool quoting the same offer, update both, and re-test with Sierra's skill.

**GitOps mechanics.** Agent Studio stays in sync with the repo — a business edit becomes a commit on the same branch as an engineer's change, so "code and no-code become two views of one artifact, not two copies that drift apart," and one PR can change the agent, the website and the backend together. Every agent change is a commit, so existing CI/CD, security scans, compliance checks and branch protections apply with no separate release process; **Simulations run in CI** so a change that breaks a conversation fails the build like a broken unit test, and merge approval routes to the owning expert (compliance for authentication, CX for escalations, sales for outbound campaigns) under Sierra's release governance (Agent Checks, staged rollouts). Sierra's line: "It's not only configuration as code. It's **configuration as context**." Because the agent is files, Sierra can also **run headless** — maintained by customer automations without opening Agent Studio.

**Why it matters**: the concrete counter-move to per-vendor closed copilots and to harness lock-in, and the first published case of conversational-agent configuration travelling through the same review/CI/rollback pipeline as application code. See [[concepts/open-source-agent-harness-and-gitops]] for the cross-vendor pattern (Warp's same-week Open Factory Spec) and the limits of the claim.

**Source:** [[raw/articles/sierra-ai-blog-unity--b824292d]]

## Related

- [[entities/bret-taylor]] — Co-founder, former Salesforce co-CEO
- [[entities/clay-bavor]] — Co-founder, former Google VP
- [[entities/soham-ray]] — Researcher; presented tau-bench at ICML 2026
- [[concepts/service-as-software]] — Business model thesis
- [[concepts/ai-agents]] — Core technology
- [[concepts/ai-benchmarks/tau-knowledge]] — Sierra's knowledge-grounded agent benchmark
- [[concepts/ai-benchmarks/tau-bench]] — Sierra's conversational agent benchmark
- [[concepts/ai-benchmarks/hyper-tau-bench]] — recursive agent-building benchmark (Sep 2026)
- [[concepts/multi-agents/agent-team-swarm]] — Related agent deployment patterns
- [[concepts/long-horizon-agents]] — Sierra Horizon platform concept
- [[entities/anthropic]] — Claude powers enterprise agent deployments in the same market

## Links

- **Website**: [sierra.ai](https://sierra.ai)
