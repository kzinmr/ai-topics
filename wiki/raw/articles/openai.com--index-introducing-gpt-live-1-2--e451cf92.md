---
title: "Introducing GPT-Live-1.2 with full-duplex video"
url: "https://openai.com/index/introducing-gpt-live-1-2"
fetched_at: 2026-12-20T10:02:51.700268+00:00
source: "OpenAI News"
tags: [blog, raw]
---

# Introducing GPT-Live-1.2 with full-duplex video

Source: https://openai.com/index/introducing-gpt-live-1-2

We’re introducing GPT‑Live‑1.2, our smartest and most natural-sounding voice model yet, with native support for full-duplex video.
With GPT‑Live‑1.2,
ChatGPT can listen, speak, and see all at once
with the same natural back-and-forth you’re used to with earlier GPT‑Live models. Live video is particularly useful for things like step-by-step guidance, proactive feedback, and translating written text. For example, you can point your camera at furniture you’re assembling and get live updates during each step of the process, or translate street signage while traveling abroad.
You’re always in control of what ChatGPT sees – the camera is only active when you turn on live video to ask questions about the world around you. You can also share your phone screen with ChatGPT and talk through what’s currently visible, like a car insurance form you’re filling out or finding your way around a new app.
GPT‑Live‑1.2 is now the default voice model for Plus, Pro, Business, and Enterprise users in ChatGPT, and includes live video and screen sharing on iOS and Android. It also powers voice in Codex and calls with your dot. GPT‑Live‑1.2 Quip is the default voice model for Free and Go users in ChatGPT. It brings better intelligence than GPT‑Live‑1.1 alongside improved audio perception and instruction following to our most accessible plans. We’re also launching 15 new voices in English (UK, India, Australia, Ireland), Egyptian Arabic, Mandarin Chinese, Spanish (Spain), and Turkish, bringing a total of 41 unique voices across 11 languages to ChatGPT.
Developers can now use GPT‑Live‑1.2 in the OpenAI API, including full-duplex video capabilities. We’re also launching 10 new voices in the API across Turkish, Mandarin, Spanish, Korean, Egyptian Arabic, and Indian English—bringing the total number of API voices you can choose to 40.
GPT‑Live‑1
introduced a full-duplex audio architecture, allowing the model to listen and speak at the same time. GPT‑Live‑1.2 extends this architecture to live video — enabling the model to listen, speak, and
see
all at once.
During voice conversations in ChatGPT, the model continuously processes speech and video frames from your camera or shared phone screen. At the same time, it determines when to speak or when to delegate more complex reasoning tasks to our frontier models. This lets the model do things like troubleshoot hardware issues, translate written text, or give visual feedback, all in real time.
GPT‑Live‑1.2 is much better at reasoning through what you’ve said and following your instructions, including things like how detailed responses should be and when and how it should chime in. Conversations also feel more natural and expressive, with more authentic and consistent accents across a wide range of languages. Even in noisy environments, it can distinguish between speakers, keep track of who said what, and recognize when it’s being addressed.
GPT‑Live‑1.2 scored higher than or tied every other model we evaluated on 4 out of 5 video benchmarks.
GPT‑Live‑1.2 also scored higher than every other model on 4 out of 5 voice benchmarks.
All scores in both tables are percentages. A dash means we don’t report a comparable score.
Live video in ChatGPT enables use cases that weren’t possible with voice alone. ChatGPT can now see the world around you and proactively respond to what it sees in real-time, making it particularly useful for answering questions, solving problems with step-by-step guidance, learning with proactive feedback, and translating written text.
Answer questions about the world around you
ChatGPT can help you follow your curiosity and answer questions about your surroundings. You can point it at a plant you want to identify, a city landmark you want to learn more about, or a parking sign you’re trying to decipher.
To use live video in ChatGPT, start a voice conversation and click the video icon in the top right corner. Once a live video session has started, you can have a conversation with ChatGPT about what your camera sees.
Troubleshoot problems with step-by-step guidance
ChatGPT can also guide you through solving everyday problems, such as troubleshooting a broken dishwasher, replacing a flat tire, or learning a new recipe. Show it what you see, and it can walk you through what to do step-by-step.
Full-duplex video lets ChatGPT listen, speak, and see simultaneously, so it can proactively chime in when it makes sense. During an intensive yoga session, it could react at the very moment when your form in a specific pose starts to waver.
When traveling somewhere you don’t speak the language, ChatGPT with live video can be particularly helpful with translating restaurant menus, navigating street signage, or explaining museum signs.
Screen sharing lets you talk to ChatGPT about an app, document, or anything else on your phone screen. For example, if you’re exploring a new app or trying to change an unfamiliar phone setting, you can share your screen and have ChatGPT guide you through it as you go.
To share your screen, open the + menu during a voice conversation and select “Share screen.”
GPT‑Live‑1.2 with live video is available in the OpenAI API, enabling developers to build voice agents that can hear, speak, and see at the same time. For example, an agent can guide a customer through connecting the right cables on a new router, while a software agent can follow a user’s shared screen and walk them through creating their first dashboard.
For more control over the pace of conversation, developers can also adjust how quickly the model responds with the new
speech_eagerness
parameter. Turn it up for faster back-and-forth exchanges, or down to give users more time to pause and think.
One of the most meaningful applications of realtime AI models is empowering people with disabilities.
Skydive
⁠
is a recent example of how AI can help those with limited mobility navigate their computers and get things done using only their voice. Similarly, GPT‑Live‑1.2 with live video can help people who are blind or have low vision navigate the world more independently.
Be My Eyes is an app that connects people who are blind or have low vision with sighted volunteers and AI-powered visual assistance. They have been testing GPT‑Live‑1.2 to help users get real-time guidance about their surroundings and complete everyday tasks with confidence.
“
Be My Eyes is on a mission to make the world more accessible to people who are blind or have low vision. GPT‑Live‑1.2 gives people greater independence in everyday life — by helping a parent work through homework with their child, offering feedback on an outfit or makeup for a night out with friends, or letting someone know when their taxi pulls up.
”
—Mike Buckley, CEO, Be My Eyes
“
The way I approach makeup as a blind person has always, always been to research the life out of whatever look I'm trying out. Today, live video walked me through a lighter smoky eye. I've never done one that minimal before, and this was a brand new selection of eyeshadow colors. It guided me correctly, advised me on very light product placement because pressed powder is a nightmare, and it made sure I was symmetrical.
There has been no model that can react quickly enough to do this before. I'm so impressed. More than that, I am deeply moved. I've avoided eyeshadow palettes for my whole life. This will change people's lives who have never had this freedom before.
”
—Danielle, Be My Eyes user
GPT‑Live‑1.2 builds on the safety training and safeguards of our previous voice models and introduces additional protections designed specifically for live video. We trained the model to recognize cues from video inputs and take potential risks into account when responding.
We expanded our audio safety evaluations to better reflect everyday conversations, including how the model handles sensitive topics and interacts with teens.
For video, we added video-input safety training and developed new evaluations using both filmed and synthetic footage.
GPT‑Live‑1.2 outperformed GPT‑Live‑1.1 on most of our audio safety evaluations. It also outperformed Advanced Voice Mode on our video safety evaluations. GPT‑Live‑1.2 Quip was broadly on par with the safety performance of GPT‑Live‑1.1 Quip. You can read more about safety testing in the
GPT‑Live 1.2 system card
⁠
(opens in a new window)
.
GPT‑Live‑1.2 is now the default voice model in ChatGPT, Codex, and Dots for all Plus, Pro, Business, and Enterprise users. GPT‑Live‑1.2 Quip is now the default voice model for Free and Go users in ChatGPT.
Live video and screen sharing are now available in ChatGPT on iOS and Android for all Plus, Pro, Business, and Enterprise users. These features are no longer powered by Advanced Voice, which we retired earlier this month.
Developers can build with GPT‑Live‑1.2 in the OpenAI API. See our
developer documentation
⁠
(opens in a new window)
for implementation details and examples.
While using live video, the model may make mistakes, such as missing quick movements, misreading small text, or claiming you completed a step you actually skipped. We’ll continue to work on improving the live video experience over time.
