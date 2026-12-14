---
title: "A 1.1-trillion-parameter AI on a $499 laptop, completely offline"
source: "The Burritt Center"
url: "https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/"
article_date: "2026-12-14"
fetched: "2026-12-14"
type: clipping
hn_item: 50868221
sha256: 58212766851add78ccbc95ac7dbf56310d79d159c5134a50120e24ad6364a7d6
---

# A 1.1-trillion-parameter AI on a $499 laptop, completely offline

Source: The Burritt Center
URL: https://burrittcenter.com/insights/ergo-on-a-16gb-laptop/
HN discussion: https://news.ycombinator.com/item?id=50868221 (86 points)
Fetched: 2026-12-14

---

## Article text (stripped HTML)

A 1.1-trillion-parameter AI on a $499 laptop, completely offline | The Burritt Center 

 Now taking Version 4 orders. Studio $95 · Pro $295 . Current orders ship January 4, 2027. Compare editions 

 The Burritt Center 

 Home 
 
 Products ▾ 
 
 Burritt AI Studio 
 Burritt AI Studio Pro 

 Executive Retainer 
 Insights 
 About 
 Contact 

 ← All Insights 
 
 Engineering Brief · AI Inference Optimization

 A 1.1-trillion-parameter AI on a $499 laptop, completely offline

 Ken Rheingans · December 10, 2026 

 A first

 This laptop normally sells for $699. I bought it new on sale at Costco for $499 on December 7, 2026: an
 Acer Aspire Go 15 with 16 GB of memory and a four-core AMD Ryzen 5 processor. I adapted my streaming engine to it and ran
 Amazon’s 1.1-trillion-parameter Ergo model, a 622 GB build, entirely offline on it, using the processor only. No internet.
 No cloud. As of December 9, 2026, I believe this is the first CPU-only execution of Ergo on any computer with 16 GB
 of RAM . The model is used exactly as Amazon published it, with its four-bit (MXFP4) expert weights and no further
 quantization or pruning: nothing cut, nothing shrunk.

 View PDF 
 Download PDF 

 Contents 1. Why go to all this trouble? Privacy and self-reliance 
 2. How a 622 GB model runs in 16 GB of memory 
 3. How long it takes, and why that is acceptable 
 4. The computer 
 5. Measured results 
 6. The internal drive: slower than expected 
 7. The engine behind it 
 8. About me 

 1.1 T parameters: a frontier-class model of the kind that usually lives in data centers 

 622 GB model on disk: about 36 times the laptop’s memory 

 16 GB of memory and 4 processor cores; the graphics are not used 

 $499 at Costco, on sale (regularly $699) 

 100% offline: no network, no account, no cloud 

 ≈ 90 min for a one-page expert answer 

 3 drives read together at about 3.7 GB/s 

 126 reader threads working up to 3 layers ahead of the processor 

 1 Why go to all this trouble? Privacy and self-reliance

 This is not a setup for agentic workflows or “vibe coding”. Those make hundreds of fast model calls in a
loop and need answers in seconds. My intended use is the opposite: one hard question, answered by a frontier-class
model, on a machine you own . There are two reasons to want that.

 Privacy

 Your question never leaves the room

 The laptop is air-gapped. There is no network, no account and no cloud. Nothing is sent anywhere, so there is nothing
 to leak, log or hand over.

 Self-reliance

 It works when the internet doesn’t

 Because it needs nothing from the internet, it keeps working when everything else stops, and a small battery and a
 folding solar panel can keep it running.

 Privacy: some questions should never leave the room

 An online AI service sees every question you type and every document you paste in. For most questions that doesn’t matter.
For some it matters a great deal:

 A lawyer with a case
 Client facts, strategy and privileged documents, reviewed by a frontier-class
 model without being uploaded to anyone’s servers.

 A homeschooling parent with a child’s lessons
 Lesson plans, a child’s work and where they are
 struggling stay in the family, on the family’s own computer.

 An executive with a decision
 An acquisition, a reorganization or a new product that no one can
 know about yet, thought through before it is announced.

 On this laptop the question, the documents and the answer stay on the machine. And with attackers now using AI to break
into computers, the safest computer is one the internet can’t reach : an air-gapped laptop has nothing for an
attacker to reach.

 Self-reliance: ready when the internet is down

 A hurricane. A solar storm. A cyberattack. Any one of them could take the internet down for days, or weeks.

 Today, when something breaks, we look it up on YouTube. With the internet down, there are no how-to videos. And when cell
service goes down too, you can’t even call a friend for advice. An offline frontier-class model still answers questions like
these:

 The furnace won’t start. What do I check?

 The car won’t start. What should I try?

 The power has been out for two days. Is the food in the freezer still safe?

 These are the moments you want the best answer you can get, and you’re willing to wait for it.

 Running on sunlight

 Under full load this laptop draws about 44 watts of electricity. That is little enough for a small portable power station and a folding solar panel the size of a book. As an
