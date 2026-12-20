---
title: "China Datacenter Buildout"
created: 2026-11-08
updated: 2026-12-20
type: concept
tags:
  - infrastructure
  - data-center
  - china
  - ai-infrastructure
  - geopolitics
  - ai-energy
  - us-china-ai-race
  - company
sources:
  - raw/articles/2026-11-07_semianalysis-we-visited-chinas-stargate-inner-mongolia.md
  - raw/newsletters/2026-12-20-semianalysis-china-west-texas-inner-mongolia-34gw-full.md
related:
  - [[entities/envision-group]]
  - [[concepts/source-grid-load-storage]]
  - [[entities/semianalysis]]
  - [[entities/dylan-patel]]
  - [[concepts/nvidia-45c-data-center-cooling]]
  - [[concepts/subprime-data-center-crisis]]
  - [[concepts/data-center-local-backlash]]
  - [[concepts/us-china-ai-competition]]
---

# China Datacenter Buildout

First-hand account of China's hyperscale AI datacenter construction, from SemiAnalysis's September 2026 site visit to Inner Mongolia (published November 7, 2026, paywalled; this page captures the free portion only). The thesis: Inner Mongolia is "the West Texas of China" — but unlike Texas, which faces its highest-ever anti-datacenter sentiment (see [[concepts/data-center-local-backlash]]), Inner Mongolia is accelerating with no local backlash.

## Galaxy Campus, Ulanqab (the "China's Stargate")

- Owner: [[entities/envision-group|Envision Group]], a renewable systems integrator with 100GW+ of wind turbines installed worldwide; entered datacenters from energy management.
- Planned scale: **up to 800MW of IT capacity** — comparable to Stargate Abilene's core campus (~820MW critical IT out of Crusoe's 1.2GW, leased to Oracle for OpenAI). A later phase (converting the adjacent wind-turbine factory) could take Galaxy to ~1GW.
- **First 120MW phase delivered within a year at ~1/5 of US costs**; initial phase live August 2026, full campus expected complete by end of 2027. All four phases are built-to-suit for two (unnamed) internet giants.
- Surrounding Chahar High-tech Zone: ~30,000 construction workers across 22 datacenter projects (local report). Chinese datacenters rarely go fully modular — abundant labor keeps costs falling anyway.
- Envision's datacenter plans in Inner Mongolia total **3GW**; Galaxy is the first.

## Vertical integration as the differentiator

Envision supplies nearly every layer in-house: wind farms + dedicated power line (see [[concepts/source-grid-load-storage]]), its own turbines/converters/control software, AESC battery storage (cells → PCS → software, factory pre-configured), low-voltage power modules, the 800V system, and a co-designed prefabricated substation (<3 months vs ~6 months for a conventional indoor substation). Its blade factory sits across the road from the campus.

