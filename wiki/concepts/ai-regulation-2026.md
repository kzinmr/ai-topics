---
title: "AI Regulation (2026)"
type: concept
created: 2026-04-30
updated: 2026-12-30
tags:
  - concept
  - regulation
  - safety
  - security
  - policy
  - governance
status: complete
sources:
  - raw/newsletters/2026-11-14-open-source-ai-without-jensen-body.md
  - raw/articles/read.getsuperintel.com--2026-dec-29-one-fan-ai-anime-film-sony--8f3a1c2d.md
  - url: "https://www.wsgr.com/en/insights/2026-year-in-preview-ai-regulatory-developments-for-companies-to-watch-out-for.html"
    title: "2026 Year in Preview: AI Regulatory Developments (Wilson Sonsini)"
  - url: "https://www.multistate.ai/artificial-intelligence-ai-legislation"
    title: "State AI Legislation Tracker 2026: All 50 States"
  - url: "https://www.osborneclarke.com/insights/regulatory-outlook-january-2026-artificial-intelligence"
    title: "UK Regulatory Outlook January 2026 - AI"
  - url: "https://www.blockchain-council.org/news/ai-regulation-2026-us-federal-preempt-california"
    title: "AI Regulation 2026: US Federal vs California"
  - url: "https://www.gov.ca.gov/2025/09/29/governor-newsom-signs-sb-53-advancing-californias-world-leading-artificial-intelligence-industry/"
    title: "California SB 53: Frontier AI Safety Legislation"
  - url: "https://www.lexology.com/library/detail.aspx?g=a917b0b5-6d38-4aab-aee2-ee7f584f36c8"
    title: "New York RAISE Act Gets a California Makeover"
  - url: "https://www.ncsl.org/financial-services/artificial-intelligence-legislation-database"
    title: "NCSL AI Legislation Database"
  - raw/articles/2026-06-10_dario-amodei_policy-on-the-ai-exponential.md
  - raw/articles/apple.com--newsroom-2026-06-due-to-dma-siri-ai-delayed-in-eu-for-ios-27--dec9fef2.md
  - raw/newsletters/2026-06-14-welcome-to-the-agi-era-of-ai-governance.md
  - raw/articles/2026-07-14_demishassabis_frontier-ai-framework.md
  - https://x.com/i/article/2076946210397552640
---

# AI Regulation (2026)

> 2026 is a watershed year for AI regulation. Over 1,500 state bills introduced across the US, California's landmark frontier AI safety law in effect, the EU AI Act nearing implementation, and a new federal administration reshaping the national approach. The regulatory patchwork is both the biggest risk factor and most significant compliance challenge for AI companies.

## Federal US: The Threshold Problem (2026-10-18)