example, here is the setup I bought: a Jackery Explorer 300 v2 power station (288 Wh battery) and a
 Jackery SolarSaga 40 Air panel (40 W rated, folds to the size of a book, 0.9 kg / about 2 lb).

 Figure 1. From sunlight to an expert answer. The panel output is assumed at half its 40 W rating, to allow
 for clouds, sun angle and heat. 
 Enlarge figure 1 
 
 Scroll horizontally to read the full table.

 Step Figure 

 Laptop under full load ≈ 44 W 

 Energy for one one-page expert answer (44 W × 90 minutes) ≈ 66 Wh 

 With about 10 % charging loss and 10 % inverter loss, energy to collect ≈ 81 Wh 

 Panel at half its rating (40 W × 50 %) 20 W 

 Sun needed per expert answer (81 Wh ÷ 20 W) ≈ 4 hours 

 One full charge of the 288 Wh power station 3+ expert answers 

 A bigger solar setup delivering about 100 W in real sun under 1 hour 

 Private when the internet is up. Ready when it’s down. 

 2 How a 622 GB model runs in 16 GB of memory

 The model is 36 times larger than the memory, so it can’t even be loaded. Models this size usually live in data centers. The
engine gets around that with four ideas.

 Stream it, don’t load it. The model is read from the drives while it runs, from three drives at once, at
 nearly four gigabytes a second. Only a small working part of the model is in memory at any moment.

 Read ahead of the processor. 126 reader threads fetch data before the processor needs it, up to three
 layers ahead of the calculation, so the data for the next layers is already arriving while the current one is computed.

 Read only what each step needs. Ergo is a mixture-of-experts model: in each layer, each step consults
 only 8 of the 256 experts. The engine reads just those, about 3 % of the expert weights for each token, and leaves the rest on
 the drives.

 Several words per pass. A pass over a model this size is expensive. A small helper model guesses the
 next few words, and Ergo checks them all in a single pass, keeping only the words it would have written itself (Figure 3).
 Ergo still chooses every word, so the answer is the same; it arrives faster.

 Nothing is cut and nothing is shrunk. Ergo runs exactly as it was published. All of the speed comes from
how the engine reads and schedules the model, not from changing it.

 Figure 2. The engine in outline. Reader threads on three drives work ahead of the processor and keep a
 small working part of the model in memory; the processor works through the model layer by layer. Everything happens on the
 laptop. 
 Enlarge figure 2 

 Figure 3. The helper (draft) model at work. It guesses the next words cheaply; one expensive pass of Ergo checks all the
 guesses at once and keeps those it agrees with, plus its own word at the first difference. 
 Enlarge figure 3 
 
 3 How long it takes, and why that is acceptable

 It’s not instant.

 A one-page expert answer takes about 90 minutes: a 473-word, college-level explanation of photosynthesis
 took 93 minutes from the question to the last word.

 Estimate: reviewing a 10-page legal document and writing a two-page analysis of it would take an
 estimated 5 to 6 hours on this laptop, based on the measured reading and writing speeds.

 Other computers will run it much faster , including older, used ones with more memory and slightly faster
processors. In an earlier test, a Dell Precision 7540 laptop introduced in 2019, with a six-core Intel Core i7-9850H and 128 GB of
memory, ran the same model offline at 0.79 output tokens per second , about 3.7 times this laptop’s 0.21 on a
comparable translation request.

 For the questions that matter most, a slow answer is acceptable.
But an answer that leaks is not.

 4 The computer

 Scroll horizontally to read the full table.

 Laptop Acer Aspire Go 15 (AG15-21PT), Steam Blue, regularly $699, bought new on sale at Costco for $499 (December 7, 2026); Windows 11, on mains power and a cooling pad 

 Processor AMD Ryzen 5, 4 cores / 8 threads (Zen 2 architecture); the graphics are not used 

 Memory 16 GB LPDDR5 (15.2 GB visible to Windows) 

 Drives Internal: Micron 2500 1 TB NVMe. External: two SSK 1 TB portable SSDs on USB. Each holds a
 copy of the model. 

 Model Amazon Ergo, 1.1 T parameters, about 55 B active per token, 64 layers, 256 experts in each of 63 of them;
 a publicly available 622 GB build (routed experts at 4 bits, the rest at 16 bits), used unmodified 

 Engine The Burritt Center’s proprietary streaming, multi-drive, read-ahead inference engine (research build) 

 5 Measured results

 All runs: thinking off, the same deterministic settings, answers checked to be identical between engine changes.

 Scroll horizontally to read the full table.

 Request Output speed First text Total 

 Translation, 170-token prompt, 84-token answer 0.211 tok/s 199 s 9 min 51 s 

 Free writing, 60-token prompt, 48-token answer 0.177 tok/s 96 s 6 min 2 s 

 One-page HTML explanation of photosynthesis, 580-token answer 0.148 tok/s 174 s 68 min 

 One-page college-level explanation of photosynthesis in plain text, 596-token answer (473 words) 0.109 tok/s 141 s 93 min 

 Short burst (24 tokens) 0.248 tok/s - - 

 6 The internal drive: slower than expected

 The internal Micron 2500 is a PCIe Gen 4 drive, and I expected about 3 GB/s from it. It reads at 1.75 GB/s .
