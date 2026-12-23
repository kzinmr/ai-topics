---
title: "Cloudflare Removes Its 'We Don't Train LLMs on Your Data' Promise (Dec 2026)"
type: concept
created: 2026-12-23
updated: 2026-12-23
tags: [privacy, transparency, governance, model-training, trust, open-weight]
sources:
  - raw/articles/2026-12-23_hn_cloudflare-responsible-ai-removes-no-training-promise.md
confidence: medium
related:
  - "[[entities/cloudflare]]"
  - "[[concepts/cloudflare-llm-infrastructure]]"
  - "[[concepts/zero-data-retention]]"
  - "[[concepts/ai-gateway]]"
  - "[[concepts/pretraining-data-misalignment]]"
---

# Cloudflare Removes Its "We Don't Train LLMs on Your Data" Promise (Dec 2026)

In December 2026 an HN reader noticed (HN 546 pts, 60 comments, Dec 23) that **[[entities/cloudflare]]'s "Responsible AI" page had quietly deleted a sentence it had carried weeks earlier**. Two [[concepts/zero-data-retention]]-style Wayback snapshots pinned the change precisely:

- **Dec 8, 2026 snapshot:** *"What sets us apart is we do not train large language models (LLMs) ourselves, so customers never need to worry that their data is used to train LLMs."*
- **Dec 15, 2026 snapshot:** the sentence was **gone**.

The removal is the artifact under scrutiny — the current page no longer contains the promise, so the Wayback diff *is* the primary evidence.

## What likely happened

The thread converged on a mundane explanation rather than a scandal: Cloudflare **started training its own models**. Per commenter `dmk`, Cloudflare released **Clef and Clef-flash in October 2026** — "basically fine-tuned Qwen" — plus an **RL fine-tuning** feature launched alongside its [[concepts/ai-gateway]]. Once Cloudflare trains LLMs itself, both halves of the sentence ("we do not train LLMs ourselves" *and* "so customers never need to worry…") stop being literally true, and the cleanest fix is to delete the whole claim.

A related Cloudflare launch noted in-thread: a **WAF powered by small models** (blog.cloudflare.com/autonomous-waf/), which for some made it "make sense that network usage would feed into this."

## The two readings of the deletion

The discussion split along a familiar [[concepts/zero-data-retention]]/trust axis:

- **Benign / factual-correction:** an employee realized the statement was no longer true (because they now train models) and marketing removed it. The concern was never about *customer* data; training on Qwen-derived models ≠ training on customer traffic. (`venussnatch`, `itake`, `dmk`)
- **Weasel-word / transparency failure:** the *entire* sentence was removed, not just the now-false "we don't train LLMs" half — including the "never need to worry that their data is used" clause. Deleting the reassurance rather than correcting it is the suspicious part. (`embedding-shape`, `majorchord`, `saussianglat`)

## The "customer data" definitional trap

The sharpest point (from `gruez`): even with **no nefarious activity**, an enterprising lawyer could argue that training on **Common Crawl** counts as training on "customer/user data," because that content arguably still belongs to the user even though Cloudflare obtained it independently. Cloudflare's unique position sharpens this — as the reverse-proxy / DNS operator, it "gets more user data than Google at this point" and is structurally a man-in-the-middle for billions of web requests (`cyanydeez`, `kordlessagain`, `AznHisoka`). `chpatrick` quipped the "ingenious" framing: block other people's crawlers, crawl everything yourself — though `gruez` noted Cloudflare's own crawling product explicitly says it does **not** bypass Cloudflare's protections.

## Where the real answer lives (not the marketing page)

Multiple commenters (`UqWBcuFx6NV4r`, `dmk`, `hizlikovboy2023`) pushed back that the Responsible AI page is **marketing copy**, not the contract: as a B2B company, Cloudflare's actual obligations are spelled out in the **DPA, AI Gateway, and Workers AI terms**, where enterprise buyers' lawyers scrutinize the language. On this reading the edit is a "nothingburger" — a docs/marketing page being made factually honest, with the formal terms unchanged.

## Why it matters

This is a case study in **trust-washing vs. contract-warranty** for AI vendors ([[concepts/zero-data-retention]], [[concepts/pretraining-data-misalignment]]). A vendor's public "Responsible AI" page is a marketing surface that can silently drift; the durable commitments are the negotiated terms. The Cloudflare episode is the inverse of a data-breach scandal — nothing leaked, but a *promise disappeared*, and the community flagged that **un-promising** is itself a signal worth watching. It also illustrates the [[concepts/ai-gateway]] tension: gateway/RL-fine-tuning products create exactly the ambiguity where "we only train on your own traffic" needs an explicit, contractual statement rather than a deleted sentence.

## See also

- [[entities/cloudflare]] — company entity (Agents SDK, AI Gateway, Workers AI, Clef models)
- [[concepts/cloudflare-llm-infrastructure]]
- [[concepts/zero-data-retention]] — the vendor-promise genre this sits in
- [[concepts/ai-gateway]] — the product that introduced the RL-fine-tuning ambiguity
- [[concepts/pretraining-data-misalignment]]
