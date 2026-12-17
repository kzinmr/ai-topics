---
title: "How To Get Started With The ElevenLabs MCP"
source: "ElevenLabs Blog"
url: "https://elevenlabs.io/blog/get-started-with-elevenlabs-mcp"
scraped: "2026-12-17T06:00:08.849292+00:00"
lastmod: "2026-12-16T06:30:22.361Z"
type: "sitemap"
---

# How To Get Started With The ElevenLabs MCP

**Source**: [https://elevenlabs.io/blog/get-started-with-elevenlabs-mcp](https://elevenlabs.io/blog/get-started-with-elevenlabs-mcp)

Blog
Product
How to get started with the ElevenLabs MCP
Written by
Aneri
Amin
Published
Dec 16, 2026
Listen
Listen to this article
0:00
0:00
0:00
1.0x
Get started with the ElevenLabs MCP
On this page
Introduction
Step 1: Connect the ElevenLabs MCP
Step 2: Ask for what you want
More you can do
Step 3: Refine the results
Credits and limits
Get started
The ElevenLabs MCP connects the assistant you already use, such as Claude, ChatGPT, or Codex, to ElevenLabs. You can describe what you need in plain language and your assistant generates it with our models, with no new interface or context switching required.
Setup is a one-time OAuth sign-in, with no API keys, and you can revoke access anytime. Anything generated uses your workspace's credits at the same rate as the ElevenLabs app, and everything you make lands in your ElevenLabs workspace.
Step 1: Connect the ElevenLabs MCP
Claude:
open Plugins, search for ElevenLabs, and select Add. Then select Connect and sign in.
ChatGPT:
open the apps directory, search for ElevenLabs, and select Add to ChatGPT.
Claude Code:
run claude mcp add --transport http elevenlabs
https://api.elevenlabs.io/v1/mcp
, then run /mcp inside a session to complete the sign-in.
Codex:
run codex plugin marketplace add elevenlabs/plugin, then codex plugin add elevenlabs@elevenlabs, then codex mcp login elevenlabs.
GrokBot and Hermes:
add ElevenLabs from the plugin directory and sign in.
Signing in takes you to ElevenLabs, where you choose a workspace and select Authorize.
Step 2: Ask for what you want
In your assistant’s chat window, describe the result the way you would brief a collaborator. Your assistant picks the model and settings, and you can name a voice, a length, or a style when it matters.
Voices
Generate speech with
Eleven v4
, our most emotive voice model, in any voice in your workspace. Use it for voiceovers on product videos, ads, and explainers, narration for courses, audiobooks, and podcasts, and characters for games and animation.
There are four ways to pull in a voice:
Pick:
browse the
Voice Library
and filter by language, accent, and style.
Design:
describe a voice in a sentence and choose from three previews.
Clone:
Instant Voice Cloning
makes your own voice from a minute or two of clear audio. Professional
Voice Cloning
requires 30 minutes or more of recorded audio for a closer match. Clone only your own voice, or one you have permission to use.
Perform:
record a line yourself and convert it with
Voice Changer
.
How it works:
Describe the delivery you want, or add
audio tags
like [softly] or [laughs] to direct the performance.
Each line comes back as two takes, so you can pick the one that fits.
For a scene with several characters, ask for a dialogue and give each speaker a voice.
Try:
"Write a 20-second voiceover for this product video in a warm British voice."
"Design a voice for a gruff old sea captain and let me hear three previews."
"Read this scene as a dialogue between my narrator voice and my captain voice."
Voice Changer
Change the voice in a recording and keep the performance.
Voice Changer v2
carries your timing, inflections, and breaths into the new voice, and it works with singing. Use it for character voices in film, games, and animation, song demos, and fixing a line without re-recording the whole take.
How it works:
Record or upload spoken or sung audio, and choose the voice to convert it to, including your own cloned voice.
Clean recordings give the best results.
Try:
"Use Voice Changer on this recording with my narrator voice."
Sound effects
Generate
sound effects
with
SFX v3
from a text description. Use it for sound design in videos, ads, and podcasts, ambience and foley, UI sounds, transitions, and game audio such as footsteps, doors, and pickups.
How it works:
Describe the sound, the setting, and how it should feel, such as "rain on a window at night."
Each prompt returns several variations to choose from, with clips up to 30 seconds long.
Sound effects are royalty free, and paid plans include commercial use.
Try:
"Generate footsteps on gravel, a car door closing, and rain on a window."
"Create 10 seconds of ambience in a busy coffee shop."
"Make a short, bright chime for a completed level."
Music
Generate original music with
Music v2
, our next-generation music model. Use it for background music under videos and ads, podcast intros and beds, game soundtracks, and full songs with
vocals
.
How it works:
Describe the genre, mood, instruments, structure, and length.
Ask for an instrumental, or a full song with vocals and lyrics, in multiple languages.
Open a track in the ElevenLabs app to regenerate just one section.
Tracks are cleared for commercial use, and what's included depends on your plan.
Try:
"Make a 60-second lo-fi music bed with no vocals for a product video."
"Write a 30-second upbeat pop jingle with vocals for a coffee brand."
"Make a 90-second calm menu theme for a game with piano and soft strings."
Speech to Text and captions
Turn audio and video into captions, subtitles, and editable transcripts with
Scribe v3
, in 90+ languages. Use it for captions on social videos, subtitles for long-form video, podcast show notes, interview transcripts, and meeting notes.
How it works:
Upload audio or video, including MP4, MOV, MP3, and WAV files.
Scribe v3 labels who said what, even with three or more people talking.
For live use, Scribe v3 Live transcribes speech as it is spoken, with speaker labels and turn detection.
Try:
"Transcribe the attached interview and label each speaker."
"Transcribe this video and write captions for a 30-second cut."
Dubbing
Translate audio and video into 90+ languages with
Dubbing
v2 while keeping the original speaker's voice. Use it to localize YouTube videos, courses, ads, podcasts, and product demos.
How it works:
Dubbing v2 works from the original audio, not a transcript, so the performance carries over into every language.
Each speaker's voice, pitch, and tonality are kept automatically, with no setup.
Timing stays in sync with the original.
Try:
"Dub this clip into Spanish and Japanese and keep my voice."
More you can do
Voice Isolator
Remove background noise and music from speech. Use it to rescue a take recorded in a noisy room or to clean a clip before you transcribe or dub it.
"Clean the background noise out of this interview recording."
ElevenAgents
Create, configure, test, and manage voice and chat agents from the same connection. Review how your agents perform, update prompts and settings, and spin up new agents for support, sales, or bookings.
"Summarize the top topics from my support agent's conversations this week."
Images and video
Generate and edit images, animate them into video, and add a
voiceover
or lipsync. For game and animation projects, use it to explore characters, worlds, levels, and items in one art direction before you build them.
"Create a character sheet for a fantasy alchemist: front and back views, a large hero pose, four expressions, and three props. No text."
"Create a world design sheet for floating sky islands: one wide establishing shot, four location thumbnails, and a color script from dawn to night. No text."
"Create an item sheet with sixteen fantasy adventure items on a parchment background. No text."
Put it all together
The tools work together in one conversation. A single brief can produce the characters, the voices, the music, and the sound effects for the same project.
"Design a narrator voice for my game, record these three lines, make a 90-second menu theme, and generate sound effects for jump, land, and coin pickup."
Step 3: Refine the results
Ask for changes in the same conversation, so your assistant builds on what it already made.
Refer to a result by its position, such as "use the second take" or "make the third track faster."
Open any result in ElevenLabs to play, compare, edit in Studio, and download it.
Don't ask your assistant to retry a generation that's still running. Each retry starts and charges a new generation.
Credits and limits
Generations use the credits of the workspace you sign in with, at the same rate as the ElevenLabs app. Go, Starter, and Creator plans have a limit of 1,000 MCP generations per user in a rolling 24 hours. Pro, Scale, and Enterprise plans have no daily cap.
Get started
Add the ElevenLabs MCP today and
start creating
.
Written by
Aneri Amin
Growth
View profile
Aneri leads product and growth for ElevenCreative, empowering creative possibilities across voice, image, video, and ad creative for millions of creators and enterprises worldwide. She previously worked as a Product Manager at Coinbase on new bets, and at Meta on creators. She's an alum of Stanford Graduate School of Business and the University of Chicago.
