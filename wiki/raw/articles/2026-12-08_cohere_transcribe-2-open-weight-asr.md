---
title: "Cohere Transcribe 2: Open-Weight Speech Recognition"
source: https://cohere.com/blog/transcribe-2
date: 2026-12-08
type: article
sha256: 2cd77b9f9524c53e3676626b50c95074600a71a77975feb18f03461a78c274ea
---

Cohere Transcribe 2: Open-Weight Speech Recognition | Cohere Skip to content Transcribe 2 is here: the most accurate open-weight speech recognition model. Now available in Nano. Learn more Products Products Solutions Solutions Resources Resources Blog Blog Research Research Company Company Sign in Request a demo Platform North Enterprise-ready AI for business Compass Intelligent search and discovery Model Vault Dedicated model inference platform North Capabilities Agents Automations Skills Libraries Models Command Generative language models Transcribe Speech recognition model North Small Translate Machine translation model Parse New Document parsing model Embed New Semantic representation model Rerank New Retrieval optimization model Models Overview Product Products Overview Total Cost of AI Ownership Pricing Featured North 2: Cohere's latest platform update — with 15+ new features Deploy Private Deployments On-prem or isolated VPCs Security Protect your data at every stage See deployment options By Industry Financial Services Public Sector Technology Telecommunications Energy and Utilities Healthcare Life Sciences Manufacturing Featured Model Vault provides fully-isolated, performant inference with Saas simplicity Insights Customer Stories For Developers Developers Models Overview Docs Discord LLM University Connect Partners Events Webinars Merch Store Featured Ada finds the right ingredients for faster, more efficient AI agents Blog The latest news, launches, and insights Read more Cohere Expands Its Sovereign AI Platform with AISLE and cubic Cohere to acquire AISLE to advance cyber-resilient sovereign AI North 2: Enterprise AI without compromises Research Cohere Labs Cohere’s ML research lab Explorations Future(s) of Work How will AI change the way we work? Aya Models Multilingual AI at scale All Papers Initiatives Open Science Community Championing global, open science Catalyst Grants Supporting impactful ML endeavors Resources Blog Hugging Face Events Featured The future of work debate has an evidence problem About Careers Newsroom Products Solutions Resources Blog Research Company Sign in Request a demo Platform North Enterprise-ready AI for business Compass Intelligent search and discovery Model Vault Dedicated model inference platform North Capabilities Agents Automations Skills Libraries Models Command Generative language models Transcribe Speech recognition model North Small Translate Machine translation model Parse New Document parsing model Embed New Semantic representation model Rerank New Retrieval optimization model Models Overview Product Products Overview Total Cost of AI Ownership Pricing Featured North 2: Cohere's latest platform update — with 15+ new features Deploy Private Deployments On-prem or isolated VPCs Security Protect your data at every stage See deployment options By Industry Financial Services Public Sector Technology Telecommunications Energy and Utilities Healthcare Life Sciences Manufacturing Featured Model Vault provides fully-isolated, performant inference with Saas simplicity Insights Customer Stories For Developers Developers Models Overview Docs Discord LLM University Connect Partners Events Webinars Merch Store Featured Ada finds the right ingredients for faster, more efficient AI agents Blog The latest news, launches, and insights Read more Cohere Expands Its Sovereign AI Platform with AISLE and cubic Cohere to acquire AISLE to advance cyber-resilient sovereign AI North 2: Enterprise AI without compromises Research Cohere Labs Cohere’s ML research lab Explorations Future(s) of Work How will AI change the way we work? Aya Models Multilingual AI at scale All Papers Initiatives Open Science Community Championing global, open science Catalyst Grants Supporting impactful ML endeavors Resources Blog Hugging Face Events Featured The future of work debate has an evidence problem About Careers Newsroom Dec 07, 2026 8 minute read Introducing Transcribe 2 — the new frontier for open-weight speech recognition More accurate, nuanced audio transcription that runs wherever you need it. Now available in Nano for greater speed and flexibility. Blog Written By Cohere Team Tags Product Launch AI for Developers Share AI isn’t a shortcut. It’s how business gets ahead. Contact sales Key takeaways A milestone for open-weight ASR: Transcribe 2 is the most accurate open-weight model on the Open ASR Leaderboard, with leadership extending across diverse real-world speech conditions. Meet Transcribe 2 Nano: a 450M-parameter option that brings rapid, accurate transcription to the edge. Major gains in inference throughput: both models set a new Pareto frontier for offline processing and achieve state-of-the-art serving throughput on vLLM. New built-in capabilities: word-level timestamps, automatic language detection and verbatim or clean transcripts are now natively supported. Just as you asked. Deploy where you want, how you want: released under Apache 2.0, with weights on Hugging Face and broad day-one ecosystem compatibility. Available to North and Compass users. Access through the Cohere API and Model Vault for managed inference. Ready in your dictation app: use Transcribe 2 in your favorite voice dictation apps, including Superwhisper, Handy, Spokenly, and more. The next frontier in automatic speech recognition (ASR) is accuracy in real-world conditions — where people speak across languages, accents and variable acoustic environments. Today, we’re releasing Cohere Transcribe 2 and Transcribe 2 Nano , two open-weight models that set a new standard for transcription accuracy and efficiency. Transcribe 2 achieves the lowest word error rate (WER) of any open model across English and multilingual benchmarks, including evaluations of far-field audio, long-form transcription, accented English and code-switching. It also delivers best-in-class word-level timestamp accuracy. Transcribe 2 Nano matches the accuracy of the original Transcribe at just a quarter of its size, frequently matching or outperforming leading proprietary APIs. Both models deliver significant throughput improvements and introduce several features requested by our community and enterprise partners: best-in-class word-level timestamps, automatic language detection and configurable verbatim and clean transcription modes. Both models are released under Apache 2.0, with the flexibility to run them on-device, in your own cloud environment or through Cohere Model Vault . Try Transcribe 2 on your own audio in our Hugging Face Space or download the weights to run it yourself. Snapshot 

 Model ID 
 cohere-transcribe-2.0 cohere-transcribe-2.0-nano 

 Model size 
 2B (Transcribe 2) 450M (Transcribe 2 Nano) 

 Model architecture 
 conformer-based encoder-decoder. New FastConformer variant (+RoPE, RMSNorm, SwiGLU) with GQA decoder 

 Input 
 audio waveform → log-Mel spectrogram 

 Output 
 transcribed text; timestamps 

 Training objective 
 supervised cross-entropy on output tokens; Bayes Risk CTC for timestamp prediction; trained from scratch 

 Languages 

 trained on 14 languages:

 European: English, French, German, Italian, Spanish, Portuguese, Greek,
 Dutch, Polish 
 APAC: Chinese (Mandarin), Japanese, Korean, Vietnamese 
 MENA: Arabic 

 Automatic language detection 
 Supported 

 Verbatim / Clean mode 
 Supported 

 License 
 Apache 2.0 

 Performance Transcribe 2 is now the highest-ranked open-weight model on the Hugging Face Open ASR Leaderboard, across both English and multilingual evaluation tracks. On the seven public English datasets, Transcribe 2 achieves a WER of 4.39% — a 1.87 percentage point reduction from the original Cohere Transcribe (03-2026) and 3.45 percentage points from open-source heavyweights like OpenAI Whisper large-v3. Across six European languages, it achieves a WER of 2.55%, even edging out MAI-Transcribe-2. Transcribe 2 Nano also manages to outperform commercial APIs including ElevenLabs Scribe v3 and Mistral Voxtral Mini Transcribe 3 on English, with a WER of 5.22%. Figure 1. Hugging Face Open ASR Leaderboard English (7-dataset average). Figures correct as of publication. Word error rate (%), lower is better. “Transcribe 2 is a huge leap forward in transcription. The jump in capability, accuracy, and speed makes this one of the most impressive model releases I’ve seen.” — Neil Chudleigh, Founder, Superwhisper 

 Model 
 Av. 
 PT 
 IT 
 NL 
 ES 
 DE 
 FR 

 ElevenLabs Scribe v3 
 2.45 
 2.96 
 2.38 
 2.56 
 1.81 
 1.99 
 3.00 

 Cohere Transcribe 2 
 2.55 
 2.57 
 2.56 
 2.97 
 1.86 
 2.07 
 3.28 

 Mistral Voxtral Mini Transcribe 3 
 2.61 
 2.71 
 2.99 
 3.16 
 1.83 
 1.88 
 3.10 

 Microsoft MAI-Transcribe-2 
 2.79 
 2.92 
 2.59 
 3.14 
 2.22 
 2.42 
 3.42 

 Cohere Transcribe (03-2026) 
 3.62 
 3.91 
 3.20 
 4.67 
 2.59 
 3.18 
 4.18 

 NVIDIA Nemotron 3.5 Transcribe 
 3.65 
 4.22 
 3.89 
 4.29 
 2.45 
 3.07 
 3.97 

 Cohere Transcribe 2 Nano 
 3.77 
 3.83 
 3.69 
 4.09 
 2.66 
 3.42 
 4.92 

 OpenAI Whisper large-v3 
 4.50 
 4.21 
 4.68 
 5.03 
 2.92 
 4.02 
 6.15 

 Alibaba Qwen3-ASR-1.7B 
 4.98 
 4.67 
 5.77 
 6.88 
 3.21 
 4.04 
 5.34 

 Figure 2. Multilingual transcription accuracy. Hugging Face Open ASR Leaderboard for six European languages. Word error rate (%), lower is better. On FLEURS, Transcribe 2 averages 2.99% WER across 14 languages — more than 40% lower than both OpenAI Whisper large-v3 and NVIDIA Nemotron 3.5 Transcribe, and within just 0.3 percentage points of Microsoft MAI-Transcribe-2 and ElevenLabs Scribe v3. For Arabic — one of the hardest languages to transcribe because of its many regional dialects — Transcribe 2 and Nano score 19.96% and 22.29% respectively on the Open Universal Arabic ASR Leaderboard, each surpassing Cohere Transcribe Arabic, which led the leaderboard when it launched in July. For Arabic-language users, this means you no longer need a dedicated model for premium performance. Figure 3. Multilingual transcription accuracy. FLEURS is a public multilingual speech benchmark developed by Google, comprising parallel speech recordings across 102 languages, with approximately 12 hours of speech per language. Results shown represent the average word error rate (WER %) across 14 evaluated languages; lower is better. Figure 4. Arabic transcription accuracy. The Open Universal Arabic ASR Leaderboard evaluates performance across six public test sets covering Modern Standard Arabic and regional dialects, including Egyptian, Gulf, Levantine and Maghrebi Arabic, across diverse speech domains and recording conditions. AI71’s Sirocco-ASR-v1 is a fine-tuned derivative of Cohere Transcribe Arabic. Average word error rate (WER %), lower is better. “Transcribe 2 delivers impressive accuracy across the diversity of Arabic speech, from Saudi dialects to Modern Standard Arabic… Its robustness makes it a compelling foundation for Arabic speech applications. We’re excited to build our next diacritization model on it.” Omar Najar, Founder, NAMAA (Network for Advancing Modern Arabic NLP & AI) “No other open-weights model in our benchmark transcribes German, French, Spanish, Italian, Portuguese and Dutch as accurately as Transcribe 2. That’s why TypeWhisper now recommends it for local dictation in those languages.” Marco Hillger, Founder, TypeWhisper “Cohere Transcribe 2 is the most accurate open model we've ever tested. On real voice memos in 10 languages, it made about a third of the mistakes of other open models, and it comes very close to the best closed ones.” Vojtech Rinik, Founder, Whisper Memos “In our testing, Transcribe 2 was by far the best model in the non-English language categories. In English, it was the top open-weights model and performed very competitively against large proprietary audio models.” Harras Mansoor, AI Engineer, Lemon Preferred by human evaluators Beyond WER reporting, we ran head-to-head human evaluations against leading open-weight and commercial models. Evaluators preferred Transcribe 2 in every open-weight comparison, and over several proprietary models including Voxtral Mini Transcribe 3 and Gemini 3.5 Transcribe. Figure 5. Human evaluation against open-weight and commercial models. Share of pairwise comparisons in which human raters preferred the English transcript from Cohere Transcribe 2 over the other model’s. 50% means no preference; values above 50% favour Transcribe 2. Robust to acoustic and linguistic diversity Real-world speech rarely sounds like clean benchmark audio. Transcribe 2 is built to stay accurate through challenging acoustics, long recordings, diverse accents and conversations that switch between languages. Noisy and far-field audio On CHiME-6, natural multi-speaker conversations recorded with distant microphones, Transcribe 2 outperforms every model we evaluated, including commercial APIs. Its 13.26% WER is 38% lower than ElevenLabs Scribe v3 and 35% lower than OpenAI Whisper large-v3. On Voices-in-the-Wild-Bench, both Transcribe 2 and Transcribe 2 Nano outperform NVIDIA Nemotron 3.5 Transcribe and OpenAI Whisper large-v3. 

 Model 
 CHiME-6 
 URGENT 2024 
 Voices-in-the-Wild-Bench 

 Cohere Transcribe 2 
 13.26 
 6.76 
 4.86 

 Mistral Voxtral Mini Transcribe 3 
 14.21 
 10.59 
 5.49 

 Alibaba Qwen3-ASR-1.7B 
 14.67 
 9.93 
 7.58 

 Cohere Transcribe 2 Nano 
 14.92 
 8.70 
 5.57 

 Microsoft MAI-Transcribe-2 
 15.47 
 6.64 
 3.44 

 Cohere Transcribe (03-2026) 
 15.67 
 9.50 
 7.61 

 NVIDIA Nemotron 3.5 Transcribe 
 17.43 
 10.94 
 7.27 

 OpenAI Whisper large-v3 
 20.29 
 13.73 
 8.99 

 ElevenLabs Scribe v3 
 21.50 
 9.18 
 4.73 

 Figure 6. Noisy and far-field transcription robustness. URGENT 2024 evaluates speech degraded by noise, reverberation, clipping and bandwidth limits. CHiME-6 evaluates natural, multi-speaker conversations recorded in domestic environments using distant microphones. Voices-in-the-Wild-Bench evaluates English transcription across eight acoustic conditions, including background noise, far-field speech, distortion, echo and audio dropouts. Word error rate (WER %), lower is better. Transcribe 2 takes the top spot on the Far-Field ASR Leaderboard, which evaluates speech recognition on audio captured at a distance from the speaker. Transcribe 2 marks a 2.21 percentage point lead over the next competitor, Ishiki Labs’ Ishiki-ASR-1.0, and an almost 7 percentage point improvement over Cohere Transcribe (03-2026), which led the leaderboard on its debut earlier this year. Figure 7. Far-field transcription robustness. FFASR Leaderboard (by Treble Technologies in partnership with Hugging Face). Ishiki-ASR-1.0 is a 13.31B-parameter ensemble speech recognition model that combines multiple open-weight models, including Cohere Transcribe, within a single architecture. Word error rate (WER %), lower is better. Long-form transcription Transcribe 2 and Transcribe 2 Nano lead the open-weight models we evaluated across six long-form English datasets, at 7.77% and 8.20% WER respectively. Both outperform NVIDIA Nemotron 3.5 Transcribe, with 9% and 4% fewer errors, so accuracy holds up across extended recordings common to business and customer service. Figure 8. Long-form transcription accuracy. Average word error rate (WER %) across six long-form English datasets: Earnings-21 and Earnings-22 (earnings calls), CORAAL (sociolinguistic interviews), AppTek Call-Center Dialogues (multi-accent customer-service calls), Rev16 (podcasts) and TED-LIUM 3 (TED talks). Lower is better. Accents and code-switching Transcribe 2 stays accurate when speech is accented or switches between languages mid-sentence (code-switching). It posts the lowest error rate of the models compared on EdAcc (conversational English across dozens of accents) and outperforms every commercial API we evaluated on Monsoon en-IN (conversational Indian English). Transcribe 2 Nano beats ElevenLabs Scribe v3 on both, and Microsoft MAI-Transcribe-2 on Monsoon en-IN. On code-switching, common in multinational business settings, Transcribe 2 is the strongest open-weight model by a wide margin: it makes 64% fewer errors than NVIDIA Nemotron 3.5 Transcribe on SwitchLingua and trails only Microsoft MAI-Transcribe-2 on CS-FLEURS. 

 Accents 
 Code-switching 

 Model 
 EdAcc 
 Monsoon en-IN 
 CS-FLEURS 
 SwitchLingua 

 Cohere Transcribe 2 
 11.99 
 2.81 
 21.16 
 7.05 

 Microsoft MAI-Transcribe-2 
 12.17 
 3.00 
 18.96 
 5.31 

 Cohere Transcribe 2 Nano 
 12.84 
 2.95 
 23.91 
 14.91 

 ElevenLabs Scribe v3 
 12.99 
 3.25 
 21.31 
 5.50 

 Alibaba Qwen3-ASR-1.7B 
 13.22 
 3.50 
 34.86 
 18.57 

 NVIDIA Nemotron 3.5 Transcribe 
 13.39 
 3.63 
 29.75 
 19.77 

 Cohere Transcribe (03-2026) 
 14.15 
 3.44 
 24.35 
 17.17 

 Mistral Voxtral Mini Transcribe 3 
 14.70 
 3.31 
 28.68 
 8.94 

 OpenAI Whisper large-v3 
 18.03 
 3.95 
 28.28 
 36.63 

 Figure 9. Accent and code-switching robustness. EdAcc (conversational English with regional accents) and Monsoon en-IN (conversational Indian English from more than 1,400 speakers). CS-FLEURS (code-switched sentences across nine languages, human-read and synthesized) and SwitchLingua (human-recorded speech mixing English with eight languages). Word error rate (%), lower is better. Throughput and efficiency Transcribe 2 Nano brings leading accuracy to resource-constrained devices and compute-sensitive deployments. It is the most accurate open-weight model under one billion parameters we evaluated on five of six benchmarks, and outperforms the larger NVIDIA Parakeet TDT 0.6B v3 and Alibaba Qwen3-ASR-0.6B on all six, from English transcription and accents to long-form and noisy audio. At just 450M parameters, it also beats two commercial APIs on English: ElevenLabs Scribe v3 and Mistral Voxtral Mini Transcribe 3. 

 Model 
 Open ASR Leaderboard (English) 
 EdAcc 
 Monsoon en-IN 
 Long-form 
 CHiME-6 
 Voices-in-the-Wild-Bench 

 Cohere Transcribe 2 Nano (0.45B) 
 5.22 
 12.84 
 2.95 
 8.20 
 14.92 
 5.57 

 Reson8 Rumble-2-Flash (0.5B) 
 6.08 
 14.03 
 3.56 
 8.90 
 14.52 
 7.53 

 NVIDIA Parakeet TDT 0.6B v3 
 6.38 
 14.13 
 3.96 
 10.13 
 16.37 
 8.77 

 Alibaba Qwen3-ASR-0.6B 
 6.60 
 14.37 
 4.23 
 9.69 
 15.37 
 9.67 

 IBM Granite Speech 5.0 470M TurboCTC 
 6.84 
 17.19 
 4.75 
 9.76 
 17.38 
 9.56 

 Figure 10. Transcribe 2 Nano compared with open-weight models under 1B parameters. Hugging Face Open ASR Leaderboard English (7-dataset average), EdAcc (conversational English with regional accents), Monsoon en-IN (conversational Indian English), long-form English (6-dataset average, as in Figure 7), CHiME-6 (multi-speaker conversations recorded with distant microphones) and Voices-in-the-Wild-Bench (English across eight acoustic conditions). Transcribe 2 Nano runs in verbatim mode with automatic language detection (language=auto); Reson8 Rumble-2-Flash was run on 5-minute chunks. Word error rate (%), lower is better. “I’ve been using the Nano variant in Handy for the past few days and I’m very impressed. It’s instant on my Mac and for day-to-day dictation I find it to be basically perfect.” CJ Pais, Founder, Handy “Cohere Transcribe 2 fixes the exact things people ask for in real-world dictation — strong multilingual accuracy, automatic language detection, and built-in clean vs. verbatim output, all under Apache 2.0. What surprised us most in testing was Transcribe 2 Nano: getting that level of accuracy at 450M parameters opens the door to fast, high-accuracy transcription on everyday laptops without needing a heavy setup.” Gabriel Stein, Co-founder, OpenWhispr Batch-offline throughput Transcribe 2 and Transcribe 2 Nano set a new Pareto frontier for open-weight speech recognition: no open model we tested is both faster and more accurate than either. Transcribe 2 maintains the lowest English WER and runs at over 8,700× real time, more than 30× faster than the next most accurate model, Ishiki Labs’ Ishiki-ASR-1.0. Nano exceeds 20,000× real time, outpacing NVIDIA Parakeet TDT 0.6B v3 by more than 40% with 20% fewer errors. That means processing large audio archives on fewer GPUs without trading away accuracy. Figure 11. Accuracy and throughput of open-weight speech recognition models. RTFx, the number of seconds of audio transcribed per second of processing time (log scale), against English word error rate (7-dataset average, Hugging Face Open ASR Leaderboard ). Cohere Transcribe 2, Transcribe 2 Nano and NVIDIA Parakeet TDT 0.6B v3 were evaluated using Fast-GPU-ASR , a GPU-optimized inference engine designed to accelerate transcription throughput. Results measured on NVIDIA H200 GPUs. Up and to the left is better. Serving throughput For online serving, where models must handle multiple concurrent requests, we implemented and optimized the cohere-transcribe-2.0 architecture in vLLM , the most widely used open-source inference server. Here, we successfully boosted vLLM throughput on long audio 2.5× over our starting point with no loss in accuracy. Transcribe 2 Nano serves at 8,120× real time on a single H100 and Transcribe 2 at 4,310×, ahead of every other model we tested. Transcribe 2 is faster than OpenAI Whisper large-v3-turbo (3,479×), nearly five times faster than NVIDIA Nemotron 3.5 Transcribe (880× at FP8), and 1.56× faster than the previous Cohere Transcribe (03-2026) on roughly the same number of parameters. For customers, that means serving more users on fewer GPUs, at a lower cost per audio-hour. We also brought forced-alignment word-level timestamps to vLLM (see below), which had no native support for them. Enabling timestamps reduces throughput by just 8% for Transcribe 2 and 20% for Nano, remaining several times more efficient than the next best open models without timestamps. Figure 12. Serving throughput with vLLM. RTFx, the number of seconds of audio transcribed per second of processing time. Cohere Transcribe 2 and Transcribe 2 Nano run on Cohere’s official vLLM Docker image; other models run on upstream vLLM 0.33. Measured on a single NVIDIA H100 GPU using long-form audio. Higher is better. New capabilities Timestamps Word-level timestamps, one of our most requested features, are now built into Transcribe 2 and Transcribe 2 Nano. Both models outperform every other system on the public FA-Bench leaderboards, open-weight and commercial, for both forced alignment and ASR with timestamps. Timestamps make audio and video searchable. Video Intelligence in Cohere Compass now lets teams index their video archives and jump straight to the moments that matter. Figure 13. Forced alignment timestamp accuracy. Each system is given the reference transcript and returns a start and end time for every word. Mean word timestamp F1 on FA-Bench (by Olewave) at a 20 ms tolerance, averaged across four test conditions: TIMIT and Buckeye , each in clean and noisy audio. Board rank is the system’s current position on the public FA-Bench leaderboard. Figure 14. ASR with timestamps accuracy. Each system transcribes the audio and returns its own word timestamps, with no reference transcript. Mean word timestamp F1 on FA-Bench at a 20 ms tolerance, averaged across the same four test conditions. Board rank is the system’s current position on the public FA-Bench ASR with timestamps leaderboard. Figure 15. Video Intelligence. Compass uses Transcribe to turn recorded meetings into a searchable record of decisions, returning just the minute where something was agreed so anyone can check it against the source. Automatic language detection Transcribe 2 identifies the spoken language automatically, so users don’t need to specify it upfront. Turning on language detection changes WER by no more than 0.37 percentage points on any multilingual benchmark we tested, making for simpler model deployment without forgoing accuracy. 

 Benchmark 
 Language ID specified 
 Not specified 
 % Δ 

 Hugging Face Open ASR Leaderboard (English) 
 4.40 
 4.38 
 +0.02% 

 FLEURS (average) 
 2.99 
 2.99 
 0.00% 

 Spanish 
 2.06 
 2.06 
 0.00% 

 French 
 2.72 
 2.73 
 +0.01% 

 Chinese 
 6.83 
 6.84 
 +0.01% 

 SwitchLingua 
 7.42 
 7.05 
 -0.37% 

 Long-form 
 7.75 
 7.77 
 +0.02% 

 Open Universal Arabic ASR Leaderboard 
 20.93 
 20.80 
 -0.13% 

 Figure 16. Transcription accuracy with and without automatic language detection. Word error rate (%) for Cohere Transcribe 2 where the language is specified in the request, versus where it is not. FLEURS reflects the average across 14 languages supported by Cohere Transcribe 2. SwitchLingua is the average of eight languages paired with English. Long-form is the average across the same six datasets specified in Figure 7. Lower WER is better. “Clean mode is a big reason Cohere Transcribe 2 looks like the best local model for English dictation today. It will be Spokenly’s default offline pick.” Vadim Ahmerov, Founder, Spokenly Get started Transcribe 2 and Transcribe 2 Nano are available today for local on-device use and enterprise-scale cloud deployments, and to North and Compass customers. Try the models. Experience both models for free in our interactive Hugging Face Space . Deploy on your own infrastructure. Download the open weights from Hugging Face and follow our Transformers quickstart. Build with our API. Get started with a free, rate-limited trial API key or provision a dedicated Model Vault for secure production workloads. Generate your first transcription with the code block below: curl https://api.cohere.com/v2/audio/transcriptions \
 -H "Authorization: Bearer $CO_API_KEY " \
 -F model=cohere-transcribe-2.0 \
 -F language=auto \
 -F response_format=verbose_json \
 -F 'timestamp_granularities[]=word' \
 -F file=@your-audio.wav Use Transcribe in your favorite applications. Transcribe 2 is also featured in popular voice dictation applications. See the full list of supported applications . Learn more and build with us You can download the technical report for detailed benchmark results and methodology, or visit our documentation for implementation and deployment guides. We’ll be hosting a live Twitch Q&A on December 14, 2026 with our multimodal team, covering model training, deployment and what’s next for audio at Cohere. Get notified . Contributors Julian Mack, Ekagra Ranjan, Shaun Cassini, Bharat Venkitesh, Dhruti Joshi, Lawrence Rogers, Timothy Ang, Pierre Richemond, and Acyr Locatelli. Blog Written By Cohere Team Tags Product Launch AI for Developers Share AI isn’t a shortcut. It’s how business gets ahead. Contact sales Read this next Research How Cohere’s AI helps Lemy support frontline workers Dec 07, 2026 4 min read Research The Cohere effect: researchers shape AI's understanding of humanity Dec 04, 2026 4 min read Enterprise AI Secure AI Sovereign AI Sovereign AI in Germany Dec 04, 2026 8 min read Ready to put AI to work? Request a demo Platforms North Compass Product Overview Models Command Transcribe Embed Rerank Aya Parse North Small Translate Models Overview Customization Pricing Industries Financial Services Public Sector Telecommunications Technology Energy and Utilities Healthcare Life Sciences Manufacturing Solutions Overview Deployment Model Vault Private Deployments Security Deployment Options Resources Blog Customer Stories Developers Documentation LLM University Help Center Connect Research Partners Events Webinars Company About Careers Newsroom Legal Legal Center Trust Center Privacy Policy Terms of Use Platforms North Compass Product Overview Models Command Transcribe Embed Rerank Aya Parse North Small Translate Models Overview Customization Pricing Industries Financial Services Public Sector Telecommunications Technology Energy and Utilities Healthcare Life Sciences Manufacturing Solutions Overview Deployment Model Vault Private Deployments Security Deployment Options Resources Blog Customer Stories Developers Documentation LLM University Help Center Connect Research Partners Events Webinars Company About Careers Newsroom Legal Legal Center Trust Center Privacy Policy Terms of Use Platforms North Compass Product Overview Models Command Transcribe Embed Rerank Aya Parse North Small Translate Models Overview Customization Pricing Industries Financial Services Public Sector Telecommunications Technology Energy and Utilities Healthcare Life Sciences Manufacturing Solutions Overview Deployment Model Vault Private Deployments Security Deployment Options Resources Blog Customer Stories Developers Documentation LLM University Help Center Connect Research Partners Events Webinars Company About Careers Newsroom Legal Legal Center Trust Center Privacy Policy Terms of Use Cohere © 2026 Manage Cookies English English 日本語 한국어 Français Deutsch