Anthropic's proposed AI safety bill drew HN attention (**165p / 165c**,
[item 50141429](https://news.ycombinator.com/item?id=50141429)) for a design flaw that generalises past
Anthropic: **its federal trigger only fires at 50 deaths or $1B in damages**, and the proposal would make
the **Commerce Department the only agency capable of stopping an AI model**
([Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropics-proposed-ai-safety-bill-only-kicks-in-if-50-deaths-or-usd1-billion-in-damages-are-on-the-line-proposal-would-effectively-make-the-commerce-department-the-only-agency-capable-of-stopping-an-ai-model),
2026-10-18).

Two objections from the thread are the reusable ones:

- **The bar is trivially crossed** (`serioussecurity`: *"$1B is a pretty easy bar to clear."*) — a
  threshold that a single large outage or a mispriced trading agent can clear is not an early-warning
  instrument; it is a post-mortem trigger. This is the same defect as "catastrophic incident" reporting
  in state law (cf. SB 53's incident reporting to the Office of Emergency Services, above) but made
  explicit and therefore countable.
- **Single-agency chokepoint** — concentrating all stop-authority in Commerce collides with that
  department's existing, *conflicting* role in AI policy: it already runs export controls and
  government-mediated model release (see [[concepts/ai-executive-orders]], Commerce/Lutnick handling of
  Claude Mythos 5 and the June 2026 Anthropic shutoff in [[concepts/sovereign-ai]]). An agency that
  promotes domestic AI competitiveness is a weak custodian of authority to halt it.
- A foreseeable regulatory-arbitrage consequence (`airstrike`): if "Certified Safe AI™" requires proving
  you can insure $1B in damages plus pass a compliance audit, the certification becomes a barrier to
  entry that only the largest labs can satisfy.

**Status:** proposal-stage only, single secondary source (Tom's Hardware), paywalled body not extracted.
Recorded as pending, not as settled policy. Cross-check against the federal preemption fight in the
State-Level Surge section above before citing.

## United States: State-Level Surge

### Scale
- **2026 (so far):** 1,561 AI-related bills introduced across 45 states (as of March 2026)
- **2025:** ~1,200 bills introduced, ~100 enacted
- **2024:** 635 bills introduced, 99 enacted
- **2023:** <200 bills introduced

The pace is accelerating dramatically. The most active areas: generative AI regulation, algorithmic accountability, AI in hiring/employment, and expanded protections against nonconsensual explicit deepfakes.

### California: The Leader

#### SB 53 — Transparency in Frontier Artificial Intelligence Act (TFAIA)
- **Status:** Signed September 2025, effective January 1, 2026
- **Scope:** Large frontier AI developers
- **Key requirements:**
  - Publish a "frontier AI framework" describing how safety standards are incorporated
  - Report catastrophic safety incidents to the Office of Emergency Services
  - Disclosure of risk assessments and third-party evaluator involvement
  - System card / model card publication for new or substantially modified models
- **Additional provisions:**
  - CalCompute consortium: public computing cluster for safe, ethical AI research
  - Whistleblower protections for AI safety researchers
- **Framework:** "Trust but verify" — companies self-certify frameworks, subject to incident reporting requirements

#### California AI Transparency Act (AB 1064)
- Requires generative AI systems with >1M monthly users to provide free detection tools
- Labeling and watermarking requirements for AI-generated content

#### AB-2564 — Surveillance Pricing Ban (July 2026)
- **Status:** Passed California State Assembly; pending action as of July 2026
- **Scope:** Bans "surveillance pricing" — charging a customized price to a specific consumer or group based, in whole or in part, on personally identifiable information collected through electronic surveillance
- **Design:** An easily evaluated test for surveillance pricing, with three carve-outs: higher rates when servicing a customer genuinely costs more; retention discounts for customers who cancel; and discounts based on criteria anyone can meet (early-bird specials), broad group membership (seniors), or loyalty-program participation
- **Context:** Backed by EFF and Consumers Union. The San Francisco Board of Supervisors' supporting resolution was stalled by a San Francisco Chamber of Commerce opposition letter; EFF rebutted the Chamber's objections (claims that the ban would end legitimate discounting) in a letter to the Supervisors — "privacy is a human right, and the idea that you should have to give up your privacy to get a fair price is just a fancy way of saying that privacy should be the exclusive preserve of people who can afford to pay more"
- **Cory Doctorow's framing:** "With surveillance pricing, businesses have finally found something AI can do way, way, way better than people: price gouging." AI clustering of behavioral data plus automated price experiments discovers each group's maximum markup — citing FTC research, Instacart's ~1/3 markups, and Delta's 2025 backtrack. Source: [[raw/articles/pluralistic.net--2026-07-30-pay-for-privacy--624b023a.md]]
- **Adjacent dimension:** Consumer-protection / price-discrimination law intersecting with AI — distinct from frontier-model transparency regimes (SB 53, AB 1064) but directly shaping the AI deployment environment

### New York: RAISE Act
- **Status:** Signed December 2025, amended early 2026
- **Key features:**
  - "Frontier AI framework" requirement (aligned with CA TFAIA terminology)
  - Quarterly catastrophic risk assessment submissions to regulator
  - Model card / transparency reports for new deployments
  - Ownership disclosure requirements
  - Incident response obligations
- **Key difference from CA:** Added incident response, ownership disclosures, and penalty structures not present in TFAIA

### Other Notable State Activity
- **Colorado:** First state AI law (SB 24-205) — AI in high-risk decision-making
- **Texas, Illinois, Minnesota:** Active AI bills in 2025–2026 sessions
- **22 states:** Enacted nonconsensual explicit deepfake laws

### California: Right to Human Customer Service Act (Dec 2026)

California added a **consumer-protection** AI rule that is unlike the frontier-model and deepfake statutes above — it regulates the *interface* rather than the model:

- **Effective January 1, 2027**, companies with **$500M+ in annual revenue** must let consumers **bypass customer-service chatbots** and reach a human, who must **pick up within 15 minutes**.
- Written by **Assemblymember Rick Chavez Zbur** (the "Right to Human Customer Service Act").
- **Penalties:** $5,000 for an initial violation, $10,000 for each subsequent one.
- **Weaknesses worth noting:** there is **no private right of action** (consumers cannot sue directly), and the law **exempts phone companies, ISPs, utilities, healthcare, and credit reporting** — precisely the sectors with the most notorious bot walls.

Reported by Cory Doctorow, *Pluralistic* ("Thank You, Come Again", Dec 5 2026). This is the clearest US example of the "conversational-UI as regulated utility" framing — a distinct regulatory dimension from the model-level and content-level rules elsewhere on this page. Raw: `raw/articles/pluralistic.net--2026-12-05-thank-you-come-again--8358fa5c.md`.

### Federal Landscape
- **119th Congress:** ~150+ AI bills introduced, none passed in 118th Congress
- **Trump Administration:** New AI Executive Order in 2025, shifting federal approach toward deregulation
- **Federal preemption debate:** Ongoing tension between states and federal government — will federal law override California and New York's frameworks?
- **No comprehensive federal AI legislation** passed as of April 2026

## European Union

### EU AI Act
- **Status:** Adopted 2024, phased implementation through 2027
- **Key milestones:**
  - August 2026: High-risk AI system rules originally planned for applicability
  - November 2025: EC proposed "Digital Omnibus" amendments extending HRAI applicability to December 2027
  - 2026: Guidance development on high-risk AI, research exemptions, and interplay with GDPR
- **Scope:** Risk-based framework (unacceptable, high, limited, minimal risk categories)
- **Enforcement:** EU AI Office, national competent authorities, fines up to 7% of global annual turnover

### Digital Omnibus Simplification
- November 2025 EC proposal: targeted changes to EU AI Act
- Delayed high-risk AI rules applicability
- New guidance on research exemptions (Articles 2(6) and 2(8))
- Joint guidance with EDPB on AI + data protection interplay

### DMA × AI Assistants: Apple Siri AI Case Study (June 2026)

Apple's June 11, 2026 announcement that Siri AI would be delayed for iOS 27/iPadOS 27 in the EU represents the first major test of how the EU Digital Markets Act (DMA) interacts with AI platform capabilities. Unlike the EU AI Act (which governs high-risk AI systems directly), the DMA's provisions on gatekeeper platform obligations are being interpreted by the European Commission to require AI systems to have unrestricted device access and third-party app control rights as a competition remedy.

**Key facts**:
- Apple proposed a **Trusted System Agent** intermediary solution; the European Commission rejected it
- EU regulators demand that any AI system on Apple devices have "nearly unlimited access" to user data and the ability to "act autonomously without ongoing user visibility"
- Apple cites security research showing AI systems can be hijacked to steal sensitive data
- The dispute only affects iOS/iPadOS/watchOS; macOS and visionOS Siri AI will be available in the EU
- No resolution timeline exists

**Regulatory implications**: This case highlights a gap in current regulatory frameworks: the EU AI Act governs AI safety directly, but the DMA's platform competition provisions create conflicting requirements with AI security/privacy. The outcome will set precedent for how competition regulation and AI safety regulation interact in the EU.

Source: [[raw/articles/apple.com--newsroom-2026-06-due-to-dma-siri-ai-delayed-in-eu-for-ios-27--dec9fef2.md]]

## United Kingdom

- **No dedicated AI bill** expected in 2026
- Government focusing on "AI Growth Zones" and "AI Growth Labs" (regulatory sandboxes)
- AI Minister Kanishka Narayan: existing laws (data protection, competition, equality, online safety) already apply
- Copyright and AI: ongoing debate on training data licensing

### Anthropic / Amodei's Proposed Framework (June 2026)

In "Policy on the AI Exponential" (June 10, 2026), Dario Amodei articulated Anthropic's most detailed regulatory proposal to date. The essay marks a definitive shift from the **transparency era** (2023–2025, where Anthropic supported SB 53, RAISE Act, and SB 315 disclosure requirements) to advocating **binding regulation** — modeled on the Federal Aviation Administration (FAA) for frontier AI. Anthropic released a **legislative proposal on frontier model testing** and a **policy framework for job displacement** alongside the essay, with substantial financial backing pledged.

**Key elements of the proposed framework:**

- **Shift from transparency to binding regulation** — FAA-model for frontier AI: mandatory technical testing and auditing before deployment, with government power to block or reverse unsafe model releases
- **Mandatory third-party testing** for models above a compute threshold in four specific risk areas: cybersecurity, biological weapons, loss of control, and automated R&D (which could accelerate the other three risks)
- **Government power to block/deter unsafe model deployment** — scoped to the four specific risk domains, with anti-arbitrariness protections against political favoritism or capricious decisions
- **Private authorized evaluators or government agency** — a "regulatory markets" approach: evaluation by either a government agency (FAA model) or private organizations authorized and inspected by the government to evaluate models against defined standards
- **Strong security standards** for model weights, regular red teaming and penetration testing, collaboration with government to defend against major threat actors
- **Safety incident reporting** — prompt mandatory reporting of safety incidents in the four critical areas

**Regulatory trajectory**: Amodei acknowledged that if risks escalate to nuclear-weapon level, more aggressive measures would be necessary — but cautioned against getting ahead of the curve, arguing policy should match today's emerging risks while laying foundations for faster escalation later. The essay frames this as the transition from transparency-era (2023–2025) to binding regulation era (2026+).

**Bipartisan framing**: Amodei positions these proposals as having "common-sense appeal across the political spectrum," rejecting the framing that AI's problem is "better marketing."

**Legislative action**: Alongside the essay, Anthropic released a concrete legislative proposal on frontier model testing and a job displacement policy framework, signaling intent to move beyond thought leadership into active policy advocacy with financial backing.

### Nathan Lambert: The "AGI Governance Era" Framework (June 2026)

In "Welcome to the AGI Era of AI Governance" (June 14, 2026), Nathan Lambert advanced a distinct framing of the June 12 Fable 5 export control event — not as a discrete policy incident, but as the **transition trigger from the "ChatGPT governance era" (2023–2026) to the "AGI governance era" (2026+)**. This analysis complements Amodei's transparency-to-binding-regulation narrative with a more geopolitically grounded perspective.

**Core argument**: Lambert argues the Friday night call from the government to Anthropic (instructing them to block model access for foreign nationals and overseas users) represents a qualitative shift in how governments perceive AI. The government has **internalized that it is already in the AGI era** and has moved beyond the ChatGPT-era governance model. Lambert warns this is not an isolated incident but the "starting gun" for AGI-era regulation.

**Key claims**:
- **Export bans have permanent consequences**: Model weight export prohibitions are not reversible policy tools; they create persistent geopolitical divisions and supply chain fragmentation
- **Anthropic's fear campaign accelerated regulation**: Lambert argues that Anthropic's consistent use of nuclear-weapon metaphors and catastrophic-risk framing created the political conditions for aggressive government action — the regulation Anthropic helped shape through its own narratives is now governing Anthropic itself
- **Open-source advocates should be alarmed**: The export control precedent can easily be extended to open-weight model distribution, which Lambert characterizes as a structural threat to open-source AI
- **This is just the beginning**: The Friday night call represents the first instance of governments treating frontier AI as an AGI-level concern, setting precedent for more aggressive interventions across jurisdictions

**Contrast with Amodei's framework**: Where Amodei frames the transition as voluntary transparency → mandatory testing (a regulatory locus shift), Lambert frames it as ChatGPT governance → AGI governance (an epochal shift in government perception). Both agree on the directionality but Lambert emphasizes the **geopolitical trigger** (export controls) over the **institutional mechanism** (FAA-style testing agency). Lambert's framing also highlights the **unintended consequences** of Anthropic's own advocacy — a dimension absent from Amodei's self-narrative.

Source: [[raw/newsletters/2026-06-14-welcome-to-the-agi-era-of-ai-governance]]

### Demis Hassabis: FINRA-Style Frontier AI Standards Body (July 2026)

On July 14, 2026, **[[entities/demis-hassabis|Demis Hassabis]]** (CEO of Google DeepMind) published a detailed regulatory proposal in an X Article titled "A Framework for Frontier AI and the Dawning of a New Age." The proposal is notable as one of the most concrete regulatory frameworks from a leading AI executive and represents Google DeepMind's clearest regulatory stance to date.

**Key elements:**

- **FINRA-style Self-Regulatory Organization (SRO)**: A federally overseen public-private partnership modeled on the Financial Industry Regulatory Authority, with a board including independent technical experts and open-source representatives
- **Industry-funded**: Substantial funding mostly from industry to attract world-class talent and provide compute for large-scale testing
- **Dynamic "Frontier-class" definition**: Models qualify based on benchmark thresholds that are updated quarterly; outdated/saturated benchmarks are deprecated and replaced
- **Frontier Lab designation**: Organizations with qualifying models are designated "Frontier Labs" and expected to publish model cards, maintain cybersecurity, vet personnel, and fund safety research
- **Pre-release review**: Voluntary 30-day review initially → mandatory deployment approval once protocols are proven effective
- **Assessment scope**: Cybersecurity, biological threats, agentic AI deception, watermarking, human-readable reasoning output
- **Independent benchmarks**: Initially developed with Frontier Labs, eventually transitioning to held-out tests created independently to prevent overfitting
- **Ratchet mechanism**: Can escalate to coordinating development slowdowns among Frontier Labs if risks demand
- **Country-agnostic**: Applies to Frontier-class models regardless of country of origin; open and closed models both covered
- **Startup/academia exemption**: Non-frontier models are exempt from the process

**Comparison with other proposals:**

| Element | Hassabis (FINRA-SRO) | Amodei (FAA-model) | OpenAI (CAISI) |
|---------|---------------------|-------------------|-----------------|
| Institutional model | Industry-funded SRO | Government agency (FAA) | Government agency (CAISI) |
| Pre-release review | Voluntary → mandatory (30 days) | Mandatory pre-deployment | Mandatory evaluations |
| International scope | Explicitly international | US-focused | Primarily US |
| Slowdown authority | Yes | Not specified | Not specified |
| Open-source board seat | Explicit | Not specified | Not mentioned |

Hassabis's framing emphasizes the "precious window before AGI arrives" — positioning the proposal as urgent infrastructure for the transition to an AGI era, distinct from Amodei's binding-regulation shift and Lambert's geopolitical trigger analysis.

See: [[concepts/frontier-ai-standards-body]]
Source: [[raw/articles/2026-07-14_demishassabis_frontier-ai-framework]]


## China: First National AI Law (Dec 2026)

On Monday **28 December 2026**, a first draft of China's **first single national law covering all of AI** went to the top lawmakers (NPC standing committee process), reported by state news agency **Xinhua**: **81 articles**, aiming both to promote AI growth and make it safer. Special rules would apply to what the draft calls **"key AI"**, and companies that ignore safety duties could be **held liable** — but Xinhua does not define "key AI" or specify penalty levels, and the draft can still change before a vote. Until now China regulated AI through many separate sectoral rules (algorithm recommendation regs, gen-AI measures, deep-synthesis rules, MOFCOM export controls — see [[concepts/china-mofcom-announcement-48-export-controls]]). Same-briefing US note: Trump will **not sign** the House-passed China chip-export-limits bill (331-0, Dec 21) but will let it **become law without signature** — see [[events/us-export-control-bill-s6088-dec-2026]].
^[raw/articles/read.getsuperintel.com--2026-dec-29-one-fan-ai-anime-film-sony--8f3a1c2d.md]

## Implications for Developers and Enterprises

### Operational Requirements
1. **Frontier AI frameworks** — model governance documentation, risk assessments, red-teaming records
2. **Transparency-by-design** — labeling, watermarking, detection tooling
3. **Incident reporting** — critical safety incident protocols
4. **Model cards** — standard publication for new and substantially modified models
5. **Cross-state compliance** — programs must map requirements by jurisdiction

### Key Risk Areas
- **Content labeling:** Deepfake and AI detection tools mandatory in CA for large platforms
- **Employment AI:** Hiring algorithm audits required in multiple states
- **Healthcare AI:** Growing state-level regulation of AI in clinical settings
- **Child safety:** AI companion safeguards, self-harm detection requirements
- **Copyright:** Training data provenance and licensing uncertainty

### Open Questions
- Will federal legislation preempt state laws, or will the patchwork persist?
- How will enforcement capacity scale with the rapid pace of legislation?
- Will alignment between CA TFAIA and NY RAISE Act templates create de facto national standards?
- How will AI regulation interact with emerging agentic AI capabilities (autonomous agents making decisions)?

### Open-Weight Regulation Risk After Jensen Huang (November 2026)

Nathan Lambert (Interconnects, Nov 14, 2026 — see [[events/nvidia-ceo-transition-2026]]) identifies a specific transmission path from the state-level surge above to federal open-weight restriction, and argues the ecosystem just lost the one actor able to interrupt it:

- **Money behind the hawks.** "There's a major swell in Democratic government funding towards candidates that want to regulate the AI industry, fostering 'safety'" — reported at ~**$50M** toward AI-regulation candidates (Axios, Oct 14, 2026). Lambert's complaint is competence, not motive: many of these actors "feel a need to do something and have general opinions that **open models are unsafe**, while not being educated on the complexities of their benefits."
- **Escalation sequence.** "My biggest near-term worry is **sloppy regulation at the state level, followed by national regulation.**" The state-level surge documented above is therefore not the endpoint but the incubator for a federal open-weight regime.
- **The trigger condition.** "We've been **one, strong Chinese open-weight model away from a crisis** since this summer... We have not seen a major hack driven by a popular Chinese open-weight model, but it is a **matter of when, not if**" — especially entering "a new, turbulent equilibrium of cybersecurity."
- **Asymmetric irreversibility.** "Knocking over the open-source AI domino today is easy — if done, unwinding the downstream concentration of power, reduction in safety research, and stifling of long-term innovation is far harder." He attributes the appearance of a clean innovation-vs-risk tradeoff to the fact that the open model economy is nearly unmeasurable, its most valuable parts running on private infrastructure.
- **The missing veto player.** "We need someone to encourage caution and an ecosystem perspective when the **'open-weight hawks'** come hunting." Jensen Huang performed that role for roughly two years ("He was willing to use his power on open models"); under an interim CEO whose stated priority is to "stabilize the ship," no equivalent is in place.

Related pressure point: China's own MOFCOM/MOST Announcement No. 48 export controls on frontier weights ([[concepts/china-mofcom-announcement-48-export-controls]]) — a Chinese open-weight crisis and a Chinese export-control regime would be reinforcing, not independent, events.


## Safe AI Act — federal oversight of frontier AI (Dec 2026)

On 2026-12-10 Rep. **Sara Jacobs (D-CA)** introduced the **Safe AI Act**, a ~108-page bill to provide *federal oversight of frontier AI*. The bill's AI definition tracks the broad NIST-style wording ("a machine-based system that … makes predictions, recommendations, or decisions influencing real or virtual environments") — which HN commenters flagged as so wide it would sweep in ordinary software such as game-matchmaking. Commenters read it as another push toward **liability for open-weight model developers** above a compute/funding threshold, with a "reachy" Section 4(d) covering foreign persons, and accused proprietary labs (naming Anthropic) of lobbying for it. Skeptics invoked *Bernstein v. United States* / *Junger v. Daley* (code-as-speech) as the First-Amendment check on any open-weight ban. Source: https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf (HN 50833479, 356 pts). See [[concepts/open-weight-ai-regulation]] and [[concepts/open-weight-vs-closed-llm-gap]].

## G20 Miami: no binding rules despite catastrophe warnings (2026-12-17)

At the G20 summit in Miami (Dec 14-15, 2026) Finland's president Alexander Stubb predicted an AI catastrophe **"within the next six months"**, and Britain's PM Andy Burnham said the world is **"potentially months, possibly weeks, away from quite a dangerous incident"**. Their named mechanisms were cyberattacks, agents that ignore their limits (Stubb: the catastrophe *"will certainly be about rogue AI agents"*), and self-improving systems.

The **Doral Declaration** (White House, 2026-12-15) delivered almost none of that: it praises AI's "enormous potential", names only cybersecurity as a concrete risk, and sets **no binding safety rules** — while adopting Trump's preferred term "Super Intelligence" in a footnote added "out of respect for the Presidency". Trump's stated condition for any limits is Chinese reciprocity; his dinner with Xi Jinping produced a Chinese summary mentioning chips but no AI rules.

The regulatory ask that failed in Miami is the one this page tracks: **independent expert verification of the most powerful models, before release**. Finland and the UK want it; the two jurisdictions hosting the leading models (US, China) did not sign. Burnham's target date is a global agreement by the **Manchester G20 in November 2027**, while conceding "we have to produce some guardrails pretty much now."

Polling backdrop (Pew, 2026-12-09): 42% of US adults call major AI harm within 20 years very/extremely likely (35% in 2024); 72% say AI is moving too fast; 62% fear too little regulation more than too much — including 52% of Republicans.

See [[concepts/g20-miami-ai-catastrophe-warnings-2026]].

## Related Pages
- [[concepts/security-and-governance/agent-governance]] — Enterprise AI agent governance frameworks
- [[concepts/ai-agent-traps]] — Safety and failure modes for AI agents
- [[concepts/ai-autonomy-debate]] — Debate around AI autonomy levels
- [[concepts/security-and-governance/ai-safety]] — AI safety and alignment
- [[concepts/frontier-ai-standards-body]] — Demis Hassabis's July 2026 FINRA-style Standards Body proposal
- [[concepts/frontier-safety-blueprint]] — OpenAI's CAISI proposal
- [[entities/_index]]
