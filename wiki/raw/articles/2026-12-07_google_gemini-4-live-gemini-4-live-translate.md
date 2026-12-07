---
title: "Introducing Gemini 4 Live and Gemini 4 Live Translate"
url: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/"
fetched_at: 2026-12-07T11:05:00+00:00
source: "blog.google"
tags: [google, gemini, speech, voice-ai]
---

# Introducing Gemini 4 Live and Gemini 4 Live Translate

Source: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/

Infrastructure & cloud Global network

Outreach & initiatives Creating opportunity

Products & platforms Products & platforms

Introducing Gemini 4 Live and Gemini 4 Live Translate

Gemini 4 Live and Gemini 4 Live Translate deliver faster, higher-quality, real-time audio experiences with proactive video and live translation across 70+ languages and over 2,000 expressive voices.

Member of Technical Staff, On behalf of the Gemini Audio Team

We’re introducing Gemini 4 Live and Gemini 4 Live Translate to provide faster, more natural real-time voice interactions and speech translation. These models reduce latency and improve reasoning, helping you communicate and complete tasks more effectively across languages and devices. You can try these updates today in the Gemini app, Google Translate, and Google AI Studio, or look for them in our upcoming intelligent eyewear launching on December 10.

We're introducing Gemini 4 Live and Gemini 4 Live Translate to provide faster, more natural voice interactions.

Gemini 4 Live cuts audio latency by over 3x and offers adjustable thinking levels for complex tasks.

Gemini 4 Live Translate reduces wait times for live speech translation across more than 70 languages.

Developers can access over 2,000 preset voices, custom voice replication, and proactive video in Google AI Studio.

These models are rolling out to the Gemini app, Search, Google Translate, Google Meet, and intelligent eyewear.

We’re introducing Gemini 4 Live and Gemini 4 Live Translate to make your voice conversations and language translations faster and more natural. These models significantly reduce wait times, allowing you to chat or translate speech in over 70 languages with better accuracy and rhythm. You’ll find these updates in the Gemini app, Google Translate, Google Meet, and our new intelligent eyewear, helping you communicate, learn, and work more effectively in your daily life.

Today we're announcing Gemini 4 Live and Gemini 4 Live Translate. Building on the capabilities of Gemini 3.8 Live and Gemini 3.5 Live Translate , these new models deliver even faster and more natural real-time interactions.

This generation cuts latency sharply, making real-time conversations and live speech translation feel more immediate. We’ve also added more than 2,000 preset voices for developers in Google AI Studio and the Gemini Live API. Each model is tailored to a different real-time need:

Gemini 4 Live: Cuts time to first audio by over 3x compared to Gemini 3.8 Live, with an optional high thinking level that improves multi-step reasoning for more reliable task completion. It also adds custom voice replication and proactive video for developers, and real-time visual responses.

Gemini 4 Live Translate: Cuts initial live translation start time nearly in half across more than 70 languages, with higher overall translation accuracy, and automatic echo reduction for clearer playback on speakers and wearables.

Both models are rolling out in Google AI Studio and the Gemini Live API . They are coming soon to Gemini for business and our newly announced intelligent eyewear with Gemini built-in . Gemini 4 Live is already available in Antigravity and the Gemini app, and is rolling out in Search. Gemini 4 Live Translate is rolling out in Google Translate and Google Meet.

Voice agents usually force a tradeoff. Fast models struggle with complex requests, while smarter models leave callers waiting in awkward silence — or listening to repetitive fillers — while they look up an order, check a policy, or coordinate a booking.

Gemini 4 Live bridges this gap by pairing speed with strong reasoning and task competition. It is more than 3x faster than Gemini 3.8 Live, cutting initial latency down to 0.39 seconds (from over a second in our previous generation). Plus, developers can also now adjust their thinking levels to match the situation, keeping responses faster for simple turns and turning up thinking levels for harder tasks. When a request requires multi-step tool calls behind the scenes, the model acknowledges the user right away and keeps the conversation moving more naturally while completing the work in parallel. At high thinking, Gemini 4 Live sits on the Pareto frontier of speed and reasoning quality. It reaches a 79.6% Tau Voice v2 score (up from 65.1% on Gemini 3.8 Live), so agents can finish complex tasks reliably without slowing down the conversation.

