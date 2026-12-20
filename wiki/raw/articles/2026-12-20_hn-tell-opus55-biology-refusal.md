---
title: "Tell HN: Opus 5.5 refuses biology-adjacent code"
date: 2026-12-20
type: article
source: https://news.ycombinator.com/item?id=50968353
fetched: 2026-12-20
sha256: 4cadc9aaf3704eb425b6d270e7cba437f1f88e739329db95560fc4865ed98e97
---
Tell HN: Opus 5.5 refuses to work on any "biology-adjacent" code. Community reports on Claude refusal behavior for biology-related code work.

## HN discussion highlights (item 50968353, 1528pts)

[rfgplk] Known. Anthropics models just hard deny anything bio related. My best bet is that it's the easiest way for them to get public perception points since (my guess) is that the overwhelming % of their userbase purely uses Claude for coding and thus wouldn't get hit by these safeguards.

[0_____0] I'm a bit baffled by how many people are up in arms about the safeguards. Surely a full half of hn users aren't doing ML or bio research? I've only ever hit a safeguard once and that was when I asked to think through methods for stratospheric aerosol injection on a lark. Edit: I'm so sorry everyone Anthropic are stealing the world's information and then pulling up the ladder please stop hitting me

[DonsDiscountGas] I do bio related things and I find refusals to be rare (though they do happen). Fable 5 was completely unusable, Fable5.1 is okay and 5.2 I don't use too often for budget reasons (also it's not obviously better than Opus). That said it seems to vary a lot within bio specialty, I'm not doubting OPs story.

[dev_l1x_be] I use these $$$ LLMs for coding but looking for an exit. I cannot get them to review their own code for security bugs.

[f6v] I'm not going to share the transcript, but I can say that Opus refused to code review DeepSeek implementation of Fable-written plan. This points to Opus being specifically overturned for some reason. Maybe it's easier to deceive than Fable, so they blanket ban all bio.

[misnome] I mean when they first rolled out these "safeguards" it pretty infamously would hit the refusal by asking "What are mitochondria".

[epistasis] Not the author, but here's what I hit yesterday: > Me: are there any public databases of TCR sequences from cancer patients? > Claude: Sorry, I can't finish this answer here, so I'll stop rather than give you a partial list of TCR databases. If it seems like a mistake, you can flag it with the thumbs-down button. This is a not-uncommon data modality so I just wanted a basic overview of the latest, not having checked in half a decade for such databases. Really basic, safe stuff gets flagged. Anth

[jghn] I work in the biomedical software field and transcripts aren't necessary. Just something as simple as asking it to do a code review, since PRs are often dealing with biological facts it commonly gets flagged during the review and I get told it can't proceed.

[thrill] yeah it's gotten pretty useless for anything more than an assistant. Brain the size of a planet and it's only good for misleading you.

[ferrum_vox] Anthropic is playing dirty, I would not be doing any real research on their models for fear they take your research, crunch it with model 7 and reroute you to 2 year old model.

[f6v] Well, it's a fair concern. But our data is mostly first of its kind where we get unique samples and it takes years to assemble a full dataset. Even if an AI company wanted to steal the results, it means nothing without our proprietary data (because you need to attach the raw data to any result you publish).

[rcr-anti] I work AI IT at an R1 and help our researchers with AI tooling. Claude has been unusable for our bio or chem folks since Fable 5. It's random, sometimes it works sometimes it doesn't, and depends on the field, but the unreliability is the real issue. Technically there's a certified researcher thing that's supposed to lift bio/chem safeguards, but it's for show and is practically a black hole. OpenAI mostly works unless it's literally CBRN weapon related. Some like Gemini, but it's a taste thing.

[barbariangrunge] Ive been using opus 5.5 to gather clinical trial data and sort of do meta analyses on the results. No problems for me. I wonder where the line is By the way, it makes so many mistakes that i have to manually read the papers and correct mistakes and misinterpretations along the way constantly. It is terrible at this task

[diogofonseca] Blanket refusals hurt exactly the legit researchers like you who just need tooling help - the guardrails land on the wrong people.

[arcanemachiner] > Turned out the commit messages were included in the system prompt and a message containing "oncolytic virus" triggered it every time on any input. I believe this was part of their futile attempt to ban OpenClaw users.

[zmmmmm] > Turned out the commit messages were included in the system prompt I think this kind of statefulness accounts for a lot more of it than people realise. There are so many reports of "it was working fine until X date and then it suddenly stopped" - but they are all inconsistent about the date. Whether it's tools, memories, skills etc that are doing it, or some threshold tipping point of all of them together that gets breached, I think many people basically operate under some threshold until they 

[puppycodes] The fact that they aren't refunding you for a product they sold you then decided to nerf halfway through your paid subscription should really be part of consumer protection law.
