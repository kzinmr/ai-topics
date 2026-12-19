---
title: "How AI Dubbing Translation Fits Each Line To The Timing"
source: "ElevenLabs Blog"
url: "https://elevenlabs.io/blog/dubbing-translation"
scraped: "2026-12-19T06:00:47.750554+00:00"
lastmod: "2026-12-18T16:15:55.029Z"
type: "sitemap"
---

# How AI Dubbing Translation Fits Each Line To The Timing

**Source**: [https://elevenlabs.io/blog/dubbing-translation](https://elevenlabs.io/blog/dubbing-translation)

Blog
Research
How a dub knows how long each line has to be
Written by
Mike
Murphy
Published
Dec 18, 2026
Listen
Listen to this article
0:00
0:00
0:00
1.0x
Read more
On this page
Introduction
What makes dubbing translation different?
How do you teach a model to dub?
What does a good dub sound like?
How do you measure a good dub?
The model is rolling out now, with Japanese up next
When you translate a sentence for a book, you can take as many words as you need, it just needs to convey the same message in any language. But when you’re translating for movies, you need your phrasing to take about as long as the original speaker did. Otherwise a line runs past the end of the scene, or stops short of it, and the viewer notices the awkward spacing of the dub instead of the story.
That constraint is why ElevenLabs researchers decided to build a new translation model made specifically for
dubbing
. The model is part of
Eleven Dubbing v2.5
, which ElevenLabs launched this week. In blind tests, native speakers preferred the new translations over the previous pipeline in nine languages.
What makes dubbing translation different?
A dub has several stages. Eleven Dubbing v2.5 runs translation,
voice cloning
, speech generation, and syncing automatically. Translation is where the words get chosen: it turns what the original speaker said into what the dubbed speaker will say.
That's a different job from general translation. Most translation output is meant to be read, but a dub is meant to be heard. It has to sound like speech and fit the time the original speaker took. If a speaker takes four seconds to finish a sentence in English, the German dub has to fit in those same four seconds. Unlike subtitles, which keep the original voices and put translated text on screen, a dub lets you hear the story in another language, with the timing and emotion of the original performance carried over.
That time window creates a tension. Words that are short in one language can be long in another: "bat" in English is far shorter than "chauve-souris" in French, and "pen" becomes the much longer "Kugelschreiber" in German. A line that keeps every detail can run long or sound awkward. Rephrasing it the way a native speaker would, in the time available, often means cutting information.
The model has to balance the necessary information, natural phrasing, and the time available. "Our model tries to find a good balance, so that all the necessary information is still in there, while hopefully still sounding like a native speaker, " said Michael Ungersböck, one of the lead researchers on the model.
Because dubbing runs automatically, nobody edits each line before it ships, so the model can't take creative liberties with the script. "If you dub a movie or a video using ElevenLabs, you don't want us to have so much freedom to completely change the translation,” Ungersböck said. “So what we're looking for is that the meaning stays intact in the other language.”
How do you teach a model to dub?
The previous dubbing pipeline involved two steps: it used one model to draft a translation, and a second to critique the draft. The new pipeline skips the handoff and translates in a single shot, using a general-purpose model the team trained specifically for dubbing. They had bet that a model post-trained only on dubbing could do in one pass what used to take two.
During post-training,
LLM judges
read the new model's output, critique it, and score it, and the model improved against those scores over time. As with many creative endeavors in life, “It's much easier to critique a translation than to actually generate it," Ungersböck said. The team found LLMs well-suited to the task: The AI judge doesn't have to write a line, only determine whether the result is good based on the criteria it’s given.
“Translation is a key piece of the dubbing stack,” said Jakub Lichman, ElevenLabs’ dubbing research lead. “Bringing it in-house means every stage — from transcription and translation to final audio generation — runs on our technology. We’ve now unlocked a path to bringing dubbing quality up to a human level.”
What does a good dub sound like?
The research team judges its dubbing models on two criteria, accuracy and naturalness. Accuracy here means the dubbed content remains faithful to the source’s core meaning without time drift, while naturalness means the line sounds as if a native speaker said it.
Naturalness as a term does a lot of heavy lifting. Think about how you speak, and compare that to how news anchors in your country talk. Most likely, your idioms, contractions, slang, and jokes vary wildly from formal speaking. Now think about comparing your phrasing to an entirely different culture. All of that needs to be carried over, and they have to fit the time slot too, regardless of the context.
People speak in clipped forms, and a dub has to follow. In casual French, "je ne sais pas" becomes something that sounds like "chais pas," and a line that pronounces every syllable would sound stiff and scripted. The register needs to follow the source, so a formal speaker gets a formal translation, and a more relaxed speaker gets that texture back in the target language.
Formality requires context. A customer talking to a mechanic in English sounds very different from the same exchange in Korean, where the level of politeness shifts. Many Romance languages have a similar problem: where English has one “you,” they choose between a formal and an informal form, depending on how well two people know each other, and whether one is the other's boss or a lifelong friend.
The model has to infer those relationships from the text alone, because a transcript carries no social context. It can also be told how speakers are related to get better results. It isn't perfect at this, and a one-minute clip sometimes doesn't contain the necessary background information. Gender is another thing the model has to get right. In German, that's the difference between "Anwalt" and "Anwältin" for "lawyer.”
Here's an example of what can happen when a dub is extremely literal. This
clip of ElevenLabs' Alec Wilcock
dubbed into German:
1
×
Auto
And here's that same clip — using the new model — dubbed to sound more natural, and more closely fit the space of the clip:
1
×
Auto
How do you measure a good dub?
Teams that fine-tune models for code or math can usually tell pretty easily if they succeeded. The code runs or it doesn’t, and there are plenty of benchmarks and unit tests to check against. Translation is a bit blurrier. While there are
some benchmarks
that measure machine translations, they’re built for general translations rather than dubs. They check whether a sentence is translated correctly, not whether it fits the original timing or sounds like something a person would actually say. A translation can score well on those and still be a bad dub, so the team used other ways to measure quality.
The first is automatic evaluation, which uses judges to compare the new single-shot model with the previous two-step pipeline, and rate which one does better on accuracy and naturalness.
The second is human evaluation. The team set up blind tests for people, asking them to choose which translation they prefer without knowing which system wrote it. They were asked to rate naturalness, accuracy, formality, and dubbing fit.
Native speakers preferred the new model in nine languages, with the largest gains in Brazilian Portuguese, German, and Hindi. It’s worth noting, though, that because there’s no pass/fail test for dubbing translation, these results measure preference, not proof of correctness.
The model is rolling out now, with Japanese up next
The model began rolling out in early December. The team is now working on bringing the model to more languages over the coming months. Japanese is next on the list, and they’re also exploring a mode that spends more time on each translation in exchange for higher quality.
The translation model is one stage of Eleven Dubbing v2.5. It decides what is said, and the rest of the system decides how it sounds and when it lands. Eleven Dubbing v2.5 carries over the emotion and performance of the original speaker, stays aligned with the timing of the original, and takes a full mix in and returns a full mix out. This means your next favorite foreign-language film should be able to cross the language barrier without losing its emotion, depth — or timing.
Try
Eleven Dubbing v2.5
in
ElevenCreative
, or build with it in
ElevenAPI
.
Written by
Mike Murphy
Blog editor and lead writer
View profile
Mike Murphy is the lead editor and writer for the ElevenLabs blog, where he turns complex research and technology into clear, compelling stories. Before joining ElevenLabs, he spent years as a technology reporter, including at Quartz, and ran content at IBM Research. He holds a master’s degree in journalism from Northwestern.
