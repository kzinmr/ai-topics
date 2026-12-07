---
title: "Introducing Audio Effects"
source: "ElevenLabs Blog"
url: "https://elevenlabs.io/blog/introducing-audio-effects"
scraped: "2026-12-07T06:00:04.146917+00:00"
lastmod: "2026-12-07T02:07:39.439Z"
type: "sitemap"
---

# Introducing Audio Effects

**Source**: [https://elevenlabs.io/blog/introducing-audio-effects](https://elevenlabs.io/blog/introducing-audio-effects)

Blog
Product
Introducing Audio Effects in ElevenCreative
Written by
Daniel
Wei
Published
Dec 7, 2026
Listen
Listen to this article
0:00
0:00
0:00
1.0x
A voice is only as believable as the world around it. The crackle of a cockpit radio, the hiss of a bad phone line, the hush of a studio. Your listeners hear the space before they hear the words.
Until now, getting that realism meant generating clean speech, then taking it into a separate audio editor to add reverb, EQ, background noise and stereo placement one clip at a time.
Audio Effects puts that whole step inside ElevenCreative. Choose where the voice is, what it's coming through and what's happening around it, then generate. You don't need a DAW, plugins or any mixing knowledge.
What Audio Effects does
Experiment with five different controls to design the sound of the voice you're creating:
Filter:
what the voice is coming through, such as a phone call, walkie-talkie, old radio, PA system or laptop mic.
Noise:
what's happening around the speaker, such as keyboard clatter, café chatter, crowds, traffic or rain.
Space:
the room the voice is in, anywhere from a tight closet to a concert hall or cathedral.
Distance:
how far the speaker is from the mic, from an intimate close-up to a voice calling from across the room.
Panning:
where the voice sits from left to right in the stereo field (API).
You can layer them in a single generation. For example, a voice can come through a phone filter, from a busy street, or at a distance.
What you can achieve with audio effects
Realism without audio engineering.
What used to be a mixing job now takes a few clicks.
Faster from idea to final asset.
You skip the export and re-import round trips. Generate with the environment already applied, then iterate.
Consistency at scale.
Apply the same treatment to every line, so a whole game, ad series or course sounds cohesive.
One feature across the platform.
It works in Text to Speech, Agents, Flows and the API, so you can prototype in the UI and ship the same sound in your product.
What it means for creative and marketing teams
Film, animation and video.
Put characters in the room they're actually in, such as an echoing garage, a cramped car or a crackling intercom. Use Distance for off-screen voices and Noise to fill out the scene.
Try it:
A detective's voicemail through a phone filter, with distant city traffic underneath.
Games and interactive media.
Generate radio chatter, comms channels, loudspeakers and in-world recordings directly. Use Panning to place characters around the player.
Try it:
A mission briefing over crackling comms, then the same character in person in a large hangar.
Advertising and trailers.
Create a sense of place in seconds. Put your announcer in a stadium, give a testimonial the feel of a real phone call, or make a retro spot without hunting for period audio.
Try it:
A sports-style announcer line with stadium reverb and crowd noise.
Podcasts and audio storytelling.
Set scenes with ambience, put callers on the line and give flashbacks a filtered, distant quality, all from text.
Try it:
A narrator interrupted by a caller on a phone line, with rain in the background.
Training and simulations.
Recreate customer service calls, emergency dispatch or scam calls, so learners hear exactly what they'll face in real life.
Try it:
A suspicious "bank" call for security awareness training, with phone filtering and office noise.
Conversational AI agents.
Match your agent's voice to its setting, such as a natural phone-line sound or a distinct branded identity. Effects run in real time without slowing the conversation.
Developers.
Apply effects programmatically on every TTS request. You can let users pick environments or generate consistent in-game audio at scale without a post-processing pipeline.
Works on any audio inside Flows
In Flows, you can apply Audio Effects to
any audio
, including music, sound effects, voiceovers and uploaded clips. Chain it with TTS, Sound Effects and video generation to build complete scenes on one canvas.
How to use it
Text to Speech:
Write your line, choose a voice, open the settings sidebar, set your effects and generate.
Agents:
Add Audio Effects in your agent's voice configuration.
Flows:
Add Audio Effects to any audio node.
API:
Pass the audio_effects parameter. See the
API reference
for options, including Panning.
Tips for great results
Start with Filter.
It changes the character of a line the most.
Keep Noise subtle.
Ambience should support the voice, not compete with it.
Match Space and Distance.
A distant voice in a tiny room can sound off.
Write for the setting.
Radio lines work best short and clipped.
With Eleven v4 and Audio Effects, you can create a voice and the world it lives in from a single line of text. The people and places don't exist, but your audience will believe they do.
Audio Effects is available now in ElevenCreative Text to Speech, Agents, Flows and the API.
Written by
Daniel Wei
Engineering
View profile
Daniel Wei is on the Engineering team at ElevenLabs, based in New York. Before ElevenLabs, he was a founding engineer at Shmood and studied Computer Science at Cornell University.
