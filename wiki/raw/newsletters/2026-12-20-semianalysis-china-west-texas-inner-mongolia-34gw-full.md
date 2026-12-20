---
title: "China's West Texas: Inside Inner Mongolia's 34GW Datacenter Market (free preview, full body)"
date: 2026-12-20
type: raw-article
author: "Everlyn Tan, Jeremie Eliahou Ontiveros, Xiaopeng Laoban, Dylan Patel (SemiAnalysis)"
url: https://newsletter.semianalysis.com/p/chinas-west-texas-inside-inner-mongolias
captured_via: substack article-body extraction (free preview)
tags: [newsletter, raw]
---

594ShareIn our last report, we took readers inside Envision’s 800MW campus, one of the largest single datacenter sites in China. On the same trip, we drove through Inner Mongolia’s two largest datacenter hubs, Ulanqab and Horinger. What we saw on the ground exceeded our expectations.

First, the scale is insane. So far, the most widely cited capacity figure was 12.5GW, for Ulanqab alone as of June. By November, our China Datacenter Model put Ulanqab’s committed capacity at ~25GW and Inner Mongolia as a whole at ~34GW, higher than any previously reported figure, with bottom-up support. To give you a sense, this is enough to rebuild China’s entire datacenter market today.

Of the 34GW commitment, we estimate ~4GW has been delivered, ~4GW is under construction, ~7GW has an announced construction timeline, and the remainder is in the early land or power quota process. Overall, we expect live capacity to triple between 2026 and 2028.

Source: SemiAnalysis China Datacenter ModelSecond, delivered racks are busy. Ulanqab used to generate more power than it could use but has been a net importer since 2025. The city’s datacenter power use has grown about 6x since 2024, consuming ~9% of the city’s electricity today, over 6x what its households use. Rack utilization held above 65% amid the fast buildout, and the implied load ratio rose from ~60% in 2025 to ~80% in August 2026.

Source: SemiAnalysis China Datacenter ModelThird, as the buildout accelerates, power is becoming a constraint. This is a common issue we see across the world, but the market has always assumed otherwise for China. We have not seen a good analysis, so we built our own. Our analysis shows that power is plentiful, but getting it to campuses is hard. To solve this, Inner Mongolia is building dedicated power infrastructure, paired with renewable plants, to serve the established core of each cluster. The plan is designed to support 7.6GW of datacenter load at full buildout. We expect 2027 to be a tight year. Further expansion is needed to serve the full committed capacity.

On our way, we also drove past the world’s tallest cooling tower. At 228 meters high, it belongs to a 3.9GW power plant. A second one, 225 meters high, sits in a nearby region. Inner Mongolia has them for much the same reasons it has become a datacenter hub: abundant coal and a cold climate.

Source: SemiAnalysis China Datacenter ModelLastly, we saw Inner Mongolia’s two largest datacenter clusters on the ground. As the map below shows, Ulanqab’s live capacity sits almost entirely in the Chahar High-Tech Zone, where Huawei, Alibaba and Apple built first. The expansion zone to the north has been mostly taken by established players and hyperscalers, but land quotas are slowing the pace of development, and most of the new pipeline is heading to outlying areas. Horinger, which started as a backup hub for telecom carriers and banks, has become hyperscalers&#x27; second availability zone, led by ByteDance.

Source: SemiAnalysis China Datacenter ModelIn this report, we start by analyzing why Inner Mongolia works as China’s West Texas. We then walk through Ulanqab and Horinger by the numbers and on the ground. Behind the paywall, we provide a full analysis of what might constrain datacenter buildouts in Inner Mongolia, from power to land and water.

This is part two of our Inner Mongolia coverage, based on the SemiAnalysis China Datacenter Model, the China counterpart to our global SemiAnalysis Datacenter Model. It tracks over 1,000 facilities across 70+ operators, with quarterly delivery curves through 2032, a lease signing and delivery tracker, and EDWC hub and cluster analytics.

SemiAnalysis is a reader-supported publication. To receive new posts and support our work, consider becoming a subscriber.

For those unfamiliar with Inner Mongolia, it is China’s northern frontier, a long arc of grassland stretching ~2,400km along the border. Its resemblance to West Texas explains why each has become its country’s main destination for large AI campuses.

