---
title: "Nvidia's AI chips use 6-9% of world EUV capacity, up from 1% in 2023"
source: https://epoch.ai/data-insights/nvidia-euv-capacity-share
source_date: 2026-12-28
ingested: 2026-12-28
type: article
sha256: a78e5eed880c76dc402b2716370f079d23c69584dce7959da91096f7d42086e6

Nvidia’s AI chips are taking up a growing share of the world’s EUV chip-printing capacity Data Insight Dec. 22, 2026 Nvidia’s AI chips are taking up a growing share of the world’s EUV chip-printing capacity Cite By Luukas Heydemann Extreme ultraviolet (EUV) lithography machines, made only by the Dutch company ASML, are essential for printing the finest features of advanced chips at a large scale.
We estimate that Nvidia’s AI chips used 6–9% of the world’s EUV capacity in 2026, up from about 1% in 2023.
The larger this share becomes, the more AI chip production will depend on how fast global EUV capacity can grow.
We define a single EUV exposure as each time a silicon wafer, the disc that chips are built on, passes through an EUV machine to have a layer of circuitry printed on it. Estimated share of world EUV capacity needed to make Nvidia’s AI chips each quarter, by chip component Quarter of exposure Sales basis Logic dies (% of world EUV capacity) High bandwidth memory (% of world EUV capacity) Total (% of world EUV capacity) Total 5th percentile (% of world EUV capacity) Total 95th percentile (% of world EUV capacity) 2023 Q1 data 0.53 0.01 0.54 0.38 0.76 2023 Q2 data 0.70 0.01 0.72 0.50 1.01 2023 Q3 data 0.90 0.02 0.92 0.66 1.27 2023 Q4 data 1.14 0.03 1.16 0.83 1.59 2024 Q1 data 1.27 0.29 1.56 1.16 2.08 2024 Q2 data 1.72 0.97 2.68 2.07 3.48 2024 Q3 data 2.15 1.51 3.66 2.77 4.82 2024 Q4 data 1.99 1.84 3.83 2.98 4.94 2025 Q1 data 1.96 2.19 4.15 3.27 5.28 2025 Q2 data 2.31 2.63 4.94 3.86 6.30 2025 Q3 data 2.35 3.00 5.35 4.19 6.81 2025 Q4 data 2.64 3.52 6.16 4.79 7.88 2026 Q1 data 2.87 3.91 6.78 5.36 8.57 2026 Q2 part estimate 2.89 3.96 6.84 5.43 8.63 2026 Q3 forecast 2.95 4.12 7.07 5.61 8.88 2026 Q4 forecast 3.28 4.57 7.85 6.17 9.99 2027 Q1 forecast 3.34 4.64 7.98 6.09 10.44 2027 Q2 forecast 3.63 5.03 8.66 6.40 11.60 Enable JavaScript to see an interactive visualization. We used our AI Chip Sales data and our estimates of the exposures each chip requires to estimate that making Nvidia’s AI chips took about 0.7 million exposures in 2023 and 13 million in 2026.
About 60% of this increase came from the chips’ high-bandwidth memory (HBM), both because newer chips carry more of it and because HBM is increasingly being made with EUV.
In comparison, the world’s EUV capacity roughly doubled, according to estimates we made using ASML’s shipment figures as compiled by AI 2040 and the Center for Technology & Statecraft .
Growth in Nvidia chips’ EUV use has slowed each year, from more than 4× in 2024 to an estimated 1.7× in 2026, but remains well ahead of the growth in the world’s EUV capacity (1.25× in 2026). 

## HN discussion highlights (item 51073598, 412 pts)

**[actionfromafar]** What does this mean? Custom inference chips by AI vendors are not going to dominate inference?

**[madaxe_again]** To some extent, yes. Not only are Nvidia using a large chunk of current fab capacity, they have a lot of it booked out for years to come. To compete, competitors need to bid for the remaining capacity, of which there is little, or create their own fabs. Creating their own is tough without ASML, as they only make so many EUV machines, and they are extremely expensive - and nobody as yet has replicated their technology. There are moves in several directions which could present viable alternatives, but as yet, none of them are in commercial production. ASML are ramping as fast as they can, but th

**[burgerboii]** Honestly, I’m kind of surprised. I would have assumed it to be way more than 9%. So there is still headroom.

**[madaxe_again]** Kinda. Threshing through those numbers, they're using 15-20% of the incremental capacity - so 1/5 of any new capacity which comes online. Given that their competition need the same thing - HBM - they have a pretty significant edge on supply.

**[jononor]** I was thinking the same thing... I think just as interesting would be - how much of Nvidia GPUs are made without EUV? Cause that is the part which is easier to replicate.

**[amluto]** An interesting geopolitical question, though: how will the growth of EUV-lithography AI FLOPS compare with the growth of DUV-lithography AI FLOPS over the next decade or so? Huawei and its partners are making a big push to get the most out of DUV.

**[Surdaf-nuvdo7-w]** Can’t wait for China to figure this stuff out. 2050s will be interesting. I assume China will be able to do it by end of century.

**[CorrectHorseBat]** End of the century? You really think they are 80 years behind? I'd say somewhere next decade

**[embedding-shape]** Figure what out? There are AI accelerators made in China meant for AI workloads already? There are released frontier (arguably "frontier", DeepSeek-V4.1-Flash-1214) models trained on that hardware and now used for inference, what exactly are you waiting for? Ascend 950DT, Cambricon MLU590 and Zhenwu M890 are all real things. Edit: I guess you could claim that manufacturing without foreign semiconductor equipment or components isn't really proven at this point, which would be fair enough. But judging by this comment thread, China is way ahead of where people think they are.

**[shevy-java]** Considering how NVIDIA and AI companies drove up the RAM prices, I welcome all alternatives. It is so unfair that I have to pay more, due to the greed and addiction of AI companies.

**[onion2k]** America might beat them to it if xLight's free-electron laser tech works out. Elon has sort of hinted that it'll be used in the Gigafab foundry, although we should take hints like that with a giant pinch of salt. Cool it if works though.

**[mrheosuper]** i bet $20 it would be much, much sooner, end of 2040s to be sure, and more likely end of 2030s-early 2040s.

**[shevy-java]** I'd wish smaller companies could offer alternatives. Right now we kind of depend on de-facto monopolies. With alternatives I mean chips that are also efficient/fast at a somewhat comparable cost. I am getting very tired of big corporations blocking downstream development - or, as we can see, jacking up RAM prices. It feels as if I am being milked with RAM prices 3x the cost of two or three years ago ... makes me want to not purchase that, if only out of principle alone.

**[waynecochran]** Seems wild that only one Dutch company can do this. Seems like a vulnerable spot … one could slow AI down by taking out a single company.
