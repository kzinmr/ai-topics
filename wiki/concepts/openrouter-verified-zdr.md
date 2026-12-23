---
title: "OpenRouter Verified ZDR (audited zero-data-retention tier)"
type: concept
created: 2026-12-23
updated: 2026-12-23
tags: [zero-data-retention, openrouter, privacy, llm-inference, security-audit, third-party-risk, data-retention, trust]
confidence: high
related:
  - "[[concepts/zero-data-retention]]"
  - "[[entities/openrouter]]"
  - "[[concepts/anthropic-opus-5-6-enterprise-data-retention-efs]]"
  - "[[concepts/dragos-inference-canary-study]]"
sources:
  - raw/articles/2026-12-23_openrouter_verified-zdr.md
  - https://openrouter.ai/blog/announcements/verified-zdr/
  - https://news.ycombinator.com/item?id=51012951
---

# OpenRouter Verified ZDR (audited zero-data-retention tier)

On **December 22, 2026** OpenRouter announced **Verified ZDR** (HN **493 pts / 216 comments**, item 51012951) — a new tier for inference providers that meet a higher bar than its standard ZDR label, directly answering the 2026 pattern (documented in [[concepts/zero-data-retention]]) that self-declared "no logging" claims are unfalsifiable.

## How the audit works

- **Approved independent auditors only**; new firms admitted only with OpenRouter security approval.
- **Quarterly re-audit** required to keep the flag (an audit is a point-in-time snapshot; systems drift).
- **One shared definition**: every engagement tests against OpenRouter's published ZDR definition.
- **Provider pays the auditor directly; OpenRouter takes no fee** ("You cannot buy Verified status from us").
- OpenRouter receives the **full report simultaneously** with the provider (unedited findings).
- **Conflict-of-interest disclosure**: auditors must reveal other paid relationships with the provider (consulting/pentest) in the previous 24 months.
- Standard (unaudited) ZDR label remains available.

## OpenRouter's ZDR definition (what passes)

Prompts/completions/images/files/tool inputs+outputs must **not** be written to: disk, object storage, databases, warehouses, backups, logs, traces, metrics, error reports, crash dumps, or third-party observability tools. Memory/KV caches live only as long as needed to serve. **Not used for training, evaluation, fine-tuning, or human review.** Not sent to any party undisclosed to OpenRouter. Any allowed exception (e.g. legally required abuse retention) must be listed explicitly with its retention period on the endpoint.

Audits are evidence-based: end-to-end request-path data-flow mapping plus **component-level source-code review** (logging, crash reporting, caches/queues, telemetry labels, mirroring/replay/eval/training pipelines, derived data like hashes/embeddings/token counts that can be linked back, memory-snapshot/swap/tracing runtime modes) and infrastructure-as-code/config review.

## Community reception (HN item 51012951)

- **Approval**: Fergusonb — "this should have been how it always was; I was maintaining a list of ZDR providers I perceived as more trustworthy, this effectively solves that." Several want jurisdiction-based blocklists on top.
- **"Not really zero" objection**: the explicit-exception clause ("legally required abuse retention") led egorfine to conclude "So, no ZDR"; zamadatix/josephh counter that screening exceptions with stated retention periods are compatible with a meaningful ZDR brand. nwlieb points out OpenRouter's own **CSAM screening** means it is not pure ZDR (see the linked csam-screening announcement).
- **Audit-skepticism**: sparkling — quarterly audits beat "trust me bro" but calling it "verified" is a stretch (set `LOG_ALL_PROMPTS=0` before the auditors arrive); londons_explore invokes the Big-4 reputational-audit model; figmert recalls the honeypot-URL study (cf. [[concepts/dragos-inference-canary-study]]) where providers *claiming* ZDR were caught logging.
- **Market read**: vb-8448 plans to watch January stats for an "Anthropic effect" — whether Anthropic's same-week self-serve 30-day retention requirement ([[concepts/anthropic-opus-5-6-enterprise-data-retention-efs]]) pushes verified-ZDR demand up.

## Assessment

Verified ZDR is the clearest institutional response yet to the "ZDR is a promise, not a property" problem: it converts privacy into an auditable, re-testable claim with a published definition — while the thread correctly notes the residual trust holes (auditor capture, exception clauses, automated abuse screening, undisclosed routing geography).

## Related Pages

- [[concepts/zero-data-retention]] — the concept and its 2026 failure evidence
- [[entities/openrouter]] — announcing router
- [[concepts/anthropic-opus-5-6-enterprise-data-retention-efs]] — same-week provider-side retention requirement
- [[concepts/dragos-inference-canary-study]] — canary study that exposed fake-ZDR providers
