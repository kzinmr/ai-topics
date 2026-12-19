---
title: Siri AI
created: 2026-06-10
updated: 2026-12-19
type: concept
tags: [apple, on-device, model, multimodal, privacy, voice-ai, platform, edge-ai]
sources:
  - raw/articles/apple.com--newsroom-2026-06-apple-introduces-siri-ai-a-profoundly-more---6ef8c2d4.md
  - raw/articles/apple.com--newsroom-2026-06-due-to-dma-siri-ai-delayed-in-eu-for-ios-27--dec9fef2.md
  - raw/articles/linkedin.com--posts-thomas-regnier-24a05810b-what-is-the-true-story-behind--19130e43.md
  - raw/articles/apple.com--newsroom-2026-12-apple-expands-siri-ai-to-be-even-more-helpf--9107fa53.md
  - raw/articles/sixcolors.com--post-2026-12-apple-releases-27-3-updates-with-a-new-health-a--e40a8e2c.md
  - raw/articles/daringfireball.net--linked-2026-12-14-siri-ai-273-updates--08046a75.md
  - raw/articles/apple.com--newsroom-2026-11-apple-partnerships-expand-access-to-news-co--467d18b5.md
---

# Siri AI

Siri AI is Apple's completely reimagined voice assistant, announced June 8, 2026, powered by the next generation of [[concepts/apple|Apple Intelligence]]. It represents a ground-up rebuild of Siri with personal context understanding, broad world knowledge, onscreen awareness, and multimodal capabilities — all designed with Apple's privacy-first architecture.

## Key Features

### Personal Context Understanding
Siri AI can draw on a user's personal data across messages, emails, photos, and more to find relevant information in the moment. Examples include:
- Finding a restaurant recommendation a friend messaged about
- Surfacing a hotel confirmation number from an old email
- Pulling up photos from a recent trip with friends and family
- Third-party app context via Spotlight integration

### Broad World Knowledge
Siri AI can retrieve up-to-date information from the web on virtually any topic and generate helpful answers, such as solar eclipse dates or concert schedules. Responses can be extended into rich conversations with follow-up questions.

### Onscreen Awareness
Siri AI can answer questions related to content currently on the user's screen. For example, if a user receives a text about a potluck, they can brainstorm with Siri on what to bring and add a recipe directly to Notes.

### Visual Intelligence
Multimodal image understanding capabilities expanded across the Apple ecosystem:
- **iPhone**: Integrated into the Camera app with a dedicated Siri mode — tap the shutter to get information about what's in view, including actions like splitting a bill via Apple Cash or getting nutritional insights
- **iPad**: Integrated into the screenshot experience for visual search and questions
- **Mac**: Accessible via keyboard shortcut — select on-screen content and type directly to Siri
- **Apple Vision Pro**: Ask Siri about objects by looking at them, from app window content to physical objects

