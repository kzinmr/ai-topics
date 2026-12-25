---
title: "US Datacenter Labor Constraint"
created: 2026-12-12
updated: 2026-12-25
type: concept
tags:
  - data-center
  - infrastructure
  - ai-energy
  - labor-economics
  - ai-infrastructure
  - economics
sources:
  - raw/articles/2026-12-12_semianalysis_us-datacenter-labor-shortage.md
  - raw/newsletters/2026-12-12-is-the-us-running-out-of-people-to-build-datacenters.md
  - raw/articles/2026-12-24_getsuperintel_com_openai-beyond-gpt-6-3-3d-game-worlds.md
related:
  - [[entities/semianalysis]]
  - [[concepts/china-datacenter-buildout]]
  - [[concepts/data-center-local-backlash]]
  - [[concepts/subprime-data-center-crisis]]
---

# US Datacenter Labor Constraint

SemiAnalysis analysis (Dec 12, 2026; Dylan Patel, Nicolas Bontigui, Jeremie Eliahou Ontiveros) of whether the US has enough construction tradespeople to build the 2027-2030 AI datacenter wave. Built on the firm's new **Labor Model**, part of the SemiAnalysis **Industrials Model**, which translates the Datacenter Model's quarterly capacity forecast into man-hour demand by trade, labor shed, state and quarter. Thesis: **the labor exists nationally; the binding constraint is logistics — moving and housing workers at hyper-local sites** — not a structural headcount shortage (this article is the US-labor third pillar alongside [[concepts/china-datacenter-buildout]] (Chinese-side cost/labor abundance) and [[concepts/data-center-local-backlash]] (US political consent)).

## Scale of the buildout

- US critical IT capacity: **39 GW (end 2025) → 269 GW (2030)**; the 2028-29 pipeline is the largest construction wave the industry has attempted.
- **~22.4k on-site craft hours per MW** of AI-era capacity (vs ~15k for legacy sites).
- Peak field craft demand: **~510k craft workers on site in December 2028**.
- Skilled trades mix on site: electricians ~**40%** of on-site hours, HVAC/mechanical ~23%.
- A 100MW hall built on a 15-month schedule peaks at ~1,000 workers (~1,300 if compressed to 12 months).

## Debunked misconceptions

- **No retirement cliff**: median employed electrician is 39.6 years old (2025), *younger* than the construction trades overall (41.0); only 18% are 55+. BLS projects the real losses are sideways — ~22k/yr leaving the workforce, 43k/yr switching occupations through 2035.
- **Appetite for trades is strong**: IBEW/NECA Inside Wireman apprenticeships took **137k+ applications in 2025 for ~14k indentures** (10 applications per seat).
- Labor scarcity is **regional / hyper-local**: national totals can be fine while a single parish or county is short, because union jurisdictions are geographically exclusive and most programs require residency.

## Labor supply mechanics

- **Union hiring halls** are the traveler system: datacenter-market dispatch boards carried **120-340 open positions** each vs fewer than five in comparable locals elsewhere.
- Licensing friction varies: Louisiana, Arizona, Ohio, Georgia license contractors (not individuals) so travelers face no state-level friction; Texas recognizes journeyman licenses from only 10 states but anyone can start under supervision on a $20 apprentice license; Washington recognizes only Oregon's.
- **Housing is the bottleneck**: Meta's Richland Parish, LA site (population ~20k parish) can absorb only ~2.3k additional commuters against a projected 7,500+ peak; Dickens County, TX (pop. 1,770) got a purpose-built Target Hospitality camp (250 beds Aug 2025 → ~1,050) for Galaxy Digital's Helios campus, which peaked at ~1.4k craft workers. Abilene saw doubled hotel rates and 100+ incoming students without housing.
- **Foreign labor**: ~20% of craft workers needed in the busiest 2028 month are foreign-born already resident; electrician foreign-born share rose 12.5% (2010) → 16.5% (2024), but recent arrivals fell from ~339k (2024) to ~253k (2026) after Jan 2025 policy shifts. H-2B certified only **31 electrician positions in FY2025** (10 in FY2026 through June). The Sept 2025 detention of 475 mostly-South-Korean workers at the Hyundai/LG Georgia plant hardened enforcement; H.R. 5494 (construction work visa, backed by ABC and AGC) has not left committee.
- State example: Virginia's busiest 2028 month needs **~14k electricians vs ~7.7k deployable locals**; nationally ~160k electricians needed in Nov 2028 = ~61% of the ~260k deployable pool.

## Pay economics

- Premium = on-site cash per scheduled hour above the state median electrician wage, on 55-hour weeks (40 base + 15 OT + per diem).
- **Today's market premium: +142%** (average of 20 filled positions across three union halls, Sept 2026; Ohio/Northern Virginia/Iowa). On Ohio's $31.11 median that is ~$216k/yr all-in.
- Pay alone would need **+160%** by Nov 2028 to fill every seat (~43% local capture, ~45% traveler willingness at that premium; travel costs assumed at $140/day, 70% willingness ceiling). High-travel-response case: +138% — roughly today's pay.
- Russell Cann (Core Scientific co-founder/CDO): 2027 sites at **$12-13M capex per MW**, with labor a significant part of the increase; journeyman electricians on their sites make $250k-$350k/yr, master electricians ~$750k/yr. Jensen Huang (CMU commencement, May 2026): "If you have a kid graduating high school right now, they need to go become an electrician."
- Census QWI: new hires at building-equipment contractors in Racine County, WI (Microsoft Fairwater) earned **~141% more** in the year to mid-2025 vs 2020; Abilene's Taylor County ~94%.

