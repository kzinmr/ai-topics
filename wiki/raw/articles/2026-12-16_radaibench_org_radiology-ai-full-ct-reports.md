---
title: "Are Radiologists Out of a Job? I Tested 8 AI Models to Find Out (RadAIBench)"
source: https://radaibench.org/articles/why-impressive-radiology-ai-scores-fall-apart-on-real-ct-reports/
type: article
date: 2026-12-16
ingested: 2026-12-16
sha256: 9fffde9eddfa7864c76e0d80cf5e48b56f1b7ac41edd91f6dd5581ca49096f1f
---
Are Radiologists Out of a Job? I Tested 8 AI Models to Find Out — RadAIBench 

 ← All articles It’s been ten years since Geoffrey Hinton famously told the world we should stop training radiologists, and almost every week someone still messages me or asks in conversation whether AI is about to put us out of a job. With headlines constantly claiming AI now matches or beats doctors on medical scans, it’s easy to see why people assume autonomous reporting is just around the corner.
 Yet when you actually talk to working radiologists, the feel is that it’s still really off the mark.
 To be honest, I’m not anti-AI at all – in fact, I use it every day and spend a lot of my spare time building clinical tools. When I ask frontier models non-image medical questions (GP and physician work – histories, notes, guidelines) or describe findings I’ve spotted on a scan and ask for differentials, I’m always very impressed and find it genuinely helpful. It’s actually interpreting the images themselves that’s been hit and miss.
 So I decided to put real evidence behind that gut feel and built RadAIBench , an independent, blinded public benchmark comparing 8 frontier and medical AI models across 356 scans spanning X-ray, CT, and MRI, plus real-radiologist dictation.
 Strong on narrow checklists, broken on full CT reports
 When you give frontier models a narrow yes/no task, they can look genuinely impressive. On our limb X-ray fracture track, for instance, the top models catch around 90% of fractures , and on narrow CT checklists they score strongly on obvious fluid or cardiac findings like pleural effusion and cardiomegaly.
 The problem is that real radiology isn’t a six-item yes/no checklist. To test what those scores actually mean for clinical reporting, we took 70 paired Chest and Abdominal CTs (30 non-contrast Chest CTs and 40 Emergency Department Abdominal CTs), gave each frontier model 48 axial slices packed into 12 contact sheets at High reasoning effort (and also ran NVIDIA’s specialist native-3D model NV-Reason-CT directly on the full 3D volumes), and asked them to write a normal, full clinical CT report with zero access to the original report. An automated clinical judge (Claude Opus 5.5) then compared each draft against the original radiologist report for missed actionable findings, fabricated abnormalities, and wrong locations.
 Checklist AUC and reports without a major error
 The same 70 scans underpin both measures. AUC and percentages use different scales.
 6-finding checklist score (0–1) Full reports with zero major clinical errors (%) 
 GPT-6.3 Astra (High) 70/70 CT scans 
 Checklist AUC 

 0.860 
 No major error 

 18.6% 

 Claude Fable 5.2 (High) 70/70 CT scans 
 Checklist AUC 

 0.830 
 No major error 

 11.4% 

 GPT-6.2 Astra (High) 70/70 CT scans 
 Checklist AUC 

 0.827 
 No major error 

 10.0% 

 Gemini 4 Neon (High) 70/70 CT scans 
 Checklist AUC 

 0.794 
 No major error 

 7.1% 

 NV-Reason-CT (5B 3D) 70/70 CT scans, full 3D volume 
 No major error 

 4.3% 

 Major errors across 70 CT reports per model
 The judge compared drafts from 48-slice dense contact sheets (12 × 2×2) (and full 3D volumes for specialist CT models) with 30 CT-RATE and 40 Merlin reports.
 Model AUC (abdomen / chest) Scans Major Error Rate Missed Outside List False Findings Concordance 
 GPT-6.3 Astra (High) 0.900 / 0.819 70/70 81.4% 1.4 0.9 2.8 / 5 
 Claude Fable 5.2 (High) 0.889 / 0.770 70/70 88.6% 1.6 2.1 2.5 / 5 
 GPT-6.2 Astra (High) 0.830 / 0.824 70/70 90.0% 1.4 0.9 2.7 / 5 
 Gemini 4 Neon (High) 0.792 / 0.796 70/70 92.9% 1.8 1.6 2.3 / 5 
 NV-Reason-CT (5B 3D) — / — 70/70 95.7% 1.9 1.1 2.1 / 5 
 
 The drop-off was stark. Even for the strongest model we tested ( GPT-6.3 Astra ), only 13 out of 70 full CT reports came back without a major clinically actionable error ( 81.4% had at least one major error). The other frontier models fared even worse: 8 out of 70 clean for Claude Fable 5.2 (88.6% major errors), 7 out of 70 for GPT-6.2 Astra (90.0%), and 5 out of 70 for Gemini 4 Neon (92.9%). NVIDIA’s specialist 5B native-3D model NV-Reason-CT came in at 3 out of 70 clean (95.7% major errors: 3/30 on in-distribution chest CTs and 0/40 on external abdominal CTs) even with full 3D volumetric input. Across all five models, reports averaged roughly 1.4 to 1.9 missed actionable findings per scan outside the six-item checklist, alongside 0.9 to 2.1 false findings per scan.
 We also tested whether turning reasoning effort up from Low to High fixed the problem. It barely budged: GPT-6.3 Astra moved from 11 to 13 clean reports out of 70, while the other three frontier models didn’t improve at all. And this isn’t just a quirk of feeding 2D contact sheets to general-purpose models: in November 2026, Lo and colleagues published an independent audit in the American Journal of Roentgenology ( PMID 43084268 ) examining full reports from Stanford’s own native 3D abdominal CT foundation model (Merlin), and still found major clinically actionable errors in 62% of reports (31 of 50) , including missed metastases and bowel perforation.
 Even on narrow checklists, performance is patchy
 It’s worth being fair here: frontier models really are getting good at several narrow visual tasks, and across our six imaging tracks GPT-6.3 Astra now averages a strong overall score of 0.867 (with Google’s open-weight MedGemma 2 trailing at 0.660). Even within those narrow checklists, though, performance is still surprisingly patchy – strong on clear high-contrast findings like pleural effusion or cardiomegaly, yet barely above a coin flip on some basics like emphysema on Chest CT , which I’d personally expect a first-year radiology trainee to pick up straight away.
 Emphysema on 30 chest CTs
 The dashed line marks chance performance (AUC 0.50).
 GPT-6.2 Sol (High) 
 
 0.665 
 Claude Opus 5.5 (High) 
 
 0.655 
 Claude Sonnet 5.5 (High) 
 
 0.646 
 GPT-6.2 Astra (High) 
 
 0.640 
 Claude Fable 5.2 (High) 
 
 0.633 
 GPT-6.3 Astra (High) 
 
 0.624 
 MedGemma 2 26B MoE (Thinking) 
 
 0.543 
 Gemini 4 Neon (High) 
 
 0.515 

 Real-world dictation shows the same gap
 We saw a similar story when we benchmarked 7 speech-to-text engines on radiology dictation – scoring them not just on generic Word Error Rate, but on clinical safety errors like laterality swaps, negation flips, spinal level errors, and measurement mistakes. On 120 clean synthetic dictations, the top engines looked near-flawless; on 42 real, de-identified MSK radiologist dictations with natural pauses and self-corrections, clinical error rates jumped 10 to 20× across every single engine.
 Dictation Reality Check: Clinical Errors per 100 Clinical Tokens (Lower is Better)
 Clean studio-style synthetic audio vs. 42 real de-identified MSK radiologist dictations with natural PACS pauses and self-corrections.
 Synthetic v2 (120 reports) Real clinician voice (42 reports) 
 Gemini 4 Neon (Audio) 22.2× jump on real voice 
 Synthetic (120) 

 0.61 
 Real voice (42) 

 13.54 

 AssemblyAI Universal-3 Pro Medical 5.8× jump on real voice 
 Synthetic (120) 

 2.36 
 Real voice (42) 

 13.70 

 Gemini Transcribe 1 13.9× jump on real voice 
 Synthetic (120) 

 1.11 
 Real voice (42) 

 15.43 

 OpenAI GPT Transcribe 12.6× jump on real voice 
 Synthetic (120) 

 1.38 
 Real voice (42) 

 17.32 

 Google MedASR (105M) 2.8× jump on real voice 
 Synthetic (120) 

 6.58 
 Real voice (42) 

 18.58 

 Groq Whisper Large v3 Turbo 2.9× jump on real voice 
 Synthetic (120) 

 7.62 
 Real voice (42) 

 22.05 

 Deepgram Nova-3 Medical 3.3× jump on real voice 
 Synthetic (120) 

 6.82 
 Real voice (42) 

 22.52 

 Radiology Dictation: Real Clinician Voice (42 Reports) vs. Synthetic v2 (120 Reports)
 Clinical errors per 100 clinical tokens (lower is better). Breakdown shows laterality swaps / negation flips / measurement-unit errors on real voice.
 # Model Real Voice Err/100 ↓ Synthetic Err/100 ↓ Real WER ↓ Lat / Neg / Meas 
 1 Gemini 4 Neon (Audio) 13.54 0.61 8.8% 16 / 17 / 46 
 2 AssemblyAI Universal-3 Pro Medical 13.70 2.36 9.9% 15 / 15 / 46 
 3 Gemini Transcribe 1 15.43 1.11 10.7% 16 / 22 / 47 
 4 OpenAI GPT Transcribe 17.32 1.38 11.5% 33 / 21 / 48 
 5 Google MedASR (105M) 18.58 6.58 15.1% 21 / 19 / 71 
 6 Groq Whisper Large v3 Turbo 22.05 7.62 22.2% 37 / 17 / 71 
 7 Deepgram Nova-3 Medical 22.52 6.82 13.9% 25 / 19 / 88 
 
 Why text-based medicine is miles ahead of imaging right now
 For a decade, the conventional wisdom has been that radiology is the medical specialty most prone to immediate AI disruption. Looking at how these models actually behave in day-to-day clinical work – and in our benchmark – I’d argue the opposite is true right now. Frontier AI is already remarkably strong at text-heavy medical tasks like GP and physician reasoning, synthesising histories, drafting notes, and suggesting differentials once a clinician describes what they see. Genuine visual scan interpretation is improving fast, and it’s already useful for narrow triage and workflow tools, but it is still a long way off safe, standalone reporting.
 
 Limitations
 Feeding 48 axial slices as contact sheets isn’t the same as a radiologist scrolling a full 3D PACS volume with priors and clinical history – slice gaps can legitimately explain some missed small lesions, though they don’t explain fabricated findings (and Lo et al. still saw 62% major errors with a native 3D model). Automated judging against original clinical reports isn’t infallible either, and our per-track sample sizes (30 to 120 scans) are moderate rather than multi-centre hospital trials.
 Radiologists aren’t out of a job just yet – I’ll keep updating the leaderboard as new models drop, and we’ll see how fast that changes. You can also read our companion deep dive on why MedGemma 2 still trails frontier models .

