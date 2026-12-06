---
title: "MAI Transcribe 2.5: The new frontier of speech recognition"
type: article
source: "https://microsoft.ai/news/mai-transcribe-2-5/"
collected: 2026-12-06
publisher: "Microsoft AI"
sha256: ba2252e46f79ea6400decbd525fb7449f012f776def34fe6303e8bae63556c1a
---

Today we're releasing MAI Transcribe 2.5. It outperforms MAI Transcribe 2, which is already one of the strongest speech recognition models available, across every dimension. It's faster, more accurate at both transcription and diarization, supports up to 10,000 keywords , and covers 65 languages, all at $0.10 per hour of audio . 
 
 It's built for work where every word matters. From business-specific jargon to noisy calls and crowded meetings, MAI Transcribe 2.5 captures every detail and processes an hour of audio in under 6 seconds .

## HN discussion highlights (item 50780836, 254pts)

# HN 50780836 (254 pts) MAI Transcribe 2.5: The new frontier of speech recognition

[killingtime74] I've really enjoyed using the previous version although I can only access it via open router and frequently the (open router) rate limit is reached. It's extremely accurate and very cheap for my use case of dictation on an Android device. I use https://dictatekeyboard.com/ (i didn't write it) but any openrouter compatible keyboard works

[copperx] I've been using 2.5 since yesterday and it's a total winner, but yeah, it's so frustrating to get rate limited by openrouter. The macOS client that I created makes parallel queries to different providers to ameliorate this issue.

[forsalebypwner] Same situation here, I am thrilled to see that the price is the same as version 2. I'll definitely be making use of the increased limit that 2.5 provides for domain-specific vocabulary, since I've been using it for my county's police/local government P25 radio systems, I can finally add the NATO phonetic alphabet and all of the `10-` radio codes

[dotancohen] Short transcription for me are under 4 seconds. Those are the only transcriptions Whisper (which I am otherwise happy with) won't add "thank you" to the end.

[missmewiththatl] Microsoft is cooking, unexpected breakouts recently. I am still enjoying the competitiveness in the AI space. I think it will still be another decade before we start to filter through who is Myspace and who is Facebook.

[Flatterer3544] You think investors will be happy to wait a decade before someone builds moat enough to justify the investments?

[gregsadetsky] I struggled to login to Azure cloud and was about to give up, but Claude pointed me to https://playground.microsoft.ai/ instead It did require a Microsoft login but Transcribe 2.5 worked there. I was able to transcribe a 24 minute mp3 in about 20 seconds. That's really incredible.

[satvikpendem] The speed is not that impressive these days, as most models can hit the same, it's all about the word error rate.

[nostrebored] Dg is hard to bench because the benches are bad. Audio is an underrepresented modality because audio use cases are largely low token consumption.

[Twirrim] I've been using Whisper and the standard models for it for my local speech transcription needs because it's been pretty reliable. Are there better open weight models folks would recommend?

[paulirish] Nvidia is cookin. Parakeet good. Canary better. Nemotron 3.5 great for streaming/realtime.

[larnon] I have yet to find anything better, since Whisper also allows one to give context in text form so the model can correctly transcribe jargon. Works great on both English and German. These AI companies should really step it up with better open source models, especially since transcription and TTS models don't require a lot of parameters to work.

[nshm] The secret of ASR is that accuracy comes from cooperation between LM and acoustic model, not just acoustic model alone. That means that practically finetuning only helps to some extent and not transferrable between languages. A small model trained on 10k hours of language-specific data beats any big finetuned model that saw only 10 hour of a language. So you'd better focus on collecting resources than on search for finetuning source.

[a-r-t] Why don't most of these models natively support dual-channel audio transcription, which is the most popular format for phone call audio?
