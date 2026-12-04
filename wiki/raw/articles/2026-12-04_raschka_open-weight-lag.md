---
title: "How Far Behind Are Open-Weight Models?"
source: https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html
author: Sebastian Raschka
published: 2026-12-03
fetched: 2026-12-04
type: article
sha256: e01b1eea820309f571e447886500e6fed021ae3674d19d1b8414666ced8d0dc5
---

With today's cryptography announcements, I got curious about how far open-weight models are behind the proprietary frontier and wanted to back this up with some numbers.

So I plotted the open-weight lag from May 2024 to December 2026. The Artificial Analysis Intelligence Index is useful for comparing new releases, and the evaluations it uses change between versions. To compare models over time on a common scale, I used the Artificial Analysis Progress Index v1.

How to read the chart: For each major open-weight model release, it takes the day its weights became public and then looked back to the first day a (publicly available) proprietary model matched or exceeded its score. The difference between those dates is the lag at release. Concrete example using Kimi K3.1 Pro: the day it was released it was on par with Claude Fable 5.1, which was released 64 days ago.

Several flagship open-weight releases were roughly 2 to 6 months behind at launch. Llama 3.1 405B was 71 days behind, DeepSeek-R1 was 130 days behind, Kimi K3 was 95 days behind, and Amazon Ergo was 175 days behind. The stepped line tracks the best publicly available proprietary score. Each dot marks the day an open-weight model's weights became public. Its horizontal line goes back to the first proprietary model to reach that score.

64 days in the plot is the lag when Kimi's weights became public on November 4. 93 days in the table is the lag as of December 3, 29 days after the weights release.

On December 3, 2026, Claude Fable 5.2 led the proprietary frontier with a score of 368. How far back do we have to go to find the scores of the open-weight leaders?

Kimi K3.1 Pro led open-weight models overall with a score of 337, a level Claude Fable 5.1 had reached 93 days earlier (about 3 months). The gap was 64 days when Kimi's weights came out on November 4. Amazon Ergo led US open-weight models with a score of 323, a level Claude Fable 5 had reached 177 days earlier (about 6 months). The gap was 175 days when Ergo's weights came out on December 1.

That puts the Chinese and US open-weight leaders about 3 months apart by this measure. Labs may have reached these scores earlier with private models.

## HN discussion highlights (item 50748168, 687pts, 550c)

[xvector] "Chinese and US open-weight leaders about 3 months apart" — Only true if the labs don't figure out anti-distillation. As of November it looks like they're actually trying, with attack success rate going from 54% to 0.2% in OAI's case. https://openai.com/index/combatting-adversarial-distillation
[regularfry] It's an arms race. Thinking traces are likely to get less relevant the more success comes from looped models, where there's an opportunity to just gradient-descent the reasoning rather than rely on model outputs.
[Zambyte] Open weight models right now are fantastic. Most of what people do can be comfortably done with qwen 3.8 flash next, which runs nicely on high-end gaming GPUs from a generation or two ago.
[user43928] Can be done? Perhaps. Comfortably? Definitely not. Upgrading GPT-5.6 Sol to Opus 5.5 made a world of difference in comfort for basic enterprise apps and microservices.
[melasadra] Mediocre developers have found themselves humbled by current public Opus/Astra/Fable on a regular basis. When building actual products with multiple technical and regulatory constraints, they point out edge cases I haven't considered.
[oh_no] I use Fable/Astra for maybe 20% of my work, but the bulk is a mix of models (90% Sol 6.2). Limited use of the most expensive models, mostly use expensive but subsidized (by work or plan) models.