Comparison case: the **CATL × VNET × Zhongheng Electric** tie-up — in 2026 CATL became colocation operator VNET's largest shareholder and agreed to take a 49% stake in Zhongheng's controlling shareholder (Zhongheng = China's largest HVDC power-system supplier, working with Alibaba and ByteDance). CATL is also one of **DeepSeek's largest outside investors**, extending its reach to the model layer. Envision builds pieces in-house; CATL links them via partnerships and equity.

## Power economics

- Inner Mongolia holds ~57% of China's usable wind resources; ~2,800 full-load hours/year (CF ~32%) regionally, 35–40% at Ulanqab.
- Power ~**$0.055/kWh all-in** in Inner Mongolia — among the lowest in the world.
- DC rents roughly **halved in five years to ~$40/kW/month** (excluding power); capex down ~25% to **<$3mm/MW**. Market is hyper-competitive; IRRs are squeezed, so integrators' reward often comes from equipment demand or capital-markets effects, not DC margins.
- Region was reported at **25GW of announced projects** in the Nov 2026 report; the Dec 2026 follow-up's bottom-up China Datacenter Model revises this far higher — see "34GW market (Dec 2026 update)" below. SemiAnalysis disputes the "empty datacenter halls" narrative and analyzes the real constraints (power, land, water) in the paid section.
- Policy: approvals increasingly favor projects pairing compute with green power ("Compute Power Coordination"); Chifeng precedent — Envision's 2GW off-grid wind/solar/storage system feeding a green-ammonia plant plus a pilot datacenter on Tencent T-Block units, running entirely on power electronics with no synchronous generator.

## Power architecture: China's DC lead

- China Telecom 240V DC pilots (2007) → Alibaba Panama power system (2018) → today **~25% of Chinese datacenters built in the past decade run on DC**, while **~97% of US datacenters still use AC UPS**.
- Galaxy runs a **5MW solid-state-transformer (SST) pilot**: 10kV AC from the grid converted straight to **800V DC to the rack** at a live hyperscaler site, eliminating low-voltage transformers, UPS, and rectifier stages. This is the architecture NVIDIA is pushing for ~600kW Kyber racks; in the US it is still on the roadmap. A larger SST deployment is planned for Galaxy's next phase.
- Global convergence: US developers bridge power gaps with on-site gas turbines/fuel cells/BBUs; Malaysia requires ≥30% renewables and encourages on-site generation; "access to energy is becoming part of what a datacenter developer sells."

## Cooling: no central chiller

Galaxy uses a design common in Inner Mongolia: liquid- and air-cooled servers share one water loop with **no central chiller plant**. NVIDIA says Vera Rubin can run on 45°C water without chillers (see [[concepts/nvidia-45c-data-center-cooling]]), yet most US datacenters keep a chiller for air-cooled equipment and load-flexibility; Galaxy drops it while retaining much of that flexibility — a design running at scale in northern China for years, and a reference point for the US chiller debate.

## 34GW market (Dec 2026 update — SemiAnalysis part-two report)

SemiAnalysis's second Inner Mongolia report (Dec 20, 2026, free preview; part of the **China Datacenter Model** tracking 1,000+ facilities across 70+ operators with delivery curves to 2032) revises the region's numbers dramatically, with bottom-up support. Key data beyond the Nov 2026 report:

### Scale
- **Inner Mongolia as a whole: ~34GW committed** as of November 2026 — higher than any previously reported figure ("enough to rebuild China's entire datacenter market today"). The most-cited prior figure was 12.5GW for Ulanqab alone (June).
- **Ulanqab: ~25GW committed** (up from 10GW in 2025), but only **2GW built** (<10%) and **1.3GW operating** — for scale, Great Britain's entire live fleet was 1.9GW in Q3 2026.
- **Horinger: ~9GW committed**, ~1.3GW built / ~1GW in operation (≈**76% utilization**) as of Aug 2026; built capacity doubled in two years. Historically a backup hub for telecom carriers and banks; now hyperscalers' second availability zone, led by ByteDance.
- Of the 34GW: **~4GW delivered, ~4GW under construction, ~7GW with announced construction timeline**, remainder in early land/power quota process. **Live capacity expected to triple 2026→2028.**
- Delivered racks are busy: Ulanqab datacenter power use ~6x since 2024, ~9% of city electricity (over 6x household use); rack utilization held >65% during buildout, implied load ratio rose ~60% (2025) → ~80% (Aug 2026).
- **>95% of capacity is AI workloads measured in FLOPS.**

### Why Inner Mongolia wins ("West Texas" factors, quantified)
- **Grid**: Mengxi grid — China's only provincial grid outside State Grid/Southern Grid, its own market like ERCOT. ~300GW installed capacity by end-2025 (~1.6x ERCOT); >55% wind+solar; ~21% of China's solar resources; region generates ~860TWh, uses 60%, exports 40%.
- **Price**: ~$0.055/kWh all-in (~half of Tier-1 city rates) — wholesale power is ~2/3 of the bill (cheap local coal + renewables), lower grid fees via heavy-industry cost sharing.
- **Distance**: Ulanqab/Horinger are 300–400km from Beijing (cf. Stargate Abilene 290km from Dallas); two dedicated fiber routes put Ulanqab **2.1ms one-way from Beijing** — inference-viable. Beijing hosts ByteDance, Baidu, Zhipu, Moonshot; 2-hour high-speed train ($35 first class) supplies crews, mirroring Dallas→West Texas.
- **Climate**: Ulanqab averages ~4°C — free cooling ~10 months/year, natural PUE <1.2.
- **Land**: region is 1.7x Texas in area with ~75% of the population; single Ulanqab campuses planned to grow past 1GW. EDWC national hub status; local governments compete with energy quotas/land approvals/tax incentives. Ningxia/Gansu are >1,000km from Beijing with weaker wind; Shanxi lacks green power + policy cover; Hebei is effectively full.

### Power becomes the binding constraint
- Ulanqab flipped to **net power importer in 2025**: Jan–Sep 2026 generation 60TWh (+2%) vs consumption 72TWh (+18%) — ~1/6 of its electricity now drawn from the wider Mengxi grid. Households <2% of city power; industry (smelting) 87%; datacenters 8% but +84% YoY.
- Main park substations near full; new ones arrive ~end-2026 but campus-level substations lag → **2027 expected to be a tight year**. Dedicated infrastructure plan supports 7.6GW of DC load at full buildout; further expansion still needed for the committed 34GW.
- Two solutions: **SGLS** (source-grid-load-storage dedicated lines — Horinger switched on China's first datacenter SGLS in 2024, 860MW by end-2026; Ulanqab has 1 running + 4 approved incl. the Envision campus, ~1.9GW renewables total) and **DDG** (Dedicated Distribution Grid — Inner Mongolia Energy Group building renewables + dedicated lines feeding one park in each city, **3GVA each**, approved mid-2026, first phase 2027).
- Renewables relieve but can't replace the grid: every campus still needs grid backup; the US trend of frontier labs accepting 99.7% availability (vs 99.999%) is not expected in China soon.

### Landmarks & tenants
- **World's tallest cooling tower, 228m** at Inner Mongolia Energy Group's Jinshan coal plant (two 660MW + two 300MW + two 1GW units ≈3.9GW) — tallest structure in Hohhot; a 242m Hunan tower overtook the Guinness record in 2025, but the five tallest towers are all in China, two in Inner Mongolia (abundant coal + little water → air cooling). Coal is ~2/3 of generation but ~40% of installed capacity because district heating (~6-month season) forces CHP plants to run.
- **Domestic supernodes**: Alibaba launched its flagship **Zhenwu M890 supernode in Ulanqab (Aug 2026)**; China Telecom launched the **world's first 10,000-accelerator Ascend 950DT cluster** at its Horinger campus (Oct 2026).
- **Ulanqab geography**: Chahar High-Tech Zone (~24km² planned, ~10km² developed) holds almost all live capacity — Yiwutang (western park; Huawei's first halls 2016, Apple iCloud 2021, Kuaishou 2023; >90% built) and Bayin (eastern; Centrin Data, ZDATA, VNET; >90% occupied). Pipeline has moved outlying: Jining District (Alibaba self-built, new ByteDance project), Chayou Middle Banner (Chindata, GLP GW-class; China Telecom GW dual cluster), Shangdu County 70km out (GDS GW campus, phase-1 broke ground Sep 2026, ready mid-2028).
- **Horinger tenants**: China Telecom's largest DC in China (42 buildings, 3GW planned, done by 2030); China Mobile's claimed world's largest carrier-run liquid-cooled AI DC (a 20,000-accelerator phase, >85% domestic; 1GW campus design; +120MW delivered Oct 2026); Huawei three campuses (50 buildings, its largest North China site; first "3D datacenter" building for Ascend 950 SuperPoD topped out Oct 2026); ByteDance campus (Phase 1 ~220MW/8 buildings, first 26MW delivered Oct 2026; Aug 2026 1GW investment agreement) plus a second site approved for 2026–2029.

Paywalled section covers what constrains growth (power connections, land quotas, water) and how much power actually reaches datacenters.

## Open questions

- Whether vertical integration becomes a real ordering advantage (hyperscalers still choose on resources and track record).
- What actually limits Inner Mongolia development (power/land/water) — the Dec 2026 update shows power *connections* (not generation) as the near-term binding constraint (2027 tight year); land quotas and water remain in the paywalled analysis.
- Speed/cost breakdown from land auction to customer acceptance — paywalled.

## Related

- [[entities/envision-group]] — Galaxy owner, SGLS pioneer
- [[concepts/source-grid-load-storage]] — source-grid-load-storage power model
- [[concepts/data-center-local-backlash]] — the US contrast: local consent as a new hard limit
- [[concepts/us-datacenter-labor-constraint]] — the US-side labor/logistics constraint on the same buildout
- [[concepts/subprime-data-center-crisis]] — US financing-side risk analysis
- [[concepts/us-china-ai-competition]] — compute infrastructure dimension

## Sources

- [We Visited China's Stargate in Inner Mongolia — SemiAnalysis](https://newsletter.semianalysis.com/p/we-visited-chinas-stargate-in-inner) (Everlyn Tan, Jeremie Eliahou Ontiveros, Xiaopeng Laoban, Dylan Patel; Nov 7, 2026). Paywalled: free preview only captured in raw.
- [China's West Texas: Inside Inner Mongolia's 34GW Datacenter Market — SemiAnalysis](https://newsletter.semianalysis.com/p/chinas-west-texas-inside-inner-mongolias) (Dec 20, 2026, part two; free preview, 55-paragraph body in `raw/newsletters/2026-12-20-semianalysis-china-west-texas-inner-mongolia-34gw-full.md`).
