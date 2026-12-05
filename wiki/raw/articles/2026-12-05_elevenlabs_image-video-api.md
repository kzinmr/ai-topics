---
title: "Run Full Content Pipelines With The Image And Video API"
source: "ElevenLabs Blog"
url: "https://elevenlabs.io/blog/image-video-api"
scraped: "2026-12-05T06:00:25.985904+00:00"
lastmod: "2026-12-04T14:49:02.790Z"
type: "sitemap"
---

# Run Full Content Pipelines With The Image And Video API

**Source**: [https://elevenlabs.io/blog/image-video-api](https://elevenlabs.io/blog/image-video-api)

Blog
Product
Get more from the image and video API by running full content pipelines
Written by
Renee
Zhang
Published
Dec 4, 2026
Listen
Listen to this article
0:00
0:00
0:00
1.0x
On this page
Introduction
Finished assets from one API call
Build visually, run in code
Audio built into every pipeline
Edit the final video on the canvas
New models, fast
Start building today
A finished video takes more than one generation. A product launch clip needs shots, a voiceover, music, sound effects, and lip sync, all edited together. Stitching separate providers together in code means more integrations to build and more failure points to maintain.
The
image and video API
runs complete creative pipelines built in ElevenCreative Flows. One API call chains image, video, voice, music, sound effects, and lip sync, and returns a finished asset. Developers can design the pipeline visually, then trigger it from their own app with new inputs every time.
Finished assets from one API call
Start with a Flow that does the whole job. For example, it might turn a product image into a video clip, write a voiceover with Text to Speech, add music, and lip sync a presenter. Call that Flow through the API with a new product image and script, and it returns the finished video.
A marketing team can build the template once, and an engineering team can run it for every new SKU. Webhooks let your app know when each result is ready.
Build visually, run in code
Pipelines are built on the Flows canvas, where each step is a node. Connect them by hand, or describe what you need and let the Flows Agent build the pipeline for you. Once a Flow works on the canvas, it's ready to run through the API.
Results can also come back to the canvas. Open any output in Flows to keep editing, try another take, or extend the pipeline with new steps.
Audio built into every pipeline
ElevenLabs voices, music, and sound effects live in the same pipeline as the visuals, so there's no need to connect separate audio providers. The Voice Design node creates a new voice from a text prompt or an image of a character. That voice then narrates every script in the Flow, so a character sounds the same on every run.
Edit the final video on the canvas
Studio's video editor now runs inside Flows as the Studio node. Connect video, image, audio, and text nodes to it, and they land on a full multitrack timeline. The Flows Agent can also assemble the timeline from a description of the video you want.
New models, fast
New image and video models land in Flows soon after their release. Recent additions include Seedance 2.5 4K, Kling 4, GPT Image 2.6, and FLUX 3 Max.
Advanced Topaz upscaling controls let teams tune resolution and detail before export. Preferences set default models, aspect ratios, and resolutions once, and those defaults sync across collaborators and the Flows Agent.
Available via API or MCP
The image and video models also work through the
ElevenLabs MCP
. Use the same models and every node available in Flows from Claude, ChatGPT, or Cursor, with
one OAuth install and no API keys to manage
.
Start building today
Follow the
image and video API guide
to run your first Flow from your app. The image and video API is available on Pro plans and above.
Docs quickstart
|
Templates API reference
|
Contact sales
Written by
Renee Zhang
Product Marketing
View profile
Renee leads Product Marketing for ElevenCreative, bringing the company’s AI audio and video tools to marketers, creators, studios, and brands. Before ElevenLabs, she was Head of Marketing at Chronicle where she led the 0→1 growth to millions of users. She holds a dual degree from University of New South Wales and is based in New York City.
