---
title: "Cohere Transcribe 2 (Open-Weight ASR)"
created: 2026-12-08
updated: 2026-12-08
type: concept
tags:
  - model
  - speech-recognition
  - open-weight
  - cohere
  - benchmark
  - multimodal
sources:
  - raw/articles/2026-12-08_cohere_transcribe-2-open-weight-asr.md
  - raw/articles/simonwillison-net-2026-dec-8-earshot--de77ce4e.md
related:
  - "[[concepts/speech-audio-asr-tts-voice]]"
  - "[[concepts/openai/whisper-asr]]"
  - "[[concepts/gemini-3-5-transcribe]]"
  - "[[entities/cohere]]"
  - "[[concepts/local-llm/local-ai]]"
---

# Cohere Transcribe 2 (Open-Weight ASR)

**Cohere Transcribe 2** is an open-weight (Apache 2.0) automatic speech recognition model released by Cohere on December 7, 2026, alongside a 450M-parameter **Transcribe 2 Nano** variant. Cohere claims it is the highest-ranked open-weight model on the Hugging Face Open ASR Leaderboard across both English and multilingual tracks, positioning it as the new open baseline against OpenAI Whisper large-v3, NVIDIA Nemotron 3.5 Transcribe, and commercial APIs (ElevenLabs Scribe v3, Microsoft MAI-Transcribe-2, Mistral Voxtral Mini Transcribe 3, Google Gemini 3.5 Transcribe).

## Key numbers

| Metric | Transcribe 2 | Transcribe 2 Nano (450M) |
|---|---|---|
| English WER (7-dataset avg, Open ASR LB) | 4.39% (−1.87pp vs original Cohere Transcribe, −3.45pp vs Whisper large-v3) | 5.22% (beats ElevenLabs Scribe v3, Voxtral Mini) |
| European languages WER (6 langs) | 2.55% (edges out MAI-Transcribe-2) | — |
| FLEURS WER (14 trained languages) | 2.99% (>40% lower than Whisper large-v3 and Nemotron 3.5; within 0.3pp of MAI-Transcribe-2 / Scribe v3) | — |
| Arabic (Open Universal Arabic ASR LB) | 19.96% | 22.29% (both surpass Cohere Transcribe Arabic) |
| CHiME-6 far-field multi-speaker WER | 13.26% (38% lower than Scribe v3, 35% lower than Whisper large-v3) | — |
| Long-form English (6 datasets) | 7.77% | 8.20% |
| Batch offline throughput | >8,700x real time (30x faster than next-most-accurate open model) | >20,000x real time |
| vLLM serving (single H100, long audio) | 4,310x RT | 8,120x RT |

Other properties: trained on 14 languages with automatic language detection (WER cost <= 0.37pp), configurable verbatim/clean transcription, native word-level timestamps that top the FA-Bench leaderboards (forced alignment and ASR-with-timestamps) among open-weight and commercial systems, and a 2.5x vLLM throughput optimization for the `cohere-transcribe-2.0` architecture. Human head-to-head evaluations preferred Transcribe 2 in every open-weight comparison and over several proprietary models. Weights are on Hugging Face; day-one ecosystem adoption in dictation apps (Superwhisper, Handy, Spokenly, TypeWhisper, OpenWhispr, Whisper Memos).

## Nano in the browser: Earshot (Dec 8, 2026)

The Nano variant's edge story reached a new floor: Robert Wittams (whose earlier **Earshot** port Willison had covered) used **Claude Opus 5.5** to port Transcribe 2 Nano to **ONNX** and quantize it to **4 bits**, collapsing the model from ~933 MB to **~290 MB** — small enough to run real-time speech-to-text inside a browser tab. The Hugging Face Spaces demo reportedly loaded and ran live transcription in **Mobile Safari on an iPhone**, with no server round-trip. Willison's framing ("...or so I thought") directly extends the day-1 "too big for WebAssembly" observation: an Apache-2.0 frontier-adjacent ASR model is now a browser-native, on-device capability. This is a concrete data point for the [[concepts/local-llm/local-ai]] "local is good enough" thesis (and for the broader on-device / no-cloud premise in [[concepts/eu-chat-control]], where client-side inference is the argument against mandated backdoors).

Source: raw/articles/simonwillison-net-2026-dec-8-earshot--de77ce4e.md

## Reception (HN 50799662, 379 pts)

The HN thread was notably skeptical, with two recurring counter-frames:

- **Vendor lock-in economics**: several commenters argued Cohere's open-weight release strategy is undermined by its sovereign-AI commercial positioning and government funding ("$2B+"), and that benchmarks compare against an *outdated* MAI-Transcribe build — a refreshed comparison "won't be so impressive" ([wahnfrieden]).
- **Benchmaxxing skepticism**: ASR benchmarks were called gameable the same way LLM leaderboards are — "they're all benchmaxxed... then in practice they hallucinate catastrophically and still get beaten by Whisper v3 from like four years ago" ([nxtfri]); a related complaint asked why benchmarking companies are "so helpless against benchmaxxing" ([howunfortunate]). The Nano variant, however, drew praise as genuinely edge-viable ("instant on my Mac... basically perfect" per the Handy founder quote, echoed in-thread).

A side thread on whether human interpreters (UN-level) are still needed landed on "where human judgement is legally accountable, yes" — accuracy responsibility, not raw WER, as the moat ([pornel]).

## Context

This release continues the late-2026 pattern of frontier-adjacent labs using Apache-2.0 model releases as a distribution wedge (see also the Higgs TTS 3.1 results in [[concepts/ai-voice-fraud]] and the local-inference "good enough" thesis in [[concepts/local-llm/local-ai]]). For ASR specifically it compounds the open-vs-closed convergence story: an Apache-2.0 450M model now beats multiple commercial transcription APIs on English, which undercuts per-hour pricing for hosted ASR the same way "good enough" open LLMs undercut hosted agent tokens.

## Related Pages

- [[concepts/speech-audio-asr-tts-voice]] — ecosystem overview this release slots into
- [[concepts/openai/whisper-asr]] — the 2022-era open baseline every table here measures against
- [[concepts/gemini-3-5-transcribe]] — Google's hosted counterpart, beaten by Nano on some English evals
- [[entities/cohere]] — publisher; sovereign-AI commercial context for the release
- [[concepts/local-llm/local-ai]] — same-week "local models are good enough" discourse

## Sources

- https://cohere.com/blog/transcribe-2 (official launch post, Dec 7 2026; full text in `raw/articles/2026-12-08_cohere_transcribe-2-open-weight-asr.md`)
- https://news.ycombinator.com/item?id=50799662 (HN discussion, 379 pts)
- https://huggingface.co/CohereLabs/cohere-transcribe-2.0 (model weights, Apache 2.0)