### Writing Tools
Integrated writing assistance available virtually anywhere users type:
- Generate drafts from scratch by describing what's needed
- Refine existing text by describing desired changes
- Personalized tone matching (e.g., short bullet points for a manager if that's the usual style)
- Automatic proofreading across the system, including most third-party apps

### Dedicated Siri App
A new standalone app for revisiting and continuing conversations:
- iCloud-synced conversation history across all Apple devices
- Start on Mac, continue on iPhone, iPad, Apple Watch, or Apple Vision Pro

## Architecture

Siri AI is built on a new architecture combining on-device and cloud processing:

| Component | Description |
|-----------|-------------|
| **Apple Foundation Models** | Next-generation models running both on device and on servers |
| **Private Cloud Compute** | Server-side processing that keeps personal data private — not stored or accessible to Apple |
| **System Orchestrator** | Coordinates capabilities across the operating system |
| **Spotlight Index** | On-device index enabling personal context understanding |
| **App Toolbox** | On-device toolkit for systemwide app actions |

The on-device model is Apple's most advanced ever, powering improved dictation accuracy (automatic capitalization, punctuation, formatting) and more expressive voices with customizable pace and expressiveness.

## Privacy Model

Apple's privacy architecture is central to Siri AI:
- **Private Cloud Compute** handles sensitive requests on servers without storing or exposing personal data to Apple or any third party
- **On-device processing** via Spotlight index and App Toolbox keeps user data under local control
- **Independent verification**: Outside experts can audit the privacy guarantees at any time
- Apple maintains Siri as "the world's most private digital assistant"

## Invocation Methods

Siri AI is accessible across the entire Apple ecosystem:
- **iPhone**: "Hey Siri", side button, or swipe down from Dynamic Island
- **iPad/Mac**: Integrated into Spotlight search; control-click context menus for images, files, or text
- **Apple Vision Pro**: Spatial 3D visualization; invoke by looking at it and speaking
- **Apple Watch**: Wrist conversation or Smart Stack suggestions to continue recent chats
- **CarPlay & AirPods**: On-the-go voice access

## Availability

- **Developer testing**: Starting June 8, 2026 via Apple Developer Program at developer.apple.com
- **Public beta**: Later in 2026, initially for English-language devices
- **Supported platforms**: iOS 27, iPadOS 27, macOS 27, visionOS 27, watchOS 27 (future beta)

### Supported Devices
- iPhone 16 or later, iPhone 15 Pro / Pro Max
- iPad mini (A17 Pro), iPad with M1 or later
- MacBook Neo (A18 Pro), Mac with M1 or later
- Apple Vision Pro, Apple Watch Series 9+, Ultra 2+, SE 3 (paired with compatible iPhone)

### Regional Limitations
- **EU**: Available on Mac and Apple Vision Pro; not initially available on iOS, iPadOS, or watchOS
- **China**: Not available while Apple works through regulatory requirements

## EU Regulatory Dispute: DMA and Siri AI Delay (June 2026)

On June 11, 2026, Apple officially announced that Siri AI would be delayed in the European Union for iOS 27 and iPadOS 27, citing the Digital Markets Act (DMA). This represents a significant escalation in the conflict between Apple's privacy-first AI architecture and EU digital market regulation.

### Background

Apple proposed a solution called **Trusted System Agent (TSA)** — an intermediary that would allow third-party virtual assistants to safely access the same features and capabilities as Siri AI on EU devices. Apple also proposed gradual rollout of this solution over an 18-month period. The European Commission rejected both proposals.

### EU Regulators' Demands

According to Apple's public statement, EU regulators require that once Siri AI is made available in the EU:
- All AI systems must be given "nearly unlimited access" to a user's device
- AI systems must be able to act on that access autonomously "without a user's ongoing visibility and control"
- This includes the ability to read and send messages, make purchases, access files, and execute actions across any app

### Apple's Position

Apple argues that the DMA's extreme interpretation creates unacceptable security risks. Craig Federighi (Apple SVP of Software Engineering): "We're deeply disappointed that our EU users won't have Siri AI on iPhone or iPad... EU regulators did not accept any of Apple's proposed solutions to bring Siri AI to the EU while safely supporting other virtual assistants." Apple security researchers note that AI systems can be hijacked to steal personal data (passwords, photos) and permanently alter files without user consent.

### Impact

- **iOS 27 / iPadOS 27**: Siri AI completely unavailable at launch
- **macOS 27 / visionOS 27**: Siri AI available (not affected by the dispute)
- **watchOS 27**: Unavailable (requires paired iPhone with Siri AI)
- **EU Developers**: Cannot test Siri AI features on iOS/iPadOS/watchOS
- No timeline exists for resolution; Apple states regulators' "refusal to engage constructively" prevents progress

### EU Commission's Position

On June 12, 2026, **Thomas Regnier**, the European Commission's digital policy lead, publicly refuted Apple's account of the Siri AI dispute in a LinkedIn statement. Regnier's key assertions:

- **"Absolutely nothing in the DMA prohibits Apple from rolling out new features in the EU."** The Commission's position is that the DMA does not block Siri AI deployment — Apple's decision to delay was unilateral.
- **Apple requested a full 18-month exemption** from DMA interoperability obligations rather than offering a compliant solution. Regnier stated: "Instead of offering a compliant solution, Apple asked to be exempted from its interoperability obligations under the DMA — and this for 18 months."
- **The exemption was legally impossible**: "That's not an option. EU rules are non-negotiable."
- **The consequence of exemption would be market closure**: "It would mean that no AI agent other than 'Siri AI' could be chosen by EU consumers."
- **The DMA explicitly preserves consumer choice**: "Those who want to keep using Apple products in their current form can of course do it. But for those who want to use another AI agent, the DMA will give them the possibility to do so."

This statement directly contradicts Apple's official framing that EU regulators demanded "nearly unlimited access" to devices. The Commission argues that the DMA's interoperability obligations are standard for gatekeeper platforms and that Apple chose delay over compliance.

Source: [[raw/articles/linkedin.com--posts-thomas-regnier-24a05810b-what-is-the-true-story-behind--19130e43.md]]

### DMA × AI Significance

This case represents the first major test of how the EU DMA interacts with AI platform capabilities. Unlike the EU AI Act (which governs high-risk AI systems directly), the DMA's provisions on gatekeeper platform obligations are being interpreted by the European Commission to require AI systems to have unrestricted device access as a competition remedy. This creates a direct conflict with Apple's privacy and security architecture.

Source: [[raw/articles/apple.com--newsroom-2026-06-due-to-dma-siri-ai-delayed-in-eu-for-ios-27--dec9fef2.md]]

## 27.3 expansion and the Siri Recap / Live Rewind withdrawal (Dec 14, 2026)

Apple shipped the **27.3** updates for iOS/iPadOS/macOS/watchOS/visionOS/tvOS/HomePod on 14 December 2026. For Siri AI it is a capability-and-reach release rather than an architecture change — plus one notable retreat.

### Cross-app task execution
Siri AI now handles multi-object mutations across Calendar, Messages, Mail, Safari, Photos, Notes, Maps, Weather and Health, e.g. *"organize all my photos from Mexico into a new album titled Girls Trip"* / *"move all of the emails from my son's school from the past two weeks into the Family folder."* In Safari it can move, sort and close tabs and manage history by voice, and answer from **the entire page content including off-screen text** (packing list → Notes; gluten-free items on a menu without scrolling). Health queries are explicitly carved out as a **recognized-query class processed on-device or via Private Cloud Compute, "not stored or made accessible to anyone, not even Apple"** — with a separate per-domain permission grant (see the failure mode documented in [[concepts/computer-use#Siri AI × Computer Use]]).

### Reach expansion
- **Four new languages** across iPhone/iPad/Mac/Watch/Vision Pro: Chinese (Traditional), Norwegian, Turkish, Vietnamese (joining English, French, Japanese, Korean, Portuguese, Spanish).
- **Apple TV 4K** gains Siri AI in French, Japanese, Korean, Portuguese, Spanish; **HomePod mini 2** gains Siri AI, using a connected iPhone for personal context and world knowledge.
- **iPad Camera app** gains Siri mode; **Visual Intelligence with Apple Pencil** (circle anything on screen).
- Still **beta**, and still unavailable in the EU on iOS/iPadOS/watchOS/tvOS and HomePod mini 2 (macOS and visionOS only) — the June 2026 DMA dispute above is unresolved as of 27.3, with Apple saying it is "working constructively with the EU in an attempt to find a path forward."
- **Server-side features are now explicitly rate-limited**: "Certain Apple Intelligence features that rely on server-side models are subject to daily usage limits, including but not limited to Siri AI, intelligent photo editing tools, Image Playground, and **AFM 3 Cloud models in Shortcuts**," with expanded access sold through **select iCloud+ plans**. This is the first Apple statement in this release line putting a meter on the server-side model tier — relevant to the [[concepts/apple-foundation-models]] economics and the OpenAI/Apple relationship in [[events/openai-apple-conflict-2026]].

### Siri Recap and Live Rewind: withheld after backlash
The two **audio-intelligence** features announced in September 2026 — treating 2026-model Apple Watches as always-on microphones — **did not ship**, remaining in developer and public betas. Live Rewind: double-click the Digital Crown for an instant transcript of the preceding 10 seconds. Siri Recap: with opt-in on, the Watch captures surrounding conversations and generates summaries in the Siri app on iPhone. Six Colors reports Apple is withholding them on the basis of feedback from users and "the community", and that they received immediate criticism when introduced.

This is the most significant item in the release for assistant-policy purposes: **an Apple Intelligence flagship was pulled pre-ship on consent backlash rather than on technical grounds**, and it targets precisely the ambient-capture pattern that the wiki's screen/agent-capture privacy work treats as the hard case ([[concepts/os-agent-screen-capture-privacy]], [[concepts/security-and-governance/os-agent-capture-privacy]]). Whether they return in 27.4 or are dropped is the open question.

### Adjacent (non-Siri)
Redesigned Health app with an Insights tab, a Longevity tab and a **"Health Age"** metric (which Six Colors' Jason Snell attacks as "phony-baloney nonsense… an almost tabloid-like approach to health"); Safari vertical tabs and Adaptive Dark Mode; iPhone Duo Face Unlock on the outer camera plus Close-to-Lock; StandBy for all supported iPhones; Fitness+ Gym Strength (four-week progressive plans, plus a GLP-1 user program); video podcasts in the Apple TV app.

Sources: raw/articles/apple.com--newsroom-2026-12-apple-expands-siri-ai-to-be-even-more-helpf--9107fa53.md · raw/articles/sixcolors.com--post-2026-12-apple-releases-27-3-updates-with-a-new-health-a--e40a8e2c.md · raw/articles/daringfireball.net--linked-2026-12-14-siri-ai-273-updates--08046a75.md

## News-publisher partnerships (November 2026)

Apple announced **commercial partnerships with a broad range of news publishers** to deliver news content within Siri AI responses — past and real-time reporting is integrated into Siri AI's "broad world knowledge" answers, with each response surfacing **links to the referenced sources that tap through to the publisher's own platform**. Framed by Apple as continuing "its long-standing support of the journalism industry."

Participating publishers at launch: **Associated Press, The Atlantic, Australian Broadcasting Corporation, Axios, BBC, The Chosun Daily, CNN, Condé Nast, The Globe and Mail, The Guardian, Hearst, Los Angeles Times, Newsmax, People Inc., Postmedia, RNZ, Sports Illustrated, Telegraph, Toronto Star, The Washington Post, USA TODAY Co.** (incl. USA TODAY and local titles like The Arizona Republic, The Detroit News, The Indianapolis Star, The Tennessean), with more to come — including regional publishers as Siri AI rolls out globally.

**Why it matters:** This is the licensing-attribution bargain that distinguishes Apple's approach from pure-rag retrieval assistants — it makes Siri AI a *referral* surface (traffic back to publishers) rather than a zero-click answer engine, a central AI-search-visibility / publisher-licensing issue. See also [[concepts/ai-search-visibility]] and [[concepts/google-ai-overviews-liability]] for the contrast with licensing-free AI answer surfaces.

Source: `raw/articles/apple.com--newsroom-2026-11-apple-partnerships-expand-access-to-news-co--467d18b5.md`

## Related

- [[concepts/apple-gemini-ai-architecture]] — Apple's broader AI architecture strategy with Google Gemini integration
- [[concepts/apple]] — Apple company profile
- [[concepts/apple-intelligence]] — The underlying Apple Intelligence platform
