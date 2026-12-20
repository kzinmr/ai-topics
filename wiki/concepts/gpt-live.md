---
title: "GPT-Live"
created: 2026-07-08
updated: 2026-12-19
type: concept
tags:
  - realtime
  - multimodal
  - voice-ai
  - openai
  - model
  - translation
  - hn-popular
sources:
  - raw/articles/2026-07-08_openai_gpt-live.md
---

# GPT-Live

GPT-Live is OpenAI's **full-duplex voice interaction mode**, announced on July 8, 2026. It represents a major evolution beyond the previous [[concepts/openai/realtime-api|Advanced Voice Mode]], enabling simultaneous speaking and listening — a fundamental shift from the earlier half-duplex (turn-taking) paradigm.

## What Makes GPT-Live Different

Previous voice AI systems operated in **half-duplex mode**: one party speaks while the other listens. GPT-Live introduces true **full-duplex conversation**, where the model can speak and listen at the same time. This enables:

- **Natural interruption handling**: Users can interrupt the model mid-sentence without it stopping awkwardly or restarting. The model gracefully handles overlapping speech.
- **Background noise resilience**: Reduced sensitivity to ambient sounds, casual interjections ("yeah", "uh-huh"), and non-speech audio that previously confused [[concepts/openai/realtime-api|Advanced Voice Mode]].
- **Conversational backchanneling**: The model can process and respond to listener feedback (nods, murmurs) in real time, reproducing the social signals that make human conversation feel natural.

This moves voice AI from a "press-to-talk / release-to-listen" interaction pattern toward **persistent, always-on conversation** — closer to how humans actually talk.

## Key Use Cases

### Real-Time Translation
Several early users described GPT-Live's translation capabilities as making "human translators totally and absolutely a solved problem." The full-duplex design allows the model to translate speech as it's being spoken, with significantly lower latency than previous approaches. This positions GPT-Live as a direct competitor to dedicated translation devices and services.

### Language Learning
The HN discussion revealed strong enthusiasm for language learning applications. Previous voice modes lacked the feel of a natural conversation, making them poor practice partners. GPT-Live's ability to handle grammar corrections, mistakes, and non-fluent speech without breaking the conversational flow makes it substantially more useful for language learners.

### Natural Conversation
Beyond specific use cases, GPT-Live represents a step toward **ambient AI presence** — an assistant that participates in conversation naturally rather than requiring explicit invocation. This has implications for accessibility, elder care, and collaborative work environments.

## Technical Significance

The full-duplex architecture is a meaningful technical milestone in [[concepts/multimodal]] AI interaction:

| Aspect | Half-Duplex (Advanced Voice Mode) | Full-Duplex (GPT-Live) |
|---------|-----------------------------------|------------------------|
| Speaking + Listening | One direction at a time | Simultaneous |
| Interruption | Model stops mid-sentence | Graceful handling |
| Background noise | High false-positive rate | Improved filtering |
| Conversation feel | Turn-taking (walkie-talkie) | Natural flow |

This shift from **discrete turn-taking** to **continuous streaming interaction** parallels the broader industry movement toward real-time AI, including Google's Gemini Live and various open-source efforts.

## Market Context

GPT-Live launched amid intensifying competition in real-time voice AI:

- **Google Gemini Live**: Google's own full-duplex voice product, targeting similar use cases
- **Open-source alternatives**: Projects like **PersonaPlex** and several Chinese open-source efforts are exploring full-duplex voice models, though none match GPT-Live's polish
- **Positioning within OpenAI**: The launch came days before the expected GPT-5.6 model family announcement (Sol, Terra, Luna), suggesting GPT-Live is part of OpenAI's broader push toward real-time, persistent AI interaction

## Community Reception

The HN launch thread garnered **717 points and 109 comments**, becoming the #1 story. Key themes:

- **"Feeling the AGI"**: Multiple users described the experience as a qualitative leap — "feeling the AGI" was a recurring sentiment, marking how far voice interaction has come
- **Language learning excitement**: The most discussed use case; users noted that GPT-Live finally delivers the natural conversation feel missing from previous systems
- **Social dynamics**: Interesting discussion of how "quiet!" commands learned from AI interactions might affect human conversation patterns
- **Open-source gap**: Recognition that full-duplex remains under-explored in open-source, with PersonaPlex as one of few available alternatives

[[entities/simon-willison|Simon Willison]] covered the launch on his blog (simonwillison.net, July 8, 2026), providing independent analysis and broader AI community context.

## GPT-Live-1.2: full-duplex video (Dec 2026)

On December 18, 2026 OpenAI shipped **GPT-Live-1.2**, extending full-duplex voice to **full-duplex video** — the model consumes live camera/screen video while speaking and listening (HN 445 pts, 201 comments). Vendor benchmark table includes streaming-audio adaptations of AV-SpeakerBench and τ-Entity pass^3; 50.6% on one composite.

HN observations: (a) relationship to Skydive — Skydive runs on GPT-6.1 Terra for computer control; commenters expect a switch to Live-1.2 (nanomader); (b) long-standing complaints that ChatGPT voice mode ran on a GPT-4-era stack and could not parse non-speech audio ("tried to have it listen to a sound effect... couldn't"; guitar-tutor wishlist, sp1nnningaway); (c) reports of transcription-error blindness suggesting text-only piping — "something shady going on" (RomanKornev).

### Product & API surface (first-party, official post)

- **Default rollout**: GPT-Live-1.2 is the default voice model for **Plus, Pro, Business, Enterprise** (live video + screen sharing on iOS/Android); **GPT-Live-1.2 Quip** is the default for **Free and Go**, adding better intelligence than Live-1.1 plus improved audio perception and instruction following. Live-1.2 also powers voice in **Codex** and calls with the **dot** device.
- **Voices/languages**: 15 new ChatGPT voices (English UK/India/Australia/Ireland, Egyptian Arabic, Mandarin, Spanish-Spain, Turkish) → **41 voices across 11 languages** in ChatGPT; 10 new API voices (Turkish, Mandarin, Spanish, Korean, Egyptian Arabic, Indian English) → **40 API voices**.
- **API developer control**: full-duplex video is exposed in the OpenAI API; a new **`speech_eagerness`** parameter dials response pace up (faster back-and-forth) or down (more pause time to think). The model continuously processes speech + video frames and **delegates complex reasoning to frontier models** mid-conversation.
- **Benchmarks (vendor-reported)**: scored higher than or tied every other evaluated model on **4 of 5 video benchmarks** and higher than every model on **4 of 5 voice benchmarks**.
- **Accessibility**: positioned alongside [[concepts/openai/skydive]] for limited-mobility users; the **Be My Eyes** app (blind/low-vision users + sighted volunteers + AI) is testing Live-1.2 for real-time guidance on surroundings and everyday tasks.

**Source:** [[raw/articles/openai.com--index-introducing-gpt-live-1-2--e451cf92.md]]

## Related Pages

- [[entities/openai]] — OpenAI organization page
- [[concepts/openai/realtime-api]] — OpenAI's Realtime API and Advanced Voice Mode
- [[concepts/multimodal]] — Multimodal AI (voice as a modality)
- [[entities/simon-willison]] — Simon Willison's coverage of the launch
- [[concepts/speech-audio-asr-tts-voice]] — Broader speech and voice AI landscape