## HN discussion highlights (item 50917761, 126pts)

radaibench (50917761) pts=126 n_comments=None =====
[mbekhit] Ten years after Geoffrey Hinton told the world we should stop training radiologists, someone still asks me almost every week whether AI is about to put radiologists out of business – usually pointing to headlines claiming AI now matches or beats doctors on scans. Yet when you actually talk to working radiologists, the feel is that it's still really off the mark. To be honest, when I ask frontier AI non-image medical questions (GP and physician stuff) – or describe findings from a scan and ask for differentials – I'
[xelananv] It's a little unfair to stock, unannealed LLMs for this. Performance would improve by a lot if they were trained for this specifically, and I doubt Astra and such were.
[vld_chk] Correct me if I’m wrong, but typically when we speak about “AI” and “radiology” we mean a specialized non-LLM models which are explicitly trained for this purpose, and IIRC showed good results in the past. I haven’t heard of “let’s ask chatGPT to find a tumor” and not quite sure what this benchmark tells us in this regard.
[varispeed] "AI fails" is like saying liquid doesn't make you drunk and then later you discover only water was being used. What AI? There is big difference between GPT-2 and GPT-6.3 Astra
[origini] Thats not comparing real AI models which are deployed in clinics. So whats the idea of this blog article? It also doesn't compare the quality of Radiologists either. So what motivated the author to create this and make more misstakes in a second on how?
[sedan_baklazhan] Imagine this: - No more radiologists are being trained - Then, some kind of a disaster hits AI data centers (imagine downtime, energy issues, drones, ongoing war, or whatever). - Then, an entire country is left without radiology diagnostics - a basic part of medicine since early 20 century. With likely no means at all to restore it quickly. Wow.
[zarzavat] It's a problem of incentives. Big labs don't have incentive to put serious effort into training for this task, because it's a dead end task. How many tokens are radiologists buying? Even if the entire world's radiologists were replaced by AI, the labs would hardly even notice the impact. Models will continue to get better at radiology because of the models' improving general intelligence.
[OhNoNotAgain_99] no specialized AI's were used, on the other hand people claim a lot about the latest AI models. Doctors should not confuse hype and marketing, and believe the newest models can do it all. In the work i do, Astra for example is the poorest model i've ever seen so far. But for games and presentations it might look 'cool'.
[rscho] "Stop training car mechanics! Computers can know what's wrong with your car much better than them."
[MrBuddyCasino] "Is this radiology's Deep Blue moment? I tested GPT-6.3 Astra on our hardest set of radiology images. It got all 20 cases right, the first model we've tested to do that. It also beat all 230 radiologists who took the same test."  https://x.com/elietoubiana/status/2131530157823594789
[neomantra] I got an MRI last week; I complained on another topic that the fax-queue took 48 hours.  Then it took 4 days for my doctor to get the result, although I got the result in 18 hours.  But I could only drop one of many JPGs and the single PDF into MyChart. "Fucking bullshit", I thought.  I looked at proper export and it was .DCM files, not .JPG.  What's DCM?   Oh wow DICOM, Digital Imaging and Communications in Medicine. I make Gloss, a multi-media viewer and ntpicture and nt3d.   If I can decode DICOM support, then I
[XenophileJKO] I have so many questions and a lot of scepticism on this one. 1. Highest reasoning was not tested. 2. Judging of the reports was done by Opus 5.5 (if I read that right). Do we have human baseline error rate using the same evaluation prompt? Said that they used Claude code, codex etc... what tools did they allow? How did they define the task? What were the specific failures? When I don't see these things my skeptical nature is primed.
[loorke] I'm impressed that general-purpose LLM models can generate sensible results, although completely suboptimal. Now I'm wondering about 2 things:
1. Can in theory advancement of general-purpose models make specialized analytical CNNs like Diagnocat or OverJet obsolete?
2. Why he claims "AI fails" without considering specialized CNNs like the ones above?
