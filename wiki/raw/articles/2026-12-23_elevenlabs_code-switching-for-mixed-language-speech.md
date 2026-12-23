---
title: "Code-Switching In Speech To Text: How To Transcribe It"
source: "ElevenLabs Blog"
url: "https://elevenlabs.io/blog/code-switching-for-mixed-language-speech"
scraped: "2026-12-23T06:01:00.413982+00:00"
lastmod: "2026-12-22T17:19:19.143Z"
type: "sitemap"
---

# Code-Switching In Speech To Text: How To Transcribe It

**Source**: [https://elevenlabs.io/blog/code-switching-for-mixed-language-speech](https://elevenlabs.io/blog/code-switching-for-mixed-language-speech)

Blog
Resources
What is code-switching? Transcribing mixed-language speech
Written by
Jack
Limebear
Published
Dec 22, 2026
Listen
Listen to this article
0:00
0:00
0:00
1.0x
Get API key
Learn more
On this page
Introduction
Summary
What is code-switching in transcription?
Code-switching examples in everyday conversation
Types of code-switching
Why code-switching is hard for speech recognition
How Scribe transcribes code-switching
Get accurate multilingual transcripts with ElevenAPI
Frequently asked questions about code-switching
In linguistics, code-switching describes the process where speakers shift between two or more languages or dialects during a single conversation. One study found that
more than 74 percent
of surveyed multilingual individuals do this regularly in daily interactions.
For many, this is a natural way of speaking that is ingrained in cultural or personal habits. However, traditional audio recognition models often struggle to transcribe these speech patterns. These errors lead to inaccurate transcripts and push speakers to communicate in ways that do not feel natural to them.
Product and engineering teams must deploy applications that can handle these fluid speech patterns across live and recorded conversations. Capturing them accurately requires
multilingual transcription
that preserves the words speakers use in their native script.
Start transcribing today with ElevenAPI
Get API key
Summary
Code-switching is when speakers routinely change between languages within a single conversation, which also leads to changes in intonation and accent.
Language switching occurs between complete sentences, mid-sentence, or as short conversational tag phrases.
Scribe
automatically detects more than 90 languages spoken within recorded audio files and transcribes each section in its original script without manual translation.
Developers pass secondary language codes through batch API requests to guide language detection and increase accuracy on mixed-language audio files.
Product and engineering teams implement
speech to text
APIs so that agents accurately transcribe multi-language audio across live and recorded workflows.
Speech recognition systems require specialized language handling to process speakers who switch languages mid-sentence without misinterpreting short phrases.
Automated multilingual transcription captures code-switching by identifying language changes during a conversation and then rendering each language in its native script.
What is code-switching in transcription?
Code-switching in transcription describes the process of converting audio to text when speakers alternate between languages or dialects. Automated
speech to text
systems process these language shifts by capturing each spoken word in its original script instead of forcing a translation.
The code-switching speech pattern occurs naturally across bilingual communities worldwide where individuals navigate multiple languages or dialects on a daily basis.
Code-switching examples in everyday conversation
Real-world examples illustrate these differences so that product and engineering teams can better configure AI systems for optimal performance.
Linguistic variety
Description
Example
Spanglish
Speakers blend Spanish and English across words and sentences, combining vocabulary and syntax from both languages.
Soy de México, pero ya llevo like 5 years here o por ahí
(I’m from Mexico, but I've been here for like 5 years, or about that)
Hinglish
Some multilingual speakers in India combine Hindi and English and alternate between both languages, sometimes mid-sentence.
Aaj ki
meeting
mein
key performance indicators discuss
करेंगे
(We will discuss key performance indicators in today's meeting.)
Singlish/Manglish
Speakers in Singapore and Malaysia mix English with local Asian languages like Malay, creating distinct tag phrases and structural switches.
Boleh
help me check this report,
can or not?
(Could you please help me check this report?)
Jamaican Patois and Standard Jamaican English (SJE)
Speakers alternate between English and local Jamaican Patois (an English-based language) depending on social context and familiarity; often doing so mid-sentence
Everything is okay.
Nuh worry up yuhself
ovah di
report.
(Everything is okay. Don’t stress yourself over the report.)
Haitian Kreyòl and French
Haitians who speak both Standard French and Haitian Kreyòl (a French-based language), often switch between them depending on formal versus informal settings and community interactions
Bonjour, kòman ou ye?
Je viens pour la réunion.
(Hello, how are you? I'm coming for the meeting.)
Types of code-switching
Linguists categorize code-switching into three structural types, based on where speakers make the language shift during a conversation. Different categories place varying technical demands on multilingual transcription systems, and product teams must understand them before fine-tuning models to meet business needs.
Type of code-switching
When the shift happens
Impact on Multilingual transcription
Code-switching examples using Spanglish
Inter-sentential switching
Between complete sentences or independent clauses
Clear acoustic boundaries allow speech to text engines to process each sentence under its native grammatical rules.
I didn't see Alex at the meeting yesterday.
¿Sabes dónde estaba?
Intra-sentential switching
Mid-sentence; within a single sentence or clause
The engine processes two grammatical frameworks simultaneously, requiring active code-switching direction to maintain accuracy.
Tengo que ir
al mall y al supermercado.
Tag switching or code-mixing
Inserts a short tag or phrase from one language into a sentence spoken in another language.
Isolated words happen quickly, which requires models to catch brief shifts without misinterpreting the surrounding phrasing.
Él es de México, pero vive aquí desde el año 2020
, you know?
Developers should keep in mind that code-switching often leads to changes in accent, pronunciation, and intonation, even when the two languages or dialects share strong similarities. For example, speakers who move between Standard American English (SAE) and African American Vernacular English (AAVE) often shift accent and intonation as well as syntax.
Why code-switching is hard for speech recognition
When traditional transcription models encounter unpredictable language shifts, performance often drops. This results in high word error rates, missing vocabulary, and even garbled output. Failures disrupt downstream automated workflows that rely on these transcripts, such as when they’re used as part of knowledge bases.
Many traditional speech to text engines lock to a single primary language at the start of an audio stream. When a speaker switches languages mid-conversation, the system attempts to force secondary words into the vocabulary of the main language. This bias causes miscommunication and turns clear secondary phrases into unintelligible errors.
Short intra-sentential transitions and brief tag switches are particularly difficult to capture. That’s because single words or fast interjections happen within milliseconds, and traditional audio models lack sufficient acoustic context to register a language boundary. Consequently, engines frequently leave out these rapid shifts or substitute them with phonetically similar words from the primary language.
Finally, when speakers blend languages that use different alphabets, such as English and Hindi, the transcription model must switch output scripts. Systems without native multilingual transcription support often represent speech from a secondary language using the native script of the primary language, which doesn’t accurately represent the speaker’s intention.
How Scribe transcribes code-switching
Developers configure Scribe to automatically handle code-switching, and the best selections depend on whether they’re processing batch files versus live streams. However, Scribe transcribes speech in its native language and script for both modalities so that it preserves original phrasing.
Batch processing (recorded audio)
Scribe scans the entire file by default so that it can detect and transcribe each language used without manually toggling between languages. For web applications, developers leave the setting on Detect to achieve the same result.
Developers use the default model (
scribe_v3
) to support secondary languages via API.
API integrations
allow developers to customize expected language parameters:
Primary language (
language_code
):
This configuration specifies the dominant language spoken in the audio file using standard ISO-639-1 or ISO-639-3 codes.
Secondary languages (
secondary_language_codes
):
Sets a predetermined list of additional languages expected in the recorded audio file, which narrows detection and improves accuracy for mid-sentence shifts.
This Python snippet illustrates how to
initialize a batch transcription
using the
scribe_v3
model with secondary language constraints:
transcription = elevenlabs.speech_to_text.convert(
file
=audio_data,
model_id
=
"scribe_v3"
,
language_code
=
"en"
,
secondary_language_codes
=[
"es"
,
"fr"
],
)
Key implementation details to keep in mind:
secondary_language_codes
must be formatted as a list.
When making a raw multipart HTTP request without an SDK, add the form field once per language because passing a single JSON array sent as one string won't work.
The model skips unrecognized codes without generating an error.
Realtime (live audio)
Realtime speech recognition detects languages automatically during live streams by default. Developers pass
secondary_languages
to limit language detection to expected languages, which repeats the query parameter once per ISO-639 code.
Additionally, they use
multilang_mode=true
to facilitate true code-switching, even for mid-sentence switches, so that each language gets written in its native script.
Multilingual mode
works exclusively on
scribe_v3_live
. Trying to use other models to run this will generate an
invalid_request
error and instant closure of the WebSocket connection. The official SDKs don't support
multilang_mode
yet, so connect to the WebSocket directly:
wss://api.elevenlabs.io/v1/speech-to-text/realtime?model_id=scribe_v3_live&audio_format=pcm_16000&multilang_mode=true
Multilingual mode has two limitations: background speech that sounds like another language may get transcribed, and short phrases are more likely to contain errors.
Get accurate multilingual transcripts with ElevenAPI
Code-switching is a natural form of human communication among multicultural and multilingual people. Companies serving diverse customers and hiring global teams need transcription tools that can handle this diversity. Doing so prevents miscommunication in the records and avoids forcing people to speak in ways that don’t feel natural to them.
Read the ElevenLabs documentation
to learn more about how integrating
ElevenAPI Speech to Text
simplifies mixed-language transcriptions and
sign up for a free account
to start transcribing in 90+ languages.
Get your API key to start transcribing
Get API key
Frequently asked questions about code-switching
Frequently asked questions about code-switching
How does AI speech to text transcribe multi-speaker interviews?
ElevenLabs Scribe uses speaker diarization to separate multiple speakers when transcribing an interview. Scribe identifies up to 32 distinct speakers, adds speaker names directly from the conversation, and uses word-level timestamps. Use the Transcript Editor to change names and polish the final output.
Why do people code-switch?
Speakers code-switch within a single conversation for several reasons:
Cultural norms:
In some cultures, switching between multiple languages and dialects is the norm.
Social context:
Some speakers code-switch based on social factors, such as level of formality or familiarity with the speaker.
Memory:
Speakers sometimes remember a word in one language but not the other, so they use the one they recall.
Accuracy:
Speakers sometimes repeat the same information in multiple languages to improve the likelihood of being understood.
Is switching between SAE and AAVE a form of code-switching?
Linguists describe moving between Standard American English (SAE) and African American Vernacular English (AAVE) as code-switching between dialects, and speakers often shift accent, intonation, and syntax depending on social setting. For speech to text, a model has to handle these dialect and accent changes within a single conversation, and an accurate transcript records the words speakers actually use instead of converting them to standard English.
Can speech to text models format numbers in code-switched transcripts?
ElevenLabs Scribe V3 includes a
numbers_format
parameter that dictates how spoken numbers appear in a transcript. Developers can specify whether numbers across mixed-language audio should render as words written out or figures. The ability to configure this helps teams maintain clean and standardized output regardless of how frequently speakers switch languages.
Does speech to text translate code-switched audio?
Speech to text models like ElevenLabs Scribe do not translate code-switched audio into a single language. Instead, these models focus on accurate transcription across conversations by recording the spoken audio in the language and native script used.
Can AI voice agents handle code-switching to Hinglish?
ElevenLabs AI agents handle fluid code-switching between languages like Hindi and English within a single conversation. In enterprise deployments, companies like Razorpay use ElevenAgents for automated merchant outreach calls to customers speaking Hinglish.
Written by
Jack Limebear
Growth Marketing
View profile
Jack Limebear is on the Growth team, acting as a content writer and strategist across the blog and insights pages. Before ElevenLabs, he spent over a decade leading content strategy for organizations ranging from fast-growing SaaS startups to Fortune 500 companies. He holds a Master's degree in English Literature from the University of Cambridge.