## The "full toolbox" — non-pay levers

| Lever | Effect |
|---|---|
| Modularization (all-in-one modules ~19% of MW in 2028, ~31% in 2030; Vertiv OneCore / NVIDIA DSX POD type) | On-site MEP hours **-63%**; alone it closes the whole gap on the central travel scenario |
| Developer-run camps/logistics | Traveler threshold $140/day → $100/day |
| Wider apprentice ratios | +15% to the deployable pool |
| Retention programs (absence 11.5% → 9.8%) | Premium -2 points; hiring churn ~2.5 → ~2 hires/seat |

With all levers pulled, the required premium falls to **+99%-131%** — *below* what the market already pays, i.e. today's pay is already enough to fill every seat on all scenarios. Training pipelines are long: a journeyman takes 4-5 years, so pledges (Google's 30k-apprentice commitment to the Electrical Training Alliance, Abilene technical college's first datacenter cohort of 12 in June 2026, Meta's 5-week NCCER bootcamps) yield journeymen only after 2030.

## Acceleration scenario & second-order effects

- If net additions keep growing (+50% in 2029, +40% in 2030, +20%/yr): demand hits ~629k craft workers by Dec 2028 and ~1.5M by Dec 2032 (~447k electricians vs ~294k deployable) — demand passes the whole deployable pool by **April 2030** under current practice; even the full toolbox hits structural shortage by **Feb 2032**.
- **First million-dollar journeyman**: pay-only acceleration puts one in Wisconsin in Sept 2029 (~$350/hr on 55-hr weeks, +850% premium); the first million-dollar *master* electrician could appear "as soon as next year" given the $750k run-rate.
- Capex bridge: traditional air-cooled $10.3M/MW → liquid-cooled AI $15.0M/MW; **labor carries ~37% of the delta** (~$1.7M/MW: $0.48M extra hours + $0.78M premium + $0.48M contractor overhead). For operators earning $15-50M/MW/yr, "tokenomics don't lie" — the premium is an easy toll.
- Beneficiaries: **Sterling Infrastructure** (~80 electricians hired per week in Texas alone), Comfort Systems, EMCOR — backlog +~60%, operating margins +~170bps since SemiAnalysis's March 2026 "Incoming Construction Supercycle" note.
- Schedule slips: TeraWulf moved its first CB-5 data hall at Lake Mariner from H2 2026 to Jan 2027, CTO Nazar Khan citing electrical labor availability.
- Crowding out: no evident effect on public works; residential/small commercial is strained (an Abilene contractor paying ~$20/hr lost five people to Stargate contractors offering $35 + OT + per diem).
- Positive spillovers: ~373k construction workers/day on average in 2027 and ~2.0M worker-years of on-site work over 2026-2030 for capacity built through 2030; permanent O&M staffing (Microsoft Mount Pleasant ~550 FTE, Meta 300+/site and 6.1k+ across 28 US DCs, Oracle Abilene ~1,000, AWS New Carlisle 935); Richland Parish shuttle company grew 40→102 coaches with drivers over $80k vs $42k regional median, and parish school staff year-end checks jumped from ~$3.3k/$10k to $17.5k/$50k on datacenter tax revenue.

## Caveats

- The article is paywalled below the fold (state-by-state capex table, which market will be the most expensive place to build in 2028); this page captures the free preview, which includes the Labor Model's headline outputs.
- Figures are SemiAnalysis model estimates (Industrials/Datacenter/Labor Models), not observed employment statistics; travel-response assumptions ($140/day, 45%/70% ceilings) drive the premium numbers.

## Related

- [[entities/semianalysis]] — publisher; Industrials Model / Datacenter Model family
- [[concepts/china-datacenter-buildout]] — China-side contrast: abundant labor, ~1/5 of US build costs
- [[concepts/data-center-local-backlash]] — the political constraint on the same buildout
- [[concepts/subprime-data-center-crisis]] — financing-side risk to the buildout

## Epoch AI draw-power ranking (Dec 24, 2026 supplement)

Epoch AI's tracked top-five AI data centers by computable draw power (via Superintel+, Dec 24): **xAI ~1,246 MW** (leader), **Anthropic/Amazon New Carlisle 1,037 MW**, then Meta, OpenAI, Microsoft; Microsoft's Wisconsin site is planned well beyond current figures. Reference scale: San Diego averages ~800 MW citywide. Epoch notes these are draw-capability estimates; actual utilization is typically lower. Source: raw/articles/2026-12-24_getsuperintel_com_openai-beyond-gpt-6-3-3d-game-worlds.md.
