---
title: "What Is An SDK? Meaning, Examples, And SDK Vs API Guide"
source: "ElevenLabs Blog"
url: "https://elevenlabs.io/blog/what-is-an-sdk"
scraped: "2026-12-09T06:00:13.019950+00:00"
lastmod: "2026-12-09T01:40:31.386Z"
type: "sitemap"
---

# What Is An SDK? Meaning, Examples, And SDK Vs API Guide

**Source**: [https://elevenlabs.io/blog/what-is-an-sdk](https://elevenlabs.io/blog/what-is-an-sdk)

Blog
Resources
What is an SDK? A practical guide to faster development
Written by
Jack
Limebear
Published
Dec 8, 2026
Last updated
Dec 9, 2026
Listen
Listen to this article
0:00
0:00
0:00
1.0x
Learn more
Get API key
On this page
Introduction
Summary
What is an SDK and what is it used for?
SDK vs API: key differences and when to use each
SDK vs IDE: how these developer tools differ
SDK benefits for building AI-powered applications
Software development kit examples for voice AI
SDK use cases for production AI applications
Get started with ElevenAPI for voice AI integration
Frequently asked questions about SDKs
Building voice features from the ground up is a resource-heavy endeavor. Engineers would need to write repetitive code from scratch, handle network retries, and manage manual authentication workflows. While it’s doable, it’s not efficient and lean teams might find it completely unfeasible.
Software development kits (SDKs) make it easier to build voice features into your workflow by wrapping low-level requests into pre-built, language-specific libraries. Tools like
ElevenAPI
give developers easy access to production-ready voice features without building audio infrastructure from scratch.
This guide explains what an SDK is, how it works, and its core performance advantages for AI applications. You will also explore SDK use cases and voice AI implementation examples across Python, JavaScript, Swift, and other environments.
Build with ElevenAPI today
Get API key
Summary
A software development kit is a collection of instructions, pre-built tools, code snippets, libraries, and documentation that developers use to build applications.
SDKs use wrappers to handle complex API requests, network retries, and authentication behind the scenes to eliminate the tedious and manual steps developers would otherwise take.
The main difference between SDKs and APIs is that developers use application programming interfaces to connect separate tools for simple data exchange, but SDKs provide a foundation for development.
The main difference between SDK and IDE tools is that an IDE serves as the coding workspace, while an SDK provides the building blocks for building a specific platform.
SDKs speed up the development process and reduce the need for custom coding when building or deploying new AI applications.
Common software development kit examples for voice applications include ElevenLabs Python, React, and JavaScript packages created for streaming real-time audio.
What is an SDK and what is it used for?
A software development kit is a bundled collection of tools, libraries, documentation, and code samples that developers use to build custom solutions on top of an existing platform. Instead of writing every line of code on their own, engineering teams install an SDK as a ready-made toolkit and start their building process a few steps ahead.
Developers use SDKs to optimize core building tasks and add features to their software:
Speed up the development process:
According to Speakeasy, internal SDKs can shorten development timelines by
around 50%
because developers focus on customization and shipping instead of boilerplate code.
Access specialized platform capabilities:
Engineers use prebuilt function blocks to connect directly with target platform services and embed special features like voice.
Standardize software development:
SDKs provide platform-specific guidelines and libraries that make it easier for developers to maintain a consistent code structure across applications.
Debug or test applications:
Some SDKs include debugging logs that you can use to catch major errors before release.
Extending a product’s functionality:
Developers might add new capabilities, like voice as an interaction possibility, by calling the SDK, without having to majorly rework the underlying architecture.
ElevenLabs maintains
official SDKs
for Python, JavaScript and TypeScript, Go, Java, and several other languages, plus client SDKs for React, React Native, Kotlin, and Swift.
SDK vs API: key differences and when to use each
SDKs and APIs are closely related, but there are some clear differences. While
application programming interfaces
define the communication protocol between different services, SDKs provide a full, language-specific toolkit built around those APIs. Engineering teams generally choose APIs for lightweight, direct calls between applications. SDKs are better suited for production AI applications because of the automation, connection handling, and data formatting work they do inside native codebases.
The table below breaks down some of the more technical differences between using a standalone API and implementing a full SDK for your build.
Feature
API
SDK
Scope
Endpoints, parameters, and responses
A main library and docs that contain examples of what you can build
Integration effort
You’ll need to write the requests and any retries by yourself
You call specific methods while the library then builds your request. Some layer in authentication to this too
Language dependency
An API call works from any language (as long as it can send HTTP requests or open a connection via WebSocket)
There is one SDK package per programming language
Primary use case
Simply tests or one-off requests or for languages that don’t support an official SDK
Apps that are already in production that you want to build upon
SDK vs IDE: how these developer tools differ
An Integrated Development Environment (IDE) is an application that you code and build within. It acts as an environment that developers can use to program code and debug it in a secure fashion. On the other hand, an SDK is a set of libraries and tools that your code can use to work more effectively with a specific service you want to incorporate.
Although both are commonly used by engineers, you’re most likely to find an SDK working inside an IDE. Incorporating an SDK into the development workspace gives engineering teams access to features like autocomplete, type checking, and inline documentation during the building process, which can help speed up dev cycles.
SDK benefits for building AI-powered applications
Building AI applications directly against raw REST or WebSocket APIs introduces some complex technical challenges. Voice AI requires a delicate balance of audio streaming buffers, state management systems across use turns (with complex logic), and internal infrastructure to manage connections and authenticate tokens.
Implementing an official SDK replaces the need to build out these complex systems from scratch, helping to avoid both the developer frustration and required time needed to bring a functional app to market. This approach provides key performance and operational advantages over custom network code, especially for a challenging domain such as voice AI.
Accelerated time to market
A client SDK manages the
WebRTC
or WebSocket connection for a company, reducing the need for developers to build out custom infrastructure. With ElevenAPI, you can get
started with your first request
in moments, getting you one step closer to a production-ready audio product in a fraction of the time.
You can even just paste the following into your coding agent to begin working with ElevenLabs:
Add ElevenLabs to my project: run `npx -y @elevenlabs/cli@latest onboard init` and follow what it prints.
Official support and seamless model updates
The models that underpin your AI builds will likely shift over time as the providers roll out new models or update existing ones. Building with AI, when done through an SDK, can naturally move through these model iterations without disruption to the services you provide.
Software development kit examples for voice AI
ElevenLabs maintains two groups of SDKs. The core API SDKs cover
Text to Speech
,
Speech to Text
,
Voice Cloning
,
Dubbing
, and the rest of services available through ElevenAPI. The client SDKs are for ElevenAgents, which you can use to build or scale real-time
voice agents
.
Here is a table that breaks down the main SDKs for voice AI.
Language
Package
Install
Used for
Python
elevenlabs
pip install elevenlabs
Core API on the server
JavaScript and TypeScript
@elevenlabs/elevenlabs-js
npm install @elevenlabs/elevenlabs-js
Core API in Node and browsers
JavaScript
@elevenlabs/client
npm install @elevenlabs/client
ElevenAgents in the browser
React
@elevenlabs/react
npm install @elevenlabs/react
ElevenAgents in React apps
React Native
@elevenlabs/react-native
npm install @elevenlabs/react-native @livekit/react-native @livekit/react-native-webrtc livekit-client
ElevenAgents in mobile apps
Kotlin
io.elevenlabs:elevenlabs-android
Gradle dependency
ElevenAgents on Android
Swift
elevenlabs-swift-sdk
Swift Package Manager
ElevenAgents on iOS and macOS
Python SDK for server-side voice agents and audio pipelines
The official Python SDK is the elevenlabs package on PyPI. It covers the core API, including Text to Speech, Speech to Text with
Scribe
, Voice Cloning, Dubbing, and
sound effects
.
Run
pip install elevenlabs
and use it on your server.
JavaScript and React SDK with dual WebSocket and WebRTC support
For ElevenAgents in the browser, use @elevenlabs/client for vanilla JavaScript or @elevenlabs/react for React. For backend work in Node, use @elevenlabs/elevenlabs-js, which covers the core API and can mint the tokens your front end needs.
You choose the transport when you start a session, because the SDK does not pick it for you. Pass connectionType as 'webrtc' or 'websocket' to startSession, as shown below.
WebRTC
is the recommended choice for production web and mobile apps, since it adds echo cancellation,
background noise removal
, and network adaptation.
const
conversation
= useConversation();
await
conversation.startSession({
agentId:
'<your-agent-id>'
,
connectionType:
'webrtc'
,
// or 'websocket'
});
For more information, you can read through the full
React SDK documentation
. Or, for a more in-depth example, browse our blog post on the
React SDK v1.0
.
Swift SDK for native iOS and macOS applications
The
Swift SDK
(elevenlabs-swift-sdk) is built on WebRTC for native Apple apps. It requires iOS 14.0 or later or macOS 11.0 or later, alongside Swift 5.9 or later. You can add it with Swift Package Manager.
As it uses standard Swift Package Manager dependencies, you can also compile it for visionOS targets.
Kotlin and React Native SDKs for Android and cross-platform apps
The
Kotlin SDK
(io.elevenlabs:elevenlabs-android) is for native Android apps on API level 21 and up. The React Native SDK (@elevenlabs/react-native) works with Expo bare workflows and needs the LiveKit packages: npm install @elevenlabs/react-native @livekit/react-native @livekit/react-native-webrtc livekit-client.
SDK use cases for production AI applications
Engineers use two main paths to deploy conversational
AI agents
: a no-code web dashboard or programmatic SDKs and APIs. Most of the time, you’ll find that non-technical teams work better with a visual interface for building and managing standalone agents.
For engineering teams that want more granular control when bringing voice AI into their products, the SDKs are the main tool.
Teams that deploy through SDKs get three things:
Embedded product experience:
Voice runs inside your web product or app.
Programmatic tool execution:
You can register and connect client-side tools that the agent can call (read about
tool calling
) to update your UI or fetch outside data during a live call.
Secure session authorization:
Your server keeps the API key and gives the browser a short-lived credential. For WebRTC, it requests a single-use conversation token. For WebSocket, it requests a signed URL that is valid for 15 minutes.
The SDK path gives developers who want to embed
conversational AI
into production software the tools to do so natively, which eliminates the need to rely on clunky external widgets.
Get started with ElevenAPI for voice AI integration
Integrating lifelike voice AI into your applications is a straightforward process with ElevenAPI. ElevenLabs provides SDKs and an official quickstart guide with step-by-step instructions on how to do everything from creating an account to configuring your development environment.
If your main concern is the SDK packages, you’ll find several across the main programming languages, such as React, Swift, JavaScript, and Python. Copy-ready code samples simplify the development process and get engineers set up to send a first audio request.
Check out the official
ElevenLabs SDK libraries
to choose your package and use the
ElevenAPI quickstart guide
to start building today.
Build with ElevenAPI today
Get API key
Frequently asked questions about SDKs
What is inside an SDK?
A standard software development kit includes:
Code libraries
APIs
Documentation
Code samples
Debugging tools
Testing utilities
Some SDK bundles also include compilers, drivers, or IDE extensions.
What is an example of an SDK?
An example of an SDK is the ElevenLabs Python SDK. To install it, run
pip install elevenlabs
, create a client with your API key, and call methods for Text to Speech, Speech to Text, and Voice cloning.
How are SDKs, docs, and examples kept in sync with an API?
Companies keep these components in sync by adopting machine-readable API specifications, such as OpenAPI or JSON Schema. When API endpoints or models change, automated OpenAPI-driven code generators create updated SDK libraries, API reference documentation, and code snippets. This automated specification-first workflow keeps SDK releases aligned with backend API updates.
When does an API need an SDK?
An API needs an SDK when the app calls for complex features like real-time streaming, request signing, and rate limiting across multiple programming languages. SDKs simplify multi-language support by providing prebuilt, language-native functions and type definitions generated automatically from one API specification.
What is the difference between API integration and SDK integration?
API integration requires developers to manually handle tasks like:
Writing HTTP requests
Managing network headers
Parsing JSON payloads
Handling raw status codes
SDK integration simplifies these complex tasks by wrapping them in familiar code functions for a preferred language. While direct API calls give full control without the need for extra libraries, using an SDK speeds up development time and removes some of the tasks teams would otherwise do manually.
Should you use an SDK or an HTTP API?
Use an SDK to speed up development with built-in type safety and real-time streaming support. Direct HTTP APIs work better when:
No official SDK supports the preferred language.
Teams prioritize minimizing third-party packages.
Engineers need precise control over raw network headers and requests.
Written by
Jack Limebear
Growth Marketing
View profile
Jack Limebear is on the Growth team, acting as a content writer and strategist across the blog and insights pages. Before ElevenLabs, he spent over a decade leading content strategy for organizations ranging from fast-growing SaaS startups to Fortune 500 companies. He holds a Master's degree in English Literature from the University of Cambridge.