Source: SemiAnalysis China Datacenter ModelGrid. Western Inner Mongolia, including both datacenter hubs, runs on the Mengxi grid, China’s only provincial grid outside State Grid and Southern Grid. Like ERCOT, it operates its own power market and sets its own prices and connection rules.

Energy. Inner Mongolia produces about a quarter of China’s coal. The region is also rich in wind and solar, holding ~57% of China’s usable wind resources and ~21% of its solar. By the end of 2025, Inner Mongolia had about 300GW of total installed capacity, about 1.6x ERCOT’s. Wind and solar made up over 55% of it. This is more energy than the region can use. In 2025, the region generated about 860TWh of electricity, used 60% and sent 40% to other provinces.

Source: SemiAnalysis China Datacenter ModelWith abundant power, datacenters in Inner Mongolia pay about $0.055/kWh all-in, roughly half the price in China’s Tier-1 cities. Most of the gap comes from the wholesale power price, about 2/3 of the total, as a result of cheaper local coal and a higher share of wind and solar. Grid fees are also lower, as heavy industry shares the grid’s costs. Only the system balancing fee is higher, because the grid has more wind and solar to manage.

Distance. Stargate Abilene sits about 290km west of Dallas. Ulanqab and Horinger are 300–400km from Beijing, far enough from the capital to escape its resource limits, yet close enough to stay connected. Two dedicated fiber routes from the Chahar High-Tech Zone put Ulanqab 2.1 milliseconds from Beijing one way, suitable for inference workloads.

Moreover, Beijing is home to more of China’s leading model developers than any other city, including ByteDance, Baidu, Zhipu and Moonshot, and it supplies the engineers and operating teams. A team can take the 2 hour high speed train to Ulanqab in first class for ~$35 and be on site the same morning, much as Dallas supplies crews and fiber for West Texas.

Land. At the right distance, both regions offer land at a scale that cities cannot match. Inner Mongolia is about 1.7 times the size of Texas but has only about 75% of its population. Many campuses in Ulanqab are planned on single sites that can grow past a gigawatt.

Policy. Inner Mongolia is a designated national hub under the Eastern Data, Western Compute policy (“EDWC”). Regional rules steer every new large datacenter into the official cluster, and local governments compete for projects with energy quotas, land approvals and tax incentives. We discuss this in detail in The Chinese AI Infrastructure Boom.

Beyond these, Inner Mongolia has one advantage West Texas lacks: a cold climate. Ulanqab averages about 4°C a year. Datacenters enjoy free cooling for nearly 10 months a year, with PUE naturally below 1.2. At the Envision campus we visited, only the air-cooled share of the heat ever needs a compressor.

In our China Datacenter Model, Inner Mongolia is the fastest-growing region. Ningxia and Gansu, the other two western EDWC hubs, sit farther from Beijing (over 1,000km) and have weaker wind resources. Shanxi, the largest datacenter region outside the EDWC system, matches Inner Mongolia on coal resources, but lacks both the green power and the policy cover of a formal hub. Hebei is closer to Beijing but is effectively full. Inner Mongolia is the one place where every input scores well at once.

Source: SemiAnalysis China Datacenter ModelUlanqab and Horinger by the numbersWe have discussed the full process of developing a datacenter project in China in We Visited China’s Stargate. An investment agreement is the first step. It works as a letter of intent. Land, construction permits and the power quota review all come after it. This is what the 34GW headline number means.

For Ulanqab, committed capacity reached 25GW as of November 2026, up from 10GW in 2025. Built capacity is less than a tenth, at 2GW. This may sound modest, but it is close to the size of entire national markets. Great Britain, for comparison, had a 1.9GW live fleet as of the third quarter of 2026, as we track in the SemiAnalysis Datacenter Model. Operating capacity is a further fraction of built capacity, at 1.3GW. This is a proxy for how much of the built capacity has chips running inside.

Source: SemiAnalysis China Datacenter ModelRack counts are most revealing when we put the built, operating and in-use capacity together, as shown in the chart below. In 2025, operating capacity grew slower than construction, a sign of either operators building ahead of demand or customers waiting on chips. In 2026, move-ins kept pace with construction, and the two lines grew in step. IT load in use kept ramping up and accelerated in 2026.

Source: SemiAnalysis China Datacenter ModelFor Horinger, built capacity has doubled over the past two years. As of August 2026, ~1.3GW had been built and ~1GW was in operation, implying a ~76% utilization ratio. Committed capacity has risen quickly since 2025 to over 9GW.