Smoother translation, at the pace of live conversation

Gemini 4 Live Translate brings accurate, live speech translation even closer to the rhythm of everyday conversation. Building on our previous model , Gemini 4 Live Translate cuts initial translation latency nearly in half. By reducing wait times from over three seconds to under two seconds, it allows listeners to easily stay in step with the speaker.

Great live translation is more than just about speed, it's about balancing three things at once: getting the words right, sounding natural, and keeping pace as someone speaks. Achieving this in real time is a difficult technical challenge that usually forces a tradeoff between speed and quality. To see how leading streaming models handle these tradeoffs, we ran automated benchmarks across 1,500 speech segments spanning 12 language pairs from FLORAS , ACL 60/60 , and MCIF .

Across these benchmarks, Gemini 4 Live Translate sits on the pareto frontier of translation quality and latency among evaluated models - with the fastest start time, natural voice quality, the highest speaker similarity, and consistent voice output.

How to read the metrics: S2S AutoMQM scores translation accuracy and fluency. For voice quality, UTMOSv2 measures naturalness, WavLM Similarity measures how closely the output matches the original speaker's voice, and WavLM Consistency checks for mid-session voice drift. For latency, Start Offset is the initial wait before translation begins, and S2S YAAL is the ongoing word-level lag behind the speaker.

Gemini 4 Live Translate starts fastest among evaluated models while delivering near-top translation quality.

Gemini 4 Live Translate balances high translation quality with low mid-session lag.

Gemini 4 Live Translate improves overall translation accuracy, including on pairs with significantly different sentence structures like English and Hindi, where differences in word order can make translation tricky.

Hear how Gemini 4 Live Translate translates everyday English into Hindi in the Google Translate app.

Live translation is also more reliable when you're listening out loud or having a face-to-face conversation. Improved echo handling helps keep the model from picking up and re-translating its own speaker audio, making hands-free use smoother on phones and our recently announced intelligent eyewear .

Richer voice libraries with more than 2,000 expressive voices

For developers in Google AI Studio and the Gemini Live API, we're bringing more than 2,000 production-ready voices to both Gemini 4 Live and Gemini 4 Live Translate. Developers can browse and select a preset voice in AI Studio — or specify one directly in the API — to fit the style and tone of their product

For teams building with Gemini 4 Live who have a signature brand voice, custom voice replication is also available to Tier 3 projects in the Gemini API, backed by verbal consent verification and safety guardrails.

Browse and audition over 2,000 expressive voices in Google AI Studio.

In the Gemini app, Gemini 4 Live also brings new voices with local accents from the U.S., U.K., India, Indonesia, South Korea, and Brazil. Users can switch voices directly in the Gemini voice picker to converse in a voice that sounds closer to home.

Try out new voices in the Gemini app and pick the voice that speaks to you.

Smarter voice agents that see the world and speak up when it changes

Natural conversation extends to vision. With proactive video, Gemini 4 Live can analyze a live camera or screen feed and speak up when the scene changes. Available via a toggle in Google AI Studio and in preview in the Gemini Live API, it lets developers build real-time assistants that can step in at the right moment without waiting to be asked.

This is critical for Aira , whose Aira Explorer app connects people who are blind or have low vision with trained human visual interpreters over live video. Aira is testing a proactive video prototype with trusted testers alongside its human team. It follows a live camera feed and calls out new details as they enter the frame without requiring re-prompts.

Aira's proactive video prototype describes surroundings, spots a dropped cloth, and identifies clothing as each enters the frame.

With proactive video in Google AI Studio, the agent stays quiet while you work and speaks up when visual guidance helps.

When proactive video is enabled, Gemini 4 Live achieves industry-leading performance on public benchmarks designed to evaluate when to speak without unnecessary interruptions. OmniInteract tests the model's ability to use Q&A-style interactions about incoming streaming video. While ProactiveVideoQA tests instruction-following-based moment retrieval. On both benchmarks, Gemini 4 Live leads among reported scores of streaming-capable systems.

This benchmark measures video proactivity during user-agent dialog. We evaluate this on the production API following the paper’s protocol and official scoring pipeline. Competitor scores are taken as reported in the original OmniInteract paper.