The reason is the laptop, not the drive: Windows reports the drive’s link as PCIe Gen 3 with 2 lanes , while the
drive supports Gen 4 with 4 lanes. 1.75 GB/s is the practical ceiling of that link, so a faster SSD would not help in this laptop.
This is why the two USB drives mattered so much: together the three drives deliver about 3.7 GB/s.

 Why the internal drive slowed on long runs

 During our long runs, the laptop’s built-in drive sometimes dropped to about a third of its normal reading speed after half
an hour to an hour of continuous heavy reading. The drive itself, not the computer, caused this. It is a high-capacity consumer
drive of a common type (QLC flash with no memory cache of its own), and drives of this type do internal maintenance in the
background, normally while the computer is idle. When a drive like this is kept fully busy for a long stretch, it can’t put that
maintenance off any longer and does it while still answering requests, so every read slows down.

 We ruled out heat, the processor and our own software: a cooling pad made no difference, the reported temperature stayed
normal, and restarting the engine didn’t restore the speed. What did restore it was rest. Full speed came back after 15 to 25
minutes of light use or an idle night, and after an overnight rest the drive ran a full hour without slowing at all. The two
external drives were not affected.

 7 The engine behind it

 This streaming, multi-drive, read-ahead inference engine runs frontier-class AI on consumer PCs. It is a
proprietary Burritt Center engine, and it is at the core of some of our newest, most advanced consumer products.

 Learn more at www.BurrittCenter.com 

 8 About me

 I’m Ken Rheingans, the solo developer and creator of the offline AI products of The Burritt Center, LLC. I draw on 50 years of
experience building software and making it run efficiently. This work is about making the largest AI models usable on
computers people already own, completely offline.

 Built in Wisconsin, not Silicon Valley.

 © 2026 The Burritt Center, LLC.

 The Burritt Center 
 The Offline AI Experts. Private, offline AI products and consulting.

 Founded 2017. Built in southeast Wisconsin.

 Company 
 About 
 Executive Retainer 
 Insights 
 Contact 
 Privacy 

 Contact 
 ken@burrittcenter.com 
 Sullivan, Wisconsin 
 LinkedIn 

 © 2026 The Burritt Center, LLC. All rights reserved. 
 Built in Wisconsin. Not Silicon Valley. Both Studio editions are one-time purchases with a 14-day money-back guarantee.

## HN discussion highlights

# ergo-laptop (item 50868221, 86p, 14c)

[hjkloinxbdj] I recently did the same for qwen. TLDR: it was never about executions. SIMD and instructions fusions will get you the quite good matmul operations. But it was always about how much memory you have.

[dadado] I'm running an oblit Qwen4 35B-A3B at Q4 on a small 64 GB Strix Halo (AMD Ryzen AI Max+ 395). It gives full 262k context and peaks at 51 GiB. Half (131k) at 46 GiB. Halving the context gives back only 5.

[syntaxing] Worth noting that Qwen4 adopted QSA (Qwen spare attention) that shares a lot of the idea as deepseek flash which drastically reduced the memory load from the kv cache

[syntaxing] Fun idea. One thing to note is that Burritt Centers whole business seems to be shipping SSDs with a SSD streaming inference engine which is an interesting (and noble) idea. But unsure how viable it is given llama cpp just released SSD streaming https://llama.app/docs/moe-cache

[cyanydeez] Almost every dedicated inference engine runs circles around llama. It takes them quite awhile to adopt per-platform theoretical-approaching max performance.

[syntaxing] While I agree, they’re only shipping the SSD cache part? They’re not shipping any custom kernel for specific hardware from what I can see.

[iamjackg] I often think about what single piece of technology I would want to have with me if I suddenly got sent hundreds of years in the past. For a while it was a smartphone with a solar charger and an offline copy of Wikipedia. The idea that you can now theoretically bring a single laptop with you and have this level of knowledge and 1-on-1 dedicated help changes things. It's obviously a completely fictional and ridiculous setup, but in that situation I would gladly wait 90 minutes for an answer.

[mrtesthah] I don’t know why people seem to think modern electronics would be a good idea to have in a world without any means to service them. Eventually the machine will die and you’ll lose access to all your data. I’d just bring an actual encyclopedia, printed with archival ink on archival paper.

[killingtime74] rather than wait 93 minutes I could write my own essay much faster with an offline copy of Wikipedia

[CamperBob2] Sounds like a good way to find yourself on the losing end of a witch trial. That's probably true for any date prior to 2000, frankly...

[Aerroon] The thing is that automated tools don't always have to be fast if they're cheap enough. I suspect that this won't be cheap enough for how much slower it is though.

[mrbonner] This page is peak AI slop “ Nothing is sent anywhere, so there is nothing to leak” and the Mermaid diagrams. Let me save you time: 0.11 tok/s.

[saaaaaam] The AI tics make me not believe or trust anything this wall of synthetic text says. “Built in Wisconsin, not Silicon Valley.” Ok, whatever, Claude.

[dmitrygr] > This streaming, multi-drive, read-ahead inference engine runs frontier-class AI on consumer PCs. It is a proprietary Burritt Center engine, and it is at the core of some of our newest, most advanced consumer products. Submarine ad