In both cities, most of the capacity runs AI workloads, at over 95% measured in FLOPS, where a single accelerator outweighs many CPUs. Inner Mongolia is also where some of China’s newest domestic supernodes are being deployed. In August 2026, Alibaba launched its flagship Zhenwu M890 supernode in Ulanqab. In October, China Telecom launched the world’s first 10,000-accelerator Ascend 950DT cluster at its Horinger campus.

In 2022, Inner Mongolia was named one of eight national computing hubs under the EDWC policy. Ulanqab and Horinger are both part of the plan. Horinger was built around banks and the state carriers. Ulanqab, closer to Beijing and more active in courting projects, took most of the AI hyperscale capacity.

Driving east out of Ulanqab’s city center, open grassland soon turns into rows of datacenter halls. This is the Chahar High-Tech Zone, where almost all the city’s live capacity sits and where the market began. Its planned datacenter park covers ~24km² of land area, including ~10km² developed, split between two parks about 5km apart.

Yiwutang, the western park, is the original cluster. The city’s first dedicated fiber cable to Beijing runs inside it. Its northern half is over 90% built and reads like a history of the market, from Huawei’s first halls in 2016 to Apple’s iCloud datacenter in 2021 and Kuaishou’s first campus in 2023. Today, the action has moved south, where VNET’s third Ulanqab site and the Envision campus we visited are rising side by side.

Bayin, the eastern park, is the newer half. A few expansion halls went up around 2020, but large-scale development began only in 2023. Today, the developed core is also over 90% occupied, led by Centrin Data, ZDATA and VNET.

The expansion zone to the north was still open grassland when we drove around, but most land parcels have already been secured by existing hyperscalers and colocation players. At the northern tip of the development zone, Kuaishou has just started a new campus, which is likely where the next phase begins.

Beyond Chahar sits most of the pipeline. West of the city center, Jining District is home to Alibaba’s self-built campus and ByteDance’s newly announced project.

Source: SemiAnalysis China Datacenter Model To the south, Chayou Front Banner hosts Huawei, Alibaba and ZDATA, as well as the wind farm that feeds Centrin Data’s Bayin campus. The area is planned for datacenters that need a backup site in the same city. Little land is left for new datacenter projects.

Chayou Middle Banner is the newest and has the largest pipeline. Multiple colocation players announced GW-class campuses here, including Chindata and GLP. Most recently, China Telecom announced plans for a gigawatt-scale campus, a dual cluster mirroring its Horinger site. The projects are all at an early stage, with land work started only in the past few months.

Farther out, about 70km from the city center, GDS is building a gigawatt-class campus in Shangdu County. The site sits in an industrial park and covers about 220 acres (1,335 mu). Phase 1 broke ground in September 2026 and is planned to be fully ready for service in mid-2028. VNET and Chindata also have plans nearby.

Horinger is a county of Hohhot. The datacenter cluster sits inside the Horinger New Area, mainly the Cloud Valley Cluster, about 30km from the city center.

Source: SemiAnalysis China Datacenter Model China Mobile and China Telecom broke ground on campuses here on the same day in 2012, and the big banks followed starting in 2020. Growth picked up in 2025 when ByteDance started building its own campus to serve Douyin users in northern China. Phase 1 is planned at about 220MW of IT capacity across eight buildings. The first 26MW was delivered in October 2026. Until the campus is fully built, ByteDance is also leasing capacity from a few local operators such as BONC.

In August 2026, ByteDance officially signed an investment agreement with the local government for 1GW of datacenter projects. Four colocation players new to Horinger—GDS, Centrin Data, Sinnet and Yungang Intelligent—announced projects here soon afterward.

For now, the largest campuses still belong to the state carriers and Huawei.

China Telecom’s Horinger campus is the carrier’s largest datacenter in China. It is planned for 42 buildings and 3GW of power at full build. The campus is being delivered in phases. About a tenth of it has been built so far, a new phase is coming online in 2026, and the whole campus is due to be finished by 2030. The newer buildings carry more power per rack, suitable for AI use.

Next door, China Mobile has built what it claims is the largest carrier-run liquid-cooled AI datacenter in the world, including a phase with 20,000 accelerators, over 85% domestic. The entire campus is designed for 1GW of capacity. An expansion phase of 120MW of IT capacity was delivered in October.