## HN discussion highlights (item 50799662, 379 pts)

[daemonologist] A couple comments earlier today: https:&#x2F;&#x2F;news.ycombinator.com&#x2F;item?id=50795981
[ytxm] Only a few hundred https:&#x2F;&#x2F;old.reddit.com&#x2F;r&#x2F;LocalLLaMA&#x2F;search&#x2F;?q=speech+tts&res... It seems TTS is one of the easiest things to train and there are tons of options
[neom] We should make them a crown corp then, at least that way we could have some insight as to what our $2B+ is actually going towards.
[nylonstrung] It seems they were exactly right place, right time with a huge amount of funding right before LLMs took off and completely, abjectly fumbled the opportunity
[wahnfrieden] They only compare it against an outdated version of MAI-Transcribe. A refreshed comparison wont be so impressive for Cohere. But nice to have better open models (even if I'm still paying for this one).
[lostmsu] The new one is not open. I thought SOTA of open is Nemotron 3.5 Transcribe and this model appears far ahead on benchmarks + it is much smaller.
[menomatter] Perhaps a little off-topic, but I must ask those who know more than I do. I have a friend that works at the United Nations as an interpreter and they’ve been terrified that the end of their career is actually here. Does anyone know if they’re still value for human interrupters?
[ytxm] &gt; I have a friend that works at X as an Y and they’ve been terrified that the end of their career is actually here. Does anyone know if they’re still value for human Y? Same answer as everywhere else: where human judgement is still needed, then no. Tech was the early adopter and people are fully aware that giving up human review comes with costs in terms of forward maintenance dependency on external providers, and literal absolute cost that scales continuously with almost every new change. I 
[howunfortunate] &gt; where human judgement is still needed, then no. Isn't this just a tautology? Human judgment used to be needed to write correct code, to draw a realistic drawing, etc.
[pornel] Nobody wants to have an international incident caused by a model hallucination. That's likely to be one of the last jobs left because there has to be a person responsible for accuracy of the translation.
[mixtureoftakes] Please drop a v2.1 with more languages and better handling of switching between them within one recording
[getcrunk] Last year I found gemini and anthropic to both be lacking in their stt. But sometime this year Google got really good. It handles code switching and jargon so well! I use whisper v3 large locally sometimes, but I find it certainly not in the same class. What are some things you guys recommend?
[nxtfari] Automated speech transcription is a use case of mine, and so for those stress-testing these only so much as using them for dictation, I unfortunately have to say they’re all benchmaxxed similarly to how a new Minimax or Stepfun model drops and you’re like wow the scores are amazing — and they are - and then in practice they hallucinate catastrophically and still get beaten by gpt-oss - or in this use case, Whisper v3 - from like four years ago. With Whisper you can at least tell when it’s gone o
[howunfortunate] Why do all the major benchmarking companies appear so helpless against benchmaxxing? It's like the #1 threat against their value proposition. I understand that the nature of running frontier models makes them difficult to truly sandbox. But you'd think there's be some attempt at clever workarounds or continuous development to prevent cheating (a la human testing like the SAT).