This benchmark measures proactive video understanding across a variety of domains. We evaluate on the WEB and EGO subsets, which represent 82.7% of turns in the full dataset; other subsets are omitted due to their compliance restrictions. Similar to other reported methodologies, we synthesize audio for the text prompts to simulate audio-visual streaming input and run against the production API. Competitor scores are as reported in their respective blog posts.

In Search Live , Gemini 4 Live brings multimodal output to voice conversations. Rolling out globally over the coming weeks, this update will provide glanceable visual responses generated in real time alongside the audio response. The on-screen text and visuals are tailored based on the user’s question so they can quickly reference helpful information, like product comparisons, local results, or step-by-step instructions, while continuing their back-and-forth conversation and exploring helpful links to the web.

Ask questions out loud with Search Live and get a real-time audio response paired with visual responses on screen.

In Antigravity , Gemini 4 Live powers native voice mode across the desktop app and CLI. This allows developers to brainstorm ideas, kick off multi-file tasks, and debug issues entirely hands free. Because conversation stays responsive while agents work in the background, you can hear live progress updates, interrupt mid-task to steer, and verbally approve routine steps. High-impact actions, meanwhile, still require a click. Developers can also add the same real-time voice layer to their own agents with the Gemini Live API.

Gemini 4 Live and Gemini 4 Live Translate also come together on our new intelligent eyewear with Gemini built-in , launching December 10. Gemini 4 Live enables on-demand camera-and-voice assistance when you ask about the world around you, like checking your calendar against an event poster or adding an item to your grocery list. Gemini 4 Live Translate brings fast, high-quality translations to the eyewear. Whether you're listening to a vendor at a market in Seoul or following a local tour guide in another language, you can hear what's being said translated in real time, hands-free.

Hands-free camera and voice assistance using Gemini 4 Live on intelligent eyewear.

Real-time face-to-face speech translation on intelligent eyewear powered by Gemini 4 Live Translate.

Gemini 4 Live Translate is also upgrading live speech translation across Google Translate and Google Meet. In the Google Translate app on Android and iOS worldwide, listeners can pair any headphones to hear live speech translated across more than 70 languages in nearly half the time — with more natural, everyday phrasing. In Google Meet, eligible Google AI subscribers and eligible Workspace customers get lower-latency, more accurate speech translation directly inside multilingual calls, helping global teams collaborate without losing the flow of conversation.

Building with Gemini 4 Live and Live Translate: early results from partners and developers

Through the Gemini Live API and Gemini for business, real-time voice and telephony platforms — including LiveKit, Agora, and Stream — make it straightforward to connect low-latency voice agents and live speech translation to existing phone lines, web apps, and live video streams.

See what developers are saying about building with Gemini 4 Live and Gemini 4 Live Translate.

Every audio stream from Gemini 4 Live and Gemini 4 Live Translate carries an imperceptible SynthID watermark so AI-generated speech stays detectable. For more details on evaluations, custom voice safeguards, and safety testing, review the model card .

Start using our latest Gemini Audio models

Gemini 4 Live is rolling out starting today:

For everyone: In Gemini Live in the Gemini app, Search Live, and intelligent eyewear (available for pre-order now, on shelves on December 10).

For developers: In preview in Antigravity , Google AI Studio , and the Gemini Live API . Custom voice replication is available to Tier 3 projects in the Gemini API.

For enterprises : Coming soon in Gemini for business via API.

Gemini 4 Live Translate is rolling out starting today:

For everyone: Globally in the Google Translate app on Android and iOS (works with any headphones), on intelligent eyewear (launching initially in the U.S. and Korea), and in Google Meet speech translation for eligible Google AI subscribers.

For developers: Via the Gemini Live API and in Google AI Studio .

For enterprises: Coming soon in Gemini for business via API, and in Google Meet speech translation for eligible Workspace subscribers.

Get the latest news from Google in your inbox

Sign up for our newsletters with product updates, event information, special offers, and more.

Check your inbox to confirm your subscription.

You can also subscribe with a different email address .

Your information will be used in accordance with Google's privacy policy. You may opt out at any time.

Introducing mid-conversation instructions in the Gemini API

The latest AI news we announced in November 2026

See what 14 builders are making with Gemini 4 models

4 new updates in the Android 17 December release

Build your audience and measure performance with new Search updates

What this year’s Black Friday trends say about how people shop

More of Google Google Products About the Blog
