---
title: "Qida — ElevenLabs caregiver-interview case study"
type: query
created: 2026-12-15
updated: 2026-12-15
tags: [voice-ai, case-study, healthcare, ai-adoption]
confidence: medium
sources:
  - raw/articles/2026-12-15_elevenlabs_qida.md
related:
  - "[[entities/elevenlabs]]"
  - "[[concepts/ai-for-customer-and-voice-work]]"
---

# Qida — ElevenLabs caregiver-interview case study

Metrics snapshot from ElevenLabs' Dec 13, 2026 customer story on **Qida** (Barcelona-based in-home care platform), useful as a hard-numbers reference for voice-agent ROI claims (vendor-reported, no independent audit).

## Reported metrics

| Metric | Outcome |
|---|---|
| Share of caregiver-selection interviews run by agents | **60%** |
| Candidates finishing interview within 24h of reaching the stage | **97%** |
| Completed selection paperwork done entirely via the WhatsApp agent | **77%** |
| Candidates interviewed via both phone and WhatsApp | 17% |
| Selection-team capacity freed | **+24%** |
| Half of interviewed candidates finish within | 20 minutes |

## Architecture notes

- One ElevenAgents platform runs both the **voice (phone)** and **chat (WhatsApp)** agents; candidates can ask for a call-back.
- A second WhatsApp agent handles selection paperwork.
- Health-sector compliance framing: **data residency**, auditable conversation logs, version control on every agent.
- COO Pau Puigpelat: "every care professional who applies gets a response within minutes, and our team gains 24% in capacity to dedicate to what needs a person."

## Reading

The 60%/97% pair is the transferable datapoint: agents do not merely cut cost in candidate screening — they compress *time-to-completion*, which changes funnel conversion (97% within 24h vs a human-scheduling queue). The +24% capacity (not headcount reduction) matches the Jevons-style "reallocate up the stack" pattern seen in [[entities/harvey]]. Related: [[concepts/ai-for-customer-and-voice-work]].

**Source:** [[raw/articles/2026-12-15_elevenlabs_qida.md]]
