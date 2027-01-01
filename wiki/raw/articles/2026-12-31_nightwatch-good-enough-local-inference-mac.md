---
title: "“Good Enough” Local Inference on Mac"
url: "https://wwws.nightwatchcybersecurity.com/2026-12-31/good-enough-local-inference-on-mac/"
fetched_at: "2027-01-01"
source: "Nightwatch Cybersecurity"
---

# “Good Enough” Local Inference on Mac

_Published: 2026-12-31T13:59:34+00:00_

_(See [also our Feb 2026 post](https://wwws.nightwatchcybersecurity.com/2026/02/10/is-local-hardware-is-all-you-need/) on this topic)_

### TLDR

Due to recent improvements in model and runtimes, using [Splash desktop](https://github.com/incoai/splash/releases) on consumer Mac hardware (M4 CPU, 24 GB RAM) with Qwen 3.6 and [the Pi harness](https://pi.dev/cli) gets “good enough” local inference (70-80 tokens/second) to supplement, but not replace a subscription with one of the frontier labs. Be on the lookout for more improvements in the local inference space.

### Introduction

In 2026, being a technology consultancy is becoming impossible without the use of GenAI models. Recently, there has been an explosion in research and projects around new model architectures and new inference engines. Tricks to avoid loading the entire model intro memory, streaming to and from SSD, different approaches to caching, draft models and quantization have all led to inference being usable locally.

In this post, we will discuss one of our recent lab setups that successfully enabled local inference at a rate that is usable for AI-assisted coding – not agentic swarms or software factories, but having a model that is able to implement functions, do simple refactoring and other smaller software engineering tasks.

Our requirement was to use recent, off the shelf consumer hardware and software that was simple to install and use, and getting performance that was usable enough for one user in one session.

### Hardware

We tested on the following hardware:

*   Mac Mini (2024) with M4 CPU and 24 GB of RAM
*   MacBook Air (2025) with M4 CPU and 16 GB of RAM

### Software

There are a lot of engines out there for Mac inference but we wanted something that was open-source, had a GUI, easy to setup and use, and had some traction behind it. For the coding harness, we wanted something that was minimal but usable. We did experiment with multiple alternatives but in the end the following worked best:

*   [Splash](https://github.com/incoai/splash) from Inco (open source, optimized for Qwen models)
*   [Pi harness](https://pi.dev/) (from the creator of Flask, open source)

### Model

There are multiple models available but we ended up with [Qwen3.6-35B-A3B at Q2 quantization](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF) because of the balance of “being good enough” for our work, fast enough and lower load on the system. We did test other models available for Splash but they were either too slow or too big.

### Splash Setup Process

While there is a CLI available, we downloaded the DMG file from the [GitHub](https://github.com/incoai/splash/releases) releases page on some machines the dragged it into the Applications folder, and used Homebrew on others. Once the GUI ran, it gave us a small choice of models, we clicked to download the Qwen3.6-35B-A3B and once it was ready just clicked start.

There is a dropdown that allows integration with common coding agents (which we used for Pi) and an integrated terminal. Once nice thing was that once we ran Pi out of Splash, starting it anywhere else on the same system in a terminal automatically connected to the model. Here is a screenshot of additional models and the drop-down for the agents:


Once the model is loaded there is also a chat window built-in to the GUI let us talk to the model. Here is a screenshot:


### Performance

For our 24 GB desktops, we saw average throughput of 70-80 tokens/second with 13-15 GBs of system memory being used. Disk writes averaged about 10-20 GBs per day (we are exploring external SSDs). The machines still felt reasonably usable as long as only 1 or 2 sessions were running. Here is an screenshot of performance metrics:


For the Mac Book Air, we saw an average throughput of 25 tokens/second with around 8 GBs of system memory used, lower context window and the machines felt a little slugish. But considering that this is the Air which is a lower performance model, this was still usable enough in a pinch like on an airplane. Here is an screenshot of performance metrics:


Energy usage was lower than other applications but we are still figuring out those numbers. The machines did not feel any hotter than normal nor was any extra fan activity observed.

### Bottom Line

For an average user, this setup is probably the simplest way to get local inference going to where frontier models were roughly 6-9 months ago. We are not throwing out our subscriptions but this presents a very usable alternative covering some of our lab work.

* * *

## Appendix – LM Studio Setup

We are also big fans of LM Studio (even though its not completely open source), and [they have recently bundled Splash](https://lmstudio.ai/blog/splash-engine) as one of the supported engines. We duplicated our Splash setup with LM Studio but it was more complicated to setup.

### Picking the right application

LM Studio ships two separate GUI applications – Bionic and LM Studio Classic. [The official blog post](https://lmstudio.ai/blog/splash-engine) refers to Bionic as the place where Splash can be used but we couldn’t get it to work there. We used LM Studio Classic instead.

### Setup and runtime

In LM Studio, click on the little gear icon on the bottom right to get to the setting, then select “Runtime” and make sure the Splash (Metal) runtime is installed:


### Model installation and setup

Splash uses the main model and a draft model for speculative encoding. So once the runtime is installed, go to the “Model Search” box and download the two models:

*   Main model: type in “[unsloth/Qwen3.6-35B-A3B-MTP-GGUF](https://huggingface.co/unsloth/Qwen3.6-35B-A3B-MTP-GGUF)” and choose the “Q2_K_XL” quantization option from the Downloads option.
*   Draft model: type in “[incoai/Qwen3.6-35B-A3B-DFlash2](https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2)” – there is only one option for download.

Once the models are downloaded, you need to the “Library” tab, select the main model and click the little gear icon on the right to expose model options. The key setting (which took a while to figure out) is to get to the “Load” tab, and change “Engine override”to Splash as the engine and select the draft model in the decoding box as indicated. See screenshot below:


Once that is done, you switch to the chat tab and load the model – you will see a speculative decoding section. Once the model loads you can chat with it or use any coding harness via the built-in server.

Performance was comparable to the Splash desktop up, however there was a noticeable lack of configuration options – LM Studio exposes very few options vs. the Splash desktop app.
