---
title: "OpenAI Usage & Costs Admin API"
created: 2026-12-29
updated: 2026-12-29
type: concept
tags: [openai, api, api-billing, cost, observability, monitoring, developer-tooling]
sources:
  - raw/articles/developers.openai.com--cookbook-examples-completions-usage-api-readme--0e7f8792.md
  - https://developers.openai.com/cookbook/examples/completions_usage_api/readme/
---

# OpenAI Usage & Costs Admin API

Operational guidance for measuring an OpenAI project's **token activity** and **billable charges** through the Organization Admin API. The core idea, taken from OpenAI's Cookbook, is that these are *two different measurements* and a dashboard that conflates them will mislead you.

## The two-question start

OpenAI's framing for a cost change: "If your project's costs changed yesterday, start with two questions. Did the number of tokens change? Which line items contributed to the total?" That decomposition maps directly onto the two endpoints:

| Endpoint | Reports | Grouping for a project | Dashboard view |
|---|---|---|---|
| **Completions usage** | Activity (input/output tokens, request counts) | `model` and `project_id` | Chart daily input/output tokens; compare request counts by model |
| **Costs** | Charges and credits, which **can include services beyond completions** | `line_item` and `project_id` | Chart daily USD totals; break down charges/credits by line item |

Keep the two separate: the costs endpoint is not a per-model token meter — it aggregates billing line items that may cover non-completions products, so reconciling "tokens" against "dollars" requires joining the two series rather than trusting one.

## Read all pages before reporting

Both endpoints paginate by daily bucket. The example sets `bucket_width="1d"` and `limit=1` deliberately to exercise pagination, then walks two complete UTC days.

- Use **yesterday and the day before**, not today, so a partial current day does not distort the comparison. The interval runs from midnight UTC two days ago to just before midnight at the start of today.
- Each request returns one daily bucket. To read the second day, keep the same dates/grouping/filters and pass the first response's `next_page` cursor as `page`. **Use a separate cursor for each endpoint** — usage and costs paginate independently.
- Validate before printing: the first page must carry a cursor, the second must end the interval, and each bucket's `start_time`/`end_time` must line up with the expected day. A missing bucket or a failed second request leaves a gap, and the example stops before publishing any total. An empty `results` list *inside* a bucket is valid; a *missing* bucket is not.

## Parse money as Decimal, round only for display

Amounts come back as JSON numbers. The script loads them with `json.loads(..., parse_float=Decimal)` and returns dollar figures as **strings** so precision survives aggregation. Float accumulation on currency is the bug this avoids.

The synthetic fixture (two fictional models, one credit, two UTC days) is hand-checkable and is the point of the exercise — you can build a report against it **without any API key**:

| UTC day | Input tokens | Output tokens | USD |
|---|---|---|---|
| January 1 | 300 | 90 | 0.30 |
| January 2 | 160 | 40 | 0.055 |

Line items: Input $0.10, Output $0.28, Credit −$0.025 → total $0.355, matching the sum of the two days. Seven requests in total (`example-a` 6, `example-b` 1).

## Key handling and safety

Access requires an **organization Admin API key** (created by an org owner, per the Admin APIs guide). It grants sensitive permissions, so:

- Set `OPENAI_ADMIN_KEY` through your secret manager in a trusted local environment.
- Keep the key out of your checkout, logs, client applications, and CI; remove it from the shell when done and revoke any temporary key.
- The default run (`--live` with synthetic filters) makes four **read-only** requests, makes no model calls, and creates no remote resources. Expect `"source": "synthetic filters"`, two zero-token days, and `"total_usd": "0"` — a zero total confirms the filtered test completed and says nothing about your real bill.
- For real data, pass `--project-id` on a project you are permitted to inspect; output switches to `"source": "project"` and prints sensitive aggregates to the terminal (kept private; the script writes no files). If a request fails or a page is inconsistent, it exits with an error and discards partial results.

## Reproducing locally

Start in a Cookbook checkout with Python 3.14 and `uv`. The offline report needs no key:

```
cd examples/completions_usage_api
uv run --no-env-file --python 3.14 --locked python report.py
```

Add `--live` to hit the real Admin API, and `--with matplotlib` in a separate session to render `usage.png` from the same fixture.

## Engineering interpretation

This is measurement tooling, not an authorization or budget-control surface: "a routing/billing answer is not a policy." The two-endpoint separation exists precisely because costs include non-completions services — treating the costs endpoint as a model-level usage meter will silently attribute unrelated charges to your LLM spend. Validate pagination completeness before trusting any total, and never let a partial day leak into a day-over-day comparison.

## Related

- [[concepts/openai/responses-api]] — the completions-side interface whose tokens the usage endpoint meters
- [[concepts/openai/agents-api]] — managed sessions that also consume billable tokens
- [[concepts/token-capital]] — token efficiency as an economic resource (distinct topic: this page is about *observing* spend, not reducing it)
- [[entities/openai]] — parent organization and Admin API surface

## Sources

- [Monitor project usage and costs with the Admin API](https://developers.openai.com/cookbook/examples/completions_usage_api/readme/) — OpenAI Cookbook, fetched 2026-12-29.
