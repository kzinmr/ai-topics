---
title: "ElevenLabs SDKs For Rust, Go, Java, C#, Ruby, And PHP"
source: "ElevenLabs Blog"
url: "https://elevenlabs.io/blog/sdks-rust-go-java-csharp-ruby-php"
scraped: "2026-12-12T06:00:42.058714+00:00"
lastmod: "2026-12-11T18:40:28.185Z"
type: "sitemap"
---

# ElevenLabs SDKs For Rust, Go, Java, C#, Ruby, And PHP

**Source**: [https://elevenlabs.io/blog/sdks-rust-go-java-csharp-ruby-php](https://elevenlabs.io/blog/sdks-rust-go-java-csharp-ruby-php)

Blog
Product
Build with ElevenLabs in Rust, Go, Java, C#, Ruby, and PHP
Written by
Tadas
Petra
Published
Dec 11, 2026
Listen
Listen to this article
0:00
0:00
0:00
1.0x
Read the docs
On this page
Introduction
One source of truth
What the SDKs handle for you
When the API is ahead of your SDK
Get started
Until now, the ElevenLabs API had official SDKs for two languages, Python and TypeScript. For any other language, you made requests against the API directly or leaned on a community library.
Today we're announcing official SDKs for Rust, Go, Java, C#, Ruby, and PHP. All six are available for everyone to use.
One source of truth
All eight SDKs are generated from one OpenAPI specification. That's why the six new ones cover the full REST API, with typed requests and responses.
It's also how they keep up. When the API gains a feature, the OpenAPI spec automatically updates and we regenerate the SDKs to match.
What the SDKs handle for you
The new SDKs also handle the plumbing around each call. Audio streams as it's generated, so playback can start before the file is finished, and the WebSocket APIs are built in for real-time work.
If a request fails with a retriable error, the SDK retries it. If it hangs, the SDK times it out. For instance, if you get a 429 or a 5xx, it will retry up to three times.
Agents and agent tools can live in code too
, which keeps them in your repository, next to everything else you review. A Flows generation runs asynchronously, so the SDK can wait for it and your script needs no polling loop.
When the API is ahead of your SDK
New API fields, especially in beta features, may not have a typed parameter in your SDK version yet. You don't have to wait for a release: pass the field as an additional body parameter in the request options. In Rust, on a Text to Speech call you already make, it looks like this:
let
options = RequestOptions::new().additional_body_param(
"new_field"
,
"value"
);
let
audio = client
    .
text_to_speech
.convert(
"JBFqnCBsd6RMkjVDRZzb"
, &request, Some(options))
    .
await
?;
The SDK sends it as given, without validating it, so use the field's name from the
API reference
. Once your SDK version has the typed parameter, switch to that. The option goes by a different name in most languages, and
Libraries & SDKs
lists them all.
Get started
You can send your agent the following prompt:
Add ElevenLabs to my project: run
`
npx -y @elevenlabs/cli@latest onboard init
`
and follow what it prints.
Or you can install it manually with the following steps:
Install the SDK for your language. For Java, add the
io.elevenlabs:elevenlabs-java
artifact from Maven Central. The other languages take one command:
cargo
add elevenlabs-rust-sdk
go
get github.com/elevenlabs/elevenlabs-go
dotnet
add package ElevenLabs.Net
gem
install elevenlabs-ruby-sdk
composer
require elevenlabs/elevenlabs-php
Set
ELEVENLABS_API_KEY
in your environment.
Make your first request. The
developer quickstart
has one in all eight languages.
Written by
Tadas Petra
View profile
Tadas is a Developer Relations Engineer helping developers build with ElevenLabs product suite. Before he was a founder of a developer education platform, a Lead Developer Advocate at Agora, an instructor at Zero To Mastery, and built an audience on YouTube teaching developers.