Nearby, Huawei runs its datacenter across three campuses, live since 2025 and planned for 50 buildings, its largest site in North China and a second availability zone to its Ulanqab site. One of its newest buildings, which topped out in October 2026, is Huawei’s first in North China built to its “3D datacenter” design, with cooling, IT, power and backup power stacked on separate floors to house Ascend 950 SuperPoD clusters.

About 8km southwest of Cloud Valley, ByteDance has announced a second site in the dairy industry zone. It was approved in August 2026 for construction between 2026 and 2029.

Ulanqab used to be a power exporter, but demand has outpaced supply. In 2024, generation and consumption were roughly in balance, at 77TWh and 76TWh respectively. In 2025, consumption grew 11% while generation grew only 6%, and the city became a net importer. The gap is widening fast in 2026. In January–September, Ulanqab generated 60TWh (+2% YoY) but consumed 72TWh (+18% YoY), which means about a sixth of its electricity came from the wider Mengxi grid.

Behind this, datacenters are the fastest-growing load. As the chart below shows, households used less than 2% of Ulanqab’s power in the first three quarters of 2026. Industry, mostly energy-intensive smelting, consumed 87%. Datacenters used 8% of the city total in January–September, but their consumption grew 84% YoY.

Source: SemiAnalysis China Datacenter ModelDespite becoming a net importer, Ulanqab can still draw abundant power from the rest of Inner Mongolia. The real limit for datacenters is how much reaches the campus.

In both Ulanqab and Horinger, the main substations feeding the datacenter parks are reported to be close to full. New ones start coming online around the end of 2026, but the smaller park-level substations that carry power into each campus lag, so 2027 is a tight year.

1. Under source-grid-load-storage (“SGLS”), a campus draws on its own wind and solar farm through a dedicated line. Horinger switched on China’s first SGLS project for datacenters in 2024, and it is set to reach 860MW of capacity by the end of 2026. Ulanqab has one running and four more approved, including the Envision campus we introduced earlier, adding about 1.9GW of renewables in total.

2. A Dedicated Distribution Grid (“DDG”) applies the same idea to a whole park. The Inner Mongolia Energy Group is building renewables and dedicated grid lines to feed two major datacenter parks, one in Ulanqab and one in Horinger, adding 3GVA of power capacity to each. The plan was approved in mid-2026, with first-phase delivery expected in 2027.

However, wind and solar can only relieve the grid, not replace it. Renewable output swings with the weather, so every campus still needs grid backup. In the US, we hear a frontier AI lab has accepted power availability of 99.7% instead of the usual 99.999%, but this is very recent and not yet widely accepted. We don’t expect this to happen soon in China.

Driving out of Hohhot, we passed a cooling tower that stands far above everything around it, with white vapor coming off the top. At 228 meters, it was the tallest cooling tower in the world until 2025, and it is still the tallest structure in Hohhot.

The tower belongs to Inner Mongolia Energy Group’s Jinshan coal power plant, serving two 660MW units. With two older 300MW units and two 1GW units that entered commercial operation over the past year, the plant now has about 3.9GW.

Source: SemiAnalysis China Datacenter ModelJinshan still holds the Guinness record, but a 242-meter tower in Hunan was topped out in 2025 and is now taller. In fact, the five tallest cooling towers in the world are all in China, and two of them are in Inner Mongolia.

Source: SemiAnalysis China Datacenter ModelInner Mongolia has these towers for much the same reasons it has become a datacenter hub. The region has plenty of coal but little water, so new power plants here cool with air. Air carries far less heat than evaporating water, so the tower must be much bigger to move enough of it. Datacenters here face the same limit, and most of them cool with outside air.

The towers also explain the power structure. Like Jinshan, many coal plants in Inner Mongolia produce heat as well as electricity, piping hot water and steam to warm nearby cities. The heating season lasts about six months, and plants must run through it. This is part of why coal makes up roughly 2/3 of Inner Mongolia’s power generation but only ~40% of total installed capacity.

Behind the paywall, we analyze what might constrain datacenter growth in Ulanqab and Horinger. Generation is plentiful, but connections that carry power to the parks are tight. Land quotas also cap how fast new parks open. We estimate how much power reaches datacenters, and what that means for the signed pipeline.
