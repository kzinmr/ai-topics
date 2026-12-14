---
title: "Seagate HDD Sold-Out — AI Datacenter Storage Squeeze (2026)"
created: 2026-12-14
updated: 2026-12-14
type: concept
tags: [ai-economics, infrastructure, storage]
sources:
  - raw/articles/2026-12-14_tomshardware_seagate-hdd-sold-out--90a5db8fd3faf5cd.md
  - "HN: https://news.ycombinator.com/item?id=50871734 (277p/210c, 2026-12-13)"
confidence: medium
---

# Seagate HDD Sold-Out — AI Datacenter Storage Squeeze (2026)

In December 2026, **Seagate disclosed that it has sold out its entire HDD production volume for the next year** — committing volumes, delivery schedules, and pricing in advance — while *still not having found a price ceiling*, per comments by EVP/CFO **Gianluca Romano** at the Barclays 24th Annual Global Technology Conference. The story is a concrete, hard-goods data point for the AI-infrastructure-boom debate: the shortage is no longer just GPUs and power — **nearline disk has become a rationed input**, and pricing power has flipped decisively to the supplier.

## The numbers (all company-reported ⇒ confidence: medium)

| Signal | Value |
|---|---|
| Forward capacity sold out | **all of next year** committed in advance |
| Supply–demand gap maintained | **14 consecutive quarters** |
| Seagate gross margin | **~20% → 60%** |
| Exabyte shipment growth outlook | **mid-20% range** over 2–3 years |
| HAMR share of DC exabytes (end of current Q) | **~half** |
| Cost-per-TB improvement | fell from **mid-teens** to **~5–6%** last quarter |

Romano: *"We increase that price a little bit to see if there is a peak somewhere. And so far, we have not achieved that peak."* Extra capacity beyond committed volume is offered during the quarter at a higher price — explicitly used as a demand probe.

## Technology & supply constraints

The exabyte-growth thesis rests on **HAMR (Heat-Assisted Magnetic Recording)**: roadmap platforms run **Gen 1 at 30 TB → Gen 2 at 40–44 TB+ → Gen 3 up to 50 TB** (5 TB/disk), with Gen-3 qualification expected around a year out. But HAMR is the bottleneck as much as the enabler — it takes longer to manufacture and needs more equipment and factory space, and **rising electronics and memory costs** are eroding cost-per-TB gains (Seagate added price hikes to offset them, expecting some components to cheapen within ~a year).

The component chokepoint is structural: **Seagate and Toshiba are competing to acquire TDK's HDD magnetic-head business** — TDK is the industry's only *independent* head supplier (Toshiba's sole source; Seagate and Western Digital make heads in-house). Toshiba denied interest; talks remain preliminary. A single-supplier head market sitting behind a sold-out industry is the kind of concentration that turns a shortage into a pricing regime.

## Why it matters for AI

HDD nearline storage is the substrate for AI-era **data lakes, checkpoints, and cold/warm training data** — the cheap-at-the-bottom of the storage hierarchy that lets frontier labs keep exabytes of tokens, weights, and logs. A 14-quarter supply–demand gap and 20%→60% margins indicate the AI buildout is now propagating into *commodity* infrastructure, not just accelerators. It corroborates the broader [[concepts/ai-economics]] bubble/boom tension: real demand pressure at the hardware layer, but with the classic supplier-side scarcity-pricing and "is it real demand or projection?" questions the HN thread pressed hard.

## Caveats / community skepticism

- **All headline figures are company-reported** at an investor conference — the most flattering possible source. Per standing rules, vendor-reported numbers ⇒ `confidence: medium`.
- **The HN thread (277p/210c) was broadly skeptical**: a recurring claim that "sold out" means *projected* to sell, used to raise prices "just like the RAM cartel"; that already-built datacenters run **under 50%** utilization while builders take on debt they can't energize due to **power restrictions** — i.e., is the shortage hardware-side or demand-side, and are labs/storage vendors lying about saturation to move stock? At least one commenter countered that pre-committing capacity via contracts is normal industrial practice ("Happens all the time").
- Tom's Hardware frames it as possibly the first time an IT vendor has sold its *entire forward manufacturing capacity* this far ahead — but that framing itself depends on the company's own definition of "committed."
- Forward-looking guidance ("mid-20% exabyte growth") is an aspiration contingent on HAMR ramping on schedule.

## Related

- [[concepts/ai-economics]] — boom/bubble tension; commodity-hardware price signal
- [[concepts/subprime-data-center-crisis]] — datacenter financing/utilization risk
- [[concepts/china-datacenter-buildout]] — parallel buildout demand pressure
- [[concepts/nvidia-45c-data-center-cooling]] — the power/cooling constraint that pairs with storage
