---
title: "Now It Can Be Told (Anthropic lattice paper title leak)"
type: article
source: https://scottaaronson.blog/?p=10405
hn: https://news.ycombinator.com/item?id=50701252
points: 558
fetched: 2026-12-02
sha256: 1252e450846f27f6c5a2efca66bcd6a012d0c302d12fc10bd4685a5033b66d2a
---

# Now It Can Be Told (Anthropic lattice paper title leak)

Shtetl-Optimized » Blog Archive » Now It Can Be Told 

 Shtetl-Optimized 
 The Blog of Scott Aaronson If you take nothing else from this blog: quantum computers won't solve hard problems instantly by just trying all solutions in parallel. 
 Also, please read Zvi Mowshowitz's masterpiece on how to fix K-12 education! --> 

 « Every call 

 Now It Can Be Told 

 So, it appears that Anthropic is going to imminently release a paper entitled “Quasi-Polynomial Quantum Algorithms for Integral Lattices and Module Lattices of Small Rank Over Power-of-Two Cyclotomic Rings.” What happened was that a cryptocurrency executive named Charles Hoskinson tweeted a cryptographic hash of the paper title, as a way of committing to it (and proving later that he knew it) without revealing it. But then, extremely amusingly, Michael DeBono used Gemini and Fable to decrypt the title , basically just by guessing every plausible thing it could be. In any case it looks like Anthropic will make a public announcement later today . 

 Important Update (evening of Nov. 30): Anthropic has finally released its paper on this ; see also here for an initial assessment from the Cryptography Incident Review Group (CIRG) that Anthropic briefed, and here for very helpful commentary from Chris Peikert. 

 The most important new piece of information is that, even while the scaling of the attack is n O(log n) (where n is the “structure degree”) for any fixed lattice rank r, it’s also exponential in poly(r). Thus, while this is a much better scaling with n than was previously known or expected, and than we know how to achieve classically, the effect on RingLWE- and ModuleLWE-based encryption might strongly depend on whether or not the rank dependence can be improved. Thanks also to the commenters who pointed this out! 

 [On the other hand, Noah Stephens-Davidowitz points out in my comment section that the NIST standard ML-KEM-512 uses only r=2—so in that case, the new attack is considered to be impractical “merely” because the constant factors are galactic. Personally, I’m deeply uncomfortable with any cryptosystem whose security rests only on constant factors, rather than on the hypothesis that any attack takes time that scales exponentially with some parameter, and that parameter being sufficiently large. As I noted before, astronomical constants can be and often are astronomically improved.] 

 With hindsight, while I don’t regret answering my readers’ requests to help them through an informational void, by relaying what I was hearing from cryptographic experts as faithfully as I could without violating confidences, I do regret how that informational void caused me to miss key technical points such as the exponential dependence on rank. 

 One lesson that I think we’ve clearly learned, from this along with previous disclosures of AI math breakthroughs, is that it’s best either just to publicly disclose all details of a breakthrough right away (assuming that, as in this case, there’s no imminent risk to any deployed cryptography), or else to work with a tiny number of outside experts (say, at most three) who are sworn to absolute secrecy. What doesn’t work is to let the breakthrough become an open secret in a whole research community for weeks, spread via rumor mill and/or tiny drips of public information (like talk schedules and “teaser” statements), while still expecting all the experts to refrain from sharing what they know with the public. 

 The above update already supersedes some of what’s in the following section of this post , which however I’ll leave up for “historical completeness,” with modifications noted. 

 For cryptographers, the paper title is pretty self-explanatory, but for those tuning in from home: the upshot is that some of the main forms of “post-quantum” cryptography that people had been switching to, on the advice of standards bodies like NIST, are not fully “post-quantum” at all. Specifically, assuming (as I henceforth will) that the claimed result is correct, the structured lattice problems called RingLWE and ModuleLWE can no longer be considered quantumly hard in an asymptotic sense [ added: at least, not in the low-rank case]. The AI discovered a quasipolynomial (meaning, n polylog(n) ) time quantum algorithm to solve these problems, albeit one whose constants are apparently bad enough to render it impractical, even supposing you had a scalable quantum computer capable of running (e.g.) Shor’s factoring algorithm. But constants can be and very often are improved! 

 One possibility is that this will force the field of post-quantum crypto to fall back on stuff like generic LWE and lattice problems, which are apparently still standing, but which the practical people don’t like because they require larger key sizes. When NIST finalized its standards based on stuff like RingLWE and ModuleLWE in 2022, I remember asking people: why dance on the ledge? why not just accept the friggin’ larger key sizes, in exchange for a less structured lattice problem that’s less likely to admit some clever algorithm? And I never got an answer that fully made sense to me. 

 Anyway, as I tried to explain to everyone last week, this is a major development in cryptanalysis, but not an imminent danger to current encryption: firstly because the attack needs a quantum computer, secondly because of the huge constants, [ added: thirdly because of the exponential dependence on rank], and fourthly because these ModuleLWE-based systems apparently aren’t used in isolation even when they’re currently used. If the labs are sitting on any imminent dangers to current encryption, then I have no specific information about that—just a huge number of rumors whose chain of custody I can’t trace but that I can’t entirely dismiss, given that we now live in an unprecedented time where decades of mathematical research happen in weeks. 

 As a quantum computing theorist, of course what I care about most is to understand how the new algorithm works—it must represent a significant advance in quantum algorithms in general. But we won’t know that until Anthropic releases the paper [ added: which they did]! Given the lack of any imminent threat, I confess that I don’t understand why they didn’t just release the paper once the rumors started circulating. 

 Finally, this cat is now out of the bag, and I’m not the one who released it! My crime was basically that I refused to lie when asked directly about the subject by commenters on this blog—that I followed the exact same approach I consistently have in 21 years of blogging, namely “just answer every question I’m asked as openly and honestly as it’s possible for me to answer it, no matter how much I’m mocked and condemned on Twitter.” 

 So “yes,” I said, “I have heard meowing from the bag. I’m almost certain that a cat is in there. I’ve also heard many rumors that venomous snakes and live Ebola are in the bag as well, and I can’t dismiss those rumors, but I also don’t know how much to credit them.” 

 For this, the Financial Times called my post “very annoying.” Hundreds on Twitter and other social media called me an irresponsible rumor-mongerer, a bullshitter, an attention whore, and I don’t remember what else. Someone named Bull Meechum demanded that UT Austin fire me for “peddling in rumors”—because, you see, I had spread the lie that classical computers that deal with 0s or 1s only could possibly threaten cryptography, hiding the obvious fact that only a quantum computer that processes 0s and 1s simultaneously could do so (this guy turns out to be a D-Wave investor). One guy, whose Twitter is full of classical antisemitism, responded to the discussion by asking Grok “Is Scott Aaronson Jewish?” (he needed AI to tell him that??)—the idea, apparently, being that causing panic about cryptography is part of a sinister Hebraic plot. 

 Any of these people are welcome to apologize, now that it’s obvious that I was just telling the truth as best I could at the time, though I won’t hold my breath! 

 Update (Dec. 1): Over on Hacker News, a comment thread on this post branched off into a spirited debate about my blogging, temperament, and fundamental human worth. A few choice excerpts: 

 “Aaronson is a sort of tragic figure; he has the perfect intellect for the current moment, but absolutely the wrong temperament … What I mean is that temperamentally, he’s sort of a neurotic mess, fearful of the future, strongly affected by criticism even from random strangers, and easily riled up. I wish him well and I have always enjoyed his writing, but I fear he’s not in the best place mentally to meet the current moment.” 

 “I generally agree, but I wouldn’t blame him for this. Pretty much nobody is ready for that moment.” 

 “He’s bad at not feeding the trolls, and easy to get a rise out of, in a way that’s bad for his mental health. (He openly acknowledges this.)” 

 “100% agree, everything I read by him is sorta painful in a way. He writes as if his audience is a bunch of hostile detractors who are jeering at him and trying to tear him apart.” 

 “I’ve seen some of the hate mail he gets; like it or not, there are hostile detractors jeering at him.” 

 “What do you mean? I love his temperament. He seems to me one of the few old school nerds (for lack of a better term) in a sea of posers.” 

 “he seems to be the kind of person that can get worked up by being interpreted the wrong way or in poor faith, which you’re constantly bombarded with if you have any mainstream public exposure at all. if you’re at all an obsessive person getting any sort of spotlight can be absolutely crushing because lots of people just want to see you fail despite any facts or information you want to provide to prove them wrong. I struggled with this early on with the internet myself, and it’s the recipe for a very angry person if you can’t adapt” 

 “the problem is that it’s entirely asymmetrical… the hits come from a never ceasing pseudo-anonymous wave that will continue to hit you, even if you’re down, until you’re sufficiently irrelevant in the eyes of the many-faced ever-changing mob” 

 “Well, in my eyes, seeing him handle these attacks and remain himself is a positive example of what good and consistent character looks like.” 

 “There’s something fundamentally wrong with him. He can’t stop throwing fits on the Internet and then throwing another one when people make the thoroughly reasonable observation that he’s asking for it.” 

 “I mean, I don’t like his writing myself but it doesn’t especially seem like his readership is suffering from his outbursts.” 

 Follow 

 This entry was posted
 on Monday, November 30th, 2026 at 12:17 pm and is filed under AI , Complexity , Obviously I'm Not Defending Aaronson , Quantum , The Fate of Humanity .
 You can follow any responses to this entry through the RSS 2.0 feed.

 You can leave a response , or trackback from your own site.

 182 Responses to “Now It Can Be Told” 

 aravind Says:

 Comment #1 November 30th, 2026 at 12:31 pm 

 all i want for christmas is the HSP solved for nonabelian groups! if that’s even the method they’re using? presumably is some sorta dihedral coset problem unless i’m mistaken. 
 who knows maybe graph isomorphism is next. 

 david rabinowitz Says:

 Comment #2 November 30th, 2026 at 12:39 pm 

 I’m a nobody, but i thought the way you dealt with this was perfect, and with perfect humor 

 mbd2477 Says:

 Comment #3 November 30th, 2026 at 12:44 pm 

 Scott, how do you feel about being on the front page of the NY Post (at least online) thus morning even if somewhat misquoted – https://nypost.com/2026/11/30/us-news/ai-could-soon-lock-pick-much-of-the-internet-and-some-fear-its-already-happening/ 
 You’re famous now. I feel good about following this blog for well over a decade. I knew the rest of the world would finally catch on :). 

 Tu Says:

 Comment #4 November 30th, 2026 at 12:51 pm 

 “(this guy turns out to be a D-Wave investor).” 
 thank you for including this— on my lunch break and I literally laughed out loud. 
 keep going! 

 PH Says:

 Comment #5 November 30th, 2026 at 12:55 pm 

 >For this, the Financial Times called me “very annoying.” 
 from the linked article: 
>It’s a very annoying blog post. 

 John Doe Says:

 Comment #6 November 30th, 2026 at 12:58 pm 

 Complaining that other people consider vagueposting annoying is a strange victory lap. 

 math113math Says:

 Comment #7 November 30th, 2026 at 1:01 pm 

 To PH #4: Scott has this habit, likely downstream from his unique socialization, of taking these things to heart so much and being very sensitive to every additional bit of criticism of him anywhere (both on the internet and off it); you shouldn’t pay much attention to it, relatively-speaking he does get a ton of criticism (of course because he makes himself open enough to criticism). He’s a good guy at heart. 

 Alessandro Says:

 Comment #8 November 30th, 2026 at 1:04 pm 

 Unstructured lattices are one of the ways, but code-based cryptosystems can be another one. 
Sure, efficient code based cryptosystems use somehow structured codes (QC-MDPCs), but that appears to be less structure than ML-KEM and the like. 

 AR Says:

 Comment #9 November 30th, 2026 at 1:06 pm 

 > Charles Hoskinson, one of the many cryptographers briefed on this breakthrough, tweeted a cryptographic hash of the paper title 
 I’m frustrated by the entire discourse around this announcement. What’s the goal of posting a cryptographic hash of the paper title? 
 And this cryptographer tried to do a basic commitment without high entropy randomness? I.e., didn’t do H(salt, title) for random salt and reveal salt + title later? 
 Am I just getting old (doing crypto before bitcoin was a thing) and a curmudgeon yelling at clouds before I even turn 40? 

 Scott Says:

 Comment #10 November 30th, 2026 at 1:16 pm 

 PH #5: Thanks, fixed! 🙂 

 The Selph Says:

 Comment #11 November 30th, 2026 at 1:17 pm 

 “One guy, whose Twitter is full of classical antisemitism, responded to the discussion by asking Grok “Is Scott Aaronson Jewish?” (he needed AI to tell him that??)” 
 According to Google: 
 Yes, Aaronson is sometimes not a Jewish name, though it is most commonly a Jewish (Ashkenazic) patronymic surname meaning “son of Aaron”. 
• Scandinavian roots: Outside of Jewish families, the surname—especially in related spellings like Aronson, Aronsson, or Aronsen—can come from Swedish or Norwegian patronymic traditions meaning “son of Aron” (a common Scandinavian given name). 
• Spelling shifts: In the United States, families with Scandinavian names like Aronsson or Aronsen sometimes changed or anglicized their spelling over generations, leading to overlap with Aaronson or Aronson. 
• Notable example: U.S. soccer player Brenden Aaronson is a well-known example; his ancestry is Swedish (linked to Aronsson/Aronsen) rather than Jewish. 

 Scott Says:

 Comment #12 November 30th, 2026 at 1:17 pm 

 John Doe #6: So, rather than “vagueposting” — ie, telling my readers as much truth as I possibly could, in response to their questions — you would’ve preferred that I did like my colleagues, and not told the public anything at all? 

 Jeremy Kun Says:

 Comment #13 November 30th, 2026 at 1:20 pm 

 There are RLWE variants that don’t use power-of-two cyclotomic rings, though now it seems we should be less willing to think those are secure as well. 

 Collin Anderson Says:

 Comment #14 November 30th, 2026 at 1:25 pm 

 It opens up a “Harvest now, decrypt later” hole that many companies thought they closed by deploying Module-LWE Key Encapsulation Mechanism (ML-KEM). So now need to decide whether to accept the weakness or switch to a different algorithm. 

 B Says:

 Comment #15 November 30th, 2026 at 1:26 pm 

 >why not just accept the friggin’ larger key sizes, in exchange for a less structured lattice problem that’s less likely to admit some clever algorithm? 
 I mean the answer is boring, it’s inertia. Everything is specified to be only so big and formatted exactly in this way. Bigger keys and ciphertext means fragmenting and redefining things and the people at/contributing to the TF don’t want to have to redo a bunch of boring work. Work that then takes years to get into manufactured devices. Devices which then need to be replaced, meaning someone has to approve a huge IT expense which functionally maintains the status quo, except things run slightly slower. 
 It’s always a balancing act in cryptography and efficiency usually wins 

 Unforgeable Says:

 Comment #16 November 30th, 2026 at 1:26 pm 

 > Finally, this cat is now out of the bag, and I’m not the one who released it! My crime was basically that I refused to lie when asked directly about the subject by commenters on this blog—that I followed the exact same approach I consistently have in 21 years of blogging, namely “just answer every question I’m asked as openly and honestly as it’s possible for me to answer it, no matter how much I’m mocked and condemned on Twitter.” 
 > an irresponsible rumor-mongerer, a bullshitter, an attention whore, and I don’t remember what else. 
 Clearly what’s missing on this list is “disengenuous” becuase using one’s “supposed honesty” to shield against criticism for helping uppend established processes (academic or otherwise) with a for-profit company’s shareholder-value-boosting-larp is actually incredibly annoying. How much does Anthropic pay you to be this annoying Scott? 
 The results will be interesting notwithstanding. 

 Trevor Says:

 Comment #17 November 30th, 2026 at 1:27 pm 

 I think you’re paying too much attention to the trolls on Twitter. I’ve been accused of being both an “apologist for Israel” and a “white supremacist” by idiots there, but I still visit the site, because, if you can ignore the idiots, there’s interesting discussion that happens there. 

 piyo Says:

 Comment #18 November 30th, 2026 at 1:28 pm 

 I mean, you do mingle things like the statements below in with your posts, though, no? I’m not even really criticizing you, exactly, or justifying silly responses, but can you imagine why this might result in some backlash? 
 “Let me be clear: for those of my readers who celebrate, I believe that tomorrow would be a superb Thanksgiving to spend some quality time with your kids and parents and siblings and old friends. 
 Right now—this past week—is very much like I would’ve always imagined the beginning of an AI singularity to look and feel like. I just hope we’ll get lucky, and it will “merely” be a singularity for our little corner of the world that involves hard math problems. 
 At some point at dinner last night, Dana had a sneezing fit. So I said to her, I hope it isn’t a swarm of nanobots that’s come to infect us! But if it is, then I hope it’s the friendly kind, the kind that will usher us all into an AI utopia.” 

 Zero knowledge grad student Says:

 Comment #19 November 30th, 2026 at 1:30 pm 

 Personally I’m very happy that the first bomb detonated is “only” RingLWE and ModuleLWE. I also think an important question is how these proofs should be released. 
 Should the AI companies really release such cryptographic proofs out in the open for anyone to see, or should they just announce the result, or give a zero knowledge proof? 
 The zero knowledge proof seems particularly attractive to me. Unlike the usual problem, you cannot really look at an LLMs prior work to make inferences of what the proof strategy likely is. However, a zero knowledge proof probably indicates that competitive LLMs can solve the problem as well if you throw enough compute at it. 

 Levad Says:

 Comment #20 November 30th, 2026 at 1:35 pm 

 > My crime was basically that I refused to lie when asked directly about the subject by commenters on this blog—that I followed the exact same approach I consistently have in 21 years of blogging, namely “just answer every question I’m asked as openly and honestly as it’s possible for me to answer it, no matter how much I’m mocked and condemned on Twitter.” 
 I’m a long time follower of your blog. But I only just realized, after reading this, that you are the real-life incarnation of James Holden from The Expanse book series (which I highly recommend!). To avoid any potential misunderstanding, I mean this as an utter compliment! 

 Scott Says:

 Comment #21 November 30th, 2026 at 1:37 pm 

 piyo #18: Again, the truth is that I now see the progress of AI as an 800-foot-tall tsunami over all of our heads. Or, to switch metaphors, we’re all now involuntarily on a rollercoaster, careening through a dark tunnel into a radically different world whose details no one yet knows, but which could be almost unboundedly good or bad. 
 So the question, again, is: given that I think this, should I lie and conceal that I think it, so as not to cause “panic” or contribute to “hype”? Or should I be honest about it, while still trying to stay grounded and factual about each concrete thing that happens (e.g., each major open math problem that gets solved)? 

 clayton Says:

 Comment #22 November 30th, 2026 at 1:37 pm 

 Scott, do you think this will be remembered as a crying wolf moment? Or more as replacing the batteries on the fire alarms? In other words, how does this make you feel about the range of responses to the possibility of a real announcement of a fast algorithm for factoring in the next O(months)? 

 Craig Gidney Says:

 Comment #23 November 30th, 2026 at 1:44 pm 

 One of the annoying things about gaining a reputation for useful opinions is that the monkey’s paw curls and people start listening. 

 Piyo Says:

 Comment #24 November 30th, 2026 at 1:45 pm 

 Yeah, I get it. People who follow the P(doom) stuff can separate your comments on the specific cases versus the long-term trajectory. And of course I don’t have any clue if anyone making annoying comments about you read those lines. But I could see a journalist coming to your blog and reading the latest few posts and thinking “Aaronson has inside info on this announcement that’s making him hug his children tightly! Aaaah!” 

 Steven Irurueta Says:

 Comment #25 November 30th, 2026 at 1:46 pm 

 I’ve spent the last couple of days going back and forth between your original post and the Hacker News thread, so it was great to see this follow up. 
 Thanks for coming back to explain what you’d hinted at and what you could confirm. It reminds me of the early web in the late ’90/00s, when nobody quite knew what was coming next. 

 John Doe Says:

 Comment #26 November 30th, 2026 at 1:49 pm 

 Scott #12: My suggestion is to consider whether if telling your readers little, when you cannot tell more, is in the spirit of the relationship you want to cultivate with your readers. Some statements can be simultaneously true and unhelpful, e.g., when they cause a mass hysteria about all practical cryptography potentially being broken very soon. 

 CS grad student Says:

 Comment #27 November 30th, 2026 at 1:49 pm 

 What are the odds that the labs found an efficient classical algorithm for discrete log already and are keeping it a secret? 

 Z.Lozinski Says:

 Comment #28 November 30th, 2026 at 1:51 pm 

 Oh, this is frustrating .. we want to get your opinion on the implications. What other problems can the new algorithm be adapted to address? It also implies frontier AI is able to discover new quantum algorithms, which has been an area that needs more work. How many tokens for another exponential speed up? But that does require the paper is published. Oh well, real soon now. 
 By the way, continue with what you’re doing. Some of us deeply appreciate the candour. 

 Scale Says:

 Comment #29 November 30th, 2026 at 1:52 pm 

 So Charles Hoskinson can be broken by twitter in polynomial. I don’t know if Scott is NP hard but certainly NP stubborn. 
 I suspect they didn’t release immediately because they wanted to make sure there was nothing remotely practical in it. Although if that isn’t the case this release has wrote the book on how not to do it. The last few days had begun to get genuinely stressful as the possibility that a potentially world changing event wasn’t shutdown immediately. I accept rumors are rumors but when news outlets are publishing those rumors you would think somebody could step out and just say “we have something but it’s not a big deal”. 
 Scott I feel you have handled this much better than anybody ‘official’. 

 Scott Says:

 Comment #30 November 30th, 2026 at 1:52 pm 

 Unforgeable #16: 
 Clearly what’s missing on this list is “disengenuous” becuase using one’s “supposed honesty” to shield against criticism for helping uppend established processes (academic or otherwise) with a for-profit company’s shareholder-value-boosting-larp is actually incredibly annoying. 
 We’re now in a world where Fields Medalists and Turing Award winners, the best experts who there are, check GitHub for the next decades-old open problem to get settled by an AI-generated Lean certificate. There are no established processes for such a world—or rather, we’re still trying to work out what they are, guided by values like openness and human understanding and truth. 
 How much does Anthropic pay you to be this annoying Scott? 
 So far I’ve received a grand total of $0 from Anthropic—although if I’m going to get called a shill anyway , then I suppose I might as well consult for them at some point! 😀 

 Scott Says:

 Comment #31 November 30th, 2026 at 1:57 pm 

 The Selph #11: Alright, but besides my last name he had my entire public presence to go on! I haven’t exactly been a Jew-in-hiding, cowering in fear from the likes of him. 

 Got played again: The RSA hack probably wasn’t | Henning's blog Says:

 Comment #32 November 30th, 2026 at 2:10 pm 

 […] Anyway, as I tried to explain to everyone last week, this is a huge development in cryptanalysis, but not an imminent danger to current encryption: firstly because the attack needs a quantum computer, secondly because of the huge constants, thirdly because these ModuleLWE-based systems apparently aren’t used in isolation even when they’re currently used. — Scott Aaronson, “Now It Can Be Told“ […] 

 Mike Bremford Says:

 Comment #33 November 30th, 2026 at 2:10 pm 

 Well if nothing else, it settles the debate over whether or not hybrid-keys are necesary. 

 Ismail Kasozi Says:

 Comment #34 November 30th, 2026 at 2:16 pm 

 Just how much more is needed until the general public starts to pay actual attention to AI? I’m just a high school senior who started reading this blog around the time that Navier Stokes was solved by OAI. I thought that would be the event that would finally get governments and the general public to pay attention, but here we are! 
 How can disruptions to something as fundamental to modern society as the quantitative sciences be taken so lightly by the general public? Have people forgotten what it is that built the modern world???? 
 At this point, I am excited to see just to what extent Anthropic can disrupt knowledge work outside of software engineering next year. More people need to feel the existential dread of this technology. The need to start thinking more about it and its place in humanity’s future. The current status quo will not do. 

 Thomas K Says:

 Comment #35 November 30th, 2026 at 2:18 pm 

 Scott #12: When someone shares something personal with you in confidence, do you consider it a lie not to tell the entire world about it? That’s what happened here. It’s also our moral responsibility to know and consider the effect our words have on others, and to know when not to say things. You definitely did know what would happen and you did it anyway. 

 Ed Says:

 Comment #36 November 30th, 2026 at 2:28 pm 

 Do I have this correct? Anthropic communicates the result to various cryptologists, who proceed to leak it to their friends & colleagues, who then leak it to the world (presumably after some quick adjustments to their stock portfolios)? I don’t love this disclosure process. 
 Also, the title “Quasi-Polynomial Quantum Algorithms for Integral Lattices and Module Lattices of Small Rank Over Power-of-Two Cyclotomic Rings” seems like it should have a fair amount of “entropy” in its search space, even assuming we’re focused on lattices and quantum cryptography (although I could be very wrong here – sometimes it’s surprising how much this stuff compresses). Are we actually confident the AI systems weren’t just fed the answer (in whole or in part, perhaps from a different user of the AI technology)? 
 What was even the point of Hoskinson’s tweet? And our best & brightest cryptologists – the ones frontier labs trust with this info before they deign to pass it on to me – don’t know how to salt a message? Are we sure the breakthrough isn’t really “We figured out how to construct SHA-256 collisions”? 
 Finally, I’m interested in how the public sector is interacting with the frontier AI labs. Do we know whether the U.S. government received advance notice, or whether the labs have policies (public or not) surrounding government disclosure? Broadly, U.S. government has its failings (!), but at least it’s (nominally) designed to reflect the will of the people, and its legitimacy derives (broadly, imperfectly) from the consent of the population of citizens – not the consent of a select group of masters-of-the-universe holed up in Silicon Valley. 
 In any case, Scott, thanks for everything you do! 

 The Selph Says:

 Comment #37 November 30th, 2026 at 2:32 pm 

 Scott #21 
 “given that I think this, should I lie and conceal that I think it, so as not to cause “panic” or contribute to “hype”” 
 It gets a bit dicey because an actual lie is really about c 
distorting absolute truths and facts, not about concealing ones opinions or subjective preferences. 
 Like, when asked about what your sources at AI labs told you potentially breaking cryptography, saying “Sorry, I really can’t comment on this” isn’t a lie, but if your wife asks you “Does my ass look fat in this dress?”, it’s probably always a good idea to say “Of course not, honey!” 

 Jelmer Renema Says:

 Comment #38 November 30th, 2026 at 2:35 pm 

 I have to admit my first through when I heard the news was ‘damn it, now I have to update my slides for tomorrow’s quantum computing lecture’. 

 Xirtam Esrevni Says:

 Comment #39 November 30th, 2026 at 2:36 pm 

 Tangent question, but do you ever consider writing popular science comm books? I just really enjoy your writing and wish I could pick up books on various topics you blog about but in long format. 

 Nic Roets Says:

 Comment #40 November 30th, 2026 at 2:44 pm 

 You’re probably one of the smartest people on the planet. But your intelligence has now clearly been surpassed by the frontier AI labs: They and their machines took only months if not weeks to break cryptography that took years to standardise. 
 And they are building bigger machines with better algorithms. 
 Isn’t things complete hopeless now ?? 
 Soon we will all just throw in the towel and let the frontier labs manage our keys for us. 

 Anon Says:

 Comment #41 November 30th, 2026 at 2:51 pm 

 I’m a bit disappointed with the whole “I’m special as I got to access the paper before you all, here’s the hash to prove it!” 
 Why? 

 Anurag Kashyap Says:

 Comment #42 November 30th, 2026 at 2:59 pm 

 Thank you for your candidly sharing what you could with us. We’re lucky to be able to rely on you to know and understand how our world is rapidly changing. 

 VL Says:

 Comment #43 November 30th, 2026 at 3:09 pm 

 Hi Scott. Your conclusions about Module-LWE not being post-quantum are not necessarily correct. 
Module lattices are modules of rank r and degree n, so being polylog in n is not enough. 
 If the Anthropic algorithm is still exponential in the rank, and the degree is some fixed constant (e.g. 64,128,256), then does it really matter much (in practice) if the attack is now exp(poly(r)*polylog(n)) instead of exp(r*n) as was previously believed? The constants are really what matter here. And asymptotically, it matters which parameter you vary to increase hardness. The NIST standards, in fact, fix n and vary r to increase hardness. 

 Sebastian Zimmer Says:

 Comment #44 November 30th, 2026 at 3:09 pm 

 > Michael DeBono used Gemini and Fable to decrypt the title, basically just by guessing every plausible thing it could be 
 Is there any evidence to support this? I would have thought even restring to words likely to appear in a cryptography paper title you would end up with a very large space of possible strings. 
 Couldn’t it just have leaked the normal way? 

 Kevin Says:

 Comment #45 November 30th, 2026 at 3:09 pm 

 Scott, you are a global phenomenon and there are many people who deeply appreciate you. I hope the crazies don’t bother you too much. 

 Vincent Says:

 Comment #46 November 30th, 2026 at 3:10 pm 

 I am a bit confused about the modern AIs breaking the cryptographic hash by ‘guessing every plausible thing it could be’. How do LLMs have an advantage here over an good old fashioned computer program in, C++ or Fortran that does just that, but faster? Because you first need a human or modern AI to first determine what ‘every plausible thing it could be’ means? I hope someone here that is more expert in these things than I am can shed some light on this. So far Ed #36’s question ‘Are we sure the breakthrough isn’t really “We figured out how to construct SHA-256 collisions”?’ feels to me as hitting the nail on the head 

 Brandon Enright Says:

 Comment #47 November 30th, 2026 at 3:19 pm 

 I was really hoping that the factoring in polynomial time rumors were true. Yeah, depending on the polynomial order and constants involved, it could either be completely disastrous for cryptography today, or just very concerning about RSA in the future, but oh boy it would have been amazing from an algorithm perspective either way. 
 Of anything, my take-away from this is that we shouldn’t be putting all of our eggs in one basket and djb was right that hybrid PQC designs are the sensible way to go for the time being. 

 Matthew A. Pagan Says:

 Comment #48 November 30th, 2026 at 3:30 pm 

 > Charles Hoskinson, one of the many cryptographers briefed on this breakthrough, tweeted a cryptographic hash of the paper title 
 Is there any evidence that this guy actually was “briefed” by Anthropic? Seems easy to tweet a sha256sum of sheer nonsense (or of his hunch or a rumor he heard or someone else’s lie to him or a dream he had) if he expected that in the event he’s wrong, he’d never have to reveal the preimage because people would just forget. 

 Dan Says:

 Comment #49 November 30th, 2026 at 3:33 pm 

 “Given the lack of any imminent threat, I confess that I don’t understand why they didn’t just release the paper” – I think we know why: they want to build up the hype. 

 Tim McCormack Says:

 Comment #50 November 30th, 2026 at 3:35 pm 

 I’ll just note that declining to speak to the press, and declining to give airtime to rumors, isn’t actually lying. 🙂 

 Anon Says:

 Comment #51 November 30th, 2026 at 3:36 pm 

 I for one enjoy the trill of your blog. 
 Unfortunately curiosity killed a lot of cats during this episode, Anthropic cannot claim no animals were harmed during this movie. 
 But honestly, some people were telling implementers of pqc to not hard code the algorithm and make it cheap and easy to switch if a weakness was discovered. 
 I am happy that all my PQC encrypted texts are still wrapped in strong classical crypto. 
 I am looking forward for more OpenPGP and GnuPG fights as a result of this. 

 Anon Says:

 Comment #52 November 30th, 2026 at 3:45 pm 

 for people not familiar, it seems that implementation of PQC in both OpenPGP and GnuPG are vulnerable as they use a lattice problem that Anthropic’s algorithm would weaken. 
 So everything that was encrypted using them for PQC will need to be reencrypted with some new algorithm, it is going to cost a lot of money and time and PQC was in the early innings of being adopted. 
 This does not break this yet, but practically this is a big deal. 

 Vaisman Says:

 Comment #53 November 30th, 2026 at 3:47 pm 

 Hey Scott, 
 First-time commenter; huge fan of your writing and science communication over the years. 
 Slightly selfish question as a PhD student in QKD who is about to graduate: on a scale of 1 to 10 ( 🙂 ), how much do you think these results (and the inevitable barrage of AI-assisted proofs in the near future) actually help the long-term case for QKD? 

 gm Says:

 Comment #54 November 30th, 2026 at 3:47 pm 

 what would Shor and Boneh (and Rivets, Shamir, and Adleman) say? 

 Luke G Says:

 Comment #55 November 30th, 2026 at 3:58 pm 

 Vincent #46: “How do LLMs have an advantage here over a good old fashioned computer program?” 
 If it’s true the title was found from the hash, not a leak, then I’d be pretty sure a GOF computer program was involved. AI is super useful here because it can write big, complex programs really fast. 
 As you guessed, the hard part here is enumerating “every plausible thing it could be”, while still keeping the list small enough to brute force. There are lots of known techniques that could be applied (e.g. Markov Chains), but there’s a lot of work to implementing it. An AI agent would tear through this sort of thing quickly. 

 Qiang Says:

 Comment #56 November 30th, 2026 at 4:06 pm 

 So, will the new work strengthen the case for quantum cryptography such as QKD as a viable cybersecurity alternative? 

 Anon Says:

 Comment #57 November 30th, 2026 at 4:29 pm 

 For someone who has been so scathing about other people’s hype, this looks like a striking double standard. You wrote: “I’ve now heard many, many rumors that one or both labs are sitting on Factoring in P.” 
 You acknowledged uncertainty, but you still chose to lend your credibility to that specific rumour. The caveat matters; so does the decision to broadcast it. Striking the passage through and subsequently clarifying your position does not erase that decision. 
 “I don’t have enough verified information to comment” would have been an entirely honest response. Your defence that you simply refused to lie sidesteps the criticism: you exercised poor judgement in amplifying an extraordinary claim you could not substantiate. The standards of evidence and restraint you demand from others should apply equally to you. 

 hasher Says:

 Comment #58 November 30th, 2026 at 4:30 pm 

 #36, #44, #46: Given the rumors circulating last week, an LWE-related result would have been a natural starting point. An LLM could work out what kinds of technical results were most consistent with the available information and generate plausible paper titles accordingly. Conventional search code could then be used to explore variations in terminology, word order, qualifiers, and so forth. 
 There is also a rather different possibility. Publishing the hash inadvertently created a mechanism by which someone with advance knowledge of the paper could leak its title with less risk of exposing themselves as the source. The recipient could simply attribute the discovery to an AI-assisted search. The matching hash would establish the authenticity of the title without establishing how it was obtained. I have no particular reason to believe this is what happened, but it seems worth bearing in mind. 

 AarreL Says:

 Comment #59 November 30th, 2026 at 4:35 pm 

 Brandon Enright #47: I think djb was right on principle and possibly on pointing out various prior work in lattices showing progress, so at least in general in the instinct of doubting its robustness –. but the hybrid point is not vindicated here, as this takes a quantum computer to do, in which case both sides of the hybrid fall anyhow. 
 I do like the slap on the face to NIST and the balance of priorities of that process (presuming it wasn’t outright malicious, and that’s not a default courtesy assumption we should imho have, as we otherwise generally should, w an org that is setup in such an institutionally compromised manner) skewing so strongly towards practicality. It was def not the one taken by a number of other countries. 

 S Says:

 Comment #60 November 30th, 2026 at 4:38 pm 

 Regarding the decision not to use generic lattice problems and “dance on the ledge,” this reminds me of an old joke/true story(?) I heard in grad school: 
 Theoretical cryptographer: We have a new scheme and we’ve proven it is secure if you use 1000 rounds. Our best attack shows it’s completely broken if you use 8 rounds. 
 Practitioner: OK, so we should use 13 rounds then? 

 Matt Says:

 Comment #61 November 30th, 2026 at 4:47 pm 

 the Financial Times called my post “very annoying.” 
 Which post of yours? Please link 

 DavidM Says:

 Comment #62 November 30th, 2026 at 4:48 pm 

 VL #43: Well, but the NIST standard ML-KEM uses modules of ranks 2, 3 and for 4 for the 512-,768- and 1024-bit security parameters, so exponential dependence on rank might not matter that much! [FIPS 203 p.39] 

 AarreL Says:

 Comment #63 November 30th, 2026 at 4:50 pm 

 Scott, would FrodoKEM be an example of such generic lattice schemes you expect are still standing? 

 Scott Says:

 Comment #64 November 30th, 2026 at 4:52 pm 

 Anon #57: Pangram rates your comment as mostly AI-generated, asshole. 
 The context at the time was that I knew the rumor about RingLWE was almost certainly valid (but I couldn’t share it publicly), and now I was also hearing rumors about factoring and even P=BQP, which I didn’t know to be valid, but which I took extremely seriously, in part because the RingLWE thing made it clear that this superhuman intelligence that had just proved the Riemann Hypothesis really was now being aimed with full force at breaking cryptography. 
 For every person who’s condemning me, there’s another person who says I did exactly the right thing or that I should’ve been more open with what I knew, so apparently the right course of action wasn’t nearly as obvious as my detractors assert it was! 

 Scott Says:

 Comment #65 November 30th, 2026 at 4:59 pm 

 mbd2477 #3: 
 Scott, how do you feel about being on the front page of the NY Post (at least online) thus morning even if somewhat misquoted 
 It’s just been journalists calling all day. Between that, teaching, hosting a visitor, and doing this blog post, I haven’t had time to figure out how I feel. 

 Scott Says:

 Comment #66 November 30th, 2026 at 5:00 pm 

 S #60: 
 Theoretical cryptographer: We have a new scheme and we’ve proven it is secure if you use 1000 rounds. Our best attack shows it’s completely broken if you use 8 rounds. 
 Practitioner: OK, so we should use 13 rounds then? 
 Yes, that’s exactly the dynamic, and it’s made me want to bash my head against a wall for decades, every time I’ve been reminded of it. 

 Nikita Says:

 Comment #67 November 30th, 2026 at 5:02 pm 

 > For this, the Financial Times called my post “very annoying.” 
 Wow, they are very reserved. I agree that the potential threat to modern cryptography is very annoying. I usually prefer words like “#### #### #### ####### #### thrice-###### ##### throat”, but it’s good that someone can keep calm. 
To be honest, I didn’t expect such professionalism from the press. 

 Mathocalypse Slopcore Says:

 Comment #68 November 30th, 2026 at 5:04 pm 

 20 year lurker and admirer of your fantastic blog, here. Please never stop! 
 To celebrate this news and the amazing times we live in, I made a nerd-humour Claudia song about the ongoing Mathocalypse and a world where P=NP. 
 Claudia proves P = NP, breaks RSA, blows up Navier–Stokes, lines up the Riemann zeros, solves a lot of open problems and steals the Clay prize money which she spends on more tokens. 
 Enjoy! I hope we can still keep our sense of humour about what is going on. 
 https://www.youtube.com/watch?v=14SxGH3ZhXk 
 If you don’t like it, just leave this in moderation. 

 Anonymous Blog Reader Says:

 Comment #69 November 30th, 2026 at 5:07 pm 

 John Doe #26: Respectfully, to make Scott responsible for this hysteria is ridiculous. There were tons of bad actors on Twitter already fearmongering over P=NP supposedly getting announced soon before Scott even posted the comment about the rumors of one of the labs sitting on factorization in P. 
You also had the Bank of England Governor Andrew Bailey warn on November 26, 2026, that advances in AI could threaten the encryption underpinning the global financial system, he even acknowledged regular conversations with leading AI companies and confirmed their concerns about increasingly powerful unreleased models, while declining to specify their exact capabilities. 
Is that “vagueposting” too? Where is your outrage? 
 Also, let’s not forget Scott edited this specific comment rather quickly. All of these ridiculous headlines came out after that correction, and were then reposted onto Twitter. Why not complain to the editors of these newspapers? Or why not complain to Elon Musk for boosting the rumor of RSA-2048 having been broken by one of the labs to his hundreds of millions of followers? 

 Jon Says:

 Comment #70 November 30th, 2026 at 5:11 pm 

 Levad #20 I’m watching The Expanse for the first time, and the only one who seems to consistently be completely honest and direct is Amos, not Holden. Though maybe I think that more because of Amos’ style of speaking. Will have to think on it a bit. 

 Nabam Says:

 Comment #71 November 30th, 2026 at 5:15 pm 

 @ Scott no. 64: 
 I often wonder what AI performance would be like if AI suffered shitstorms the way humans do. 
 Here’s a conservative guess: AI would probably spend 10.000 years on a shrink’s couch, at the very least. 
 Why do I mention this? Well, I feel like it’s time we start gauging and computing the obstructions against AI alignment. That’s why. 
 C.G Jung and David Mumford have both written “red books”. I wonder which one will matter more for AI alignment. 

 Anon Says:

 Comment #72 November 30th, 2026 at 5:16 pm 

 Anon #57: back to 4chan with you 

 Lawrence Says:

 Comment #73 November 30th, 2026 at 5:17 pm 

 https://github.com/anthropics/formal-math/tree/main/lattices 
 Anthropic released the papers. It seems that “Quasi-Polynomial Quantum Algorithms for Integral Lattices and Module Lattices of Small Rank Over Power-of-Two Cyclotomic Rings” is not one of the papers they’ve released, which are: 
 1. Galactic quasi-polynomial quantum algorithms for integral and module lattices 
2. Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP 
3. A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates 
4. Public-key encryption from GapSVP within Õ(n), classically: an adaptive reduction to decision LWE in dimension kn with exponential modulus 

 The Selph Says:

 Comment #74 November 30th, 2026 at 5:22 pm 

 “For every person who’s condemning me, there’s another person who says I did exactly the right thing” 
 Of course! 
That’s literally true about everyone who put himself/herself out there as a public figure on social media. 
And the best way to deal with this isn’t to call detractors “assholes”. 
You could actually learn a thing or two about this by actually watching Hasan Piker for an entire day. 😀 

 Lawrence Says:

 Comment #75 November 30th, 2026 at 5:25 pm 

 Well, my bad. Skimming the “Galactic quasi-polynomial quantum algorithms for integral and module lattices” paper, it seems like the old title (“Quasi-Polynomial Quantum Algorithms for Integral Lattices and Module Lattices of Small Rank Over Power-of-Two Cyclotomic Rings”) is more apt; they probably changed it to include “Galactic” in the title and reduce panic. 
 > thirdly because these ModuleLWE-based systems apparently aren’t used in isolation even when they’re currently used. 
 This doesn’t help, assuming we have the quantum computers (assumption 1), no? IIRC it’s standard to pair ML-KEM with elliptic curves. 

 Concerned Blog Reader Says:

 Comment #76 November 30th, 2026 at 5:31 pm 

 Unforgeable #16: What’s with all of these idiosyncratic terms in your post? Are you guys all from Twitter? If so, I suggest leaving; seeing how you feel comfortable writing such aggressive harassing posts. It is clearly not good for your mental health. 

 DepressedPotato Says:

 Comment #77 November 30th, 2026 at 5:32 pm 

 What if the original rumor was true, and the AI company was attacking multiple cryptographic constructions but decided only to publish the mildest result that is interesting enough to end the rumors. It is sad we can’t know for sure, the ai companies care more about attracting attention than communicating knowledge. 

 AG Says:

 Comment #78 November 30th, 2026 at 5:33 pm 

 > why dance on the ledge? why not just accept the friggin’ larger key sizes, in exchange for a less structured lattice problem that’s less likely to admit some clever algorithm? 
 With ECC the keys can fit into a single UDP network packet with room to spare, this allows protocol designs that are oneshot request-response exchanges. 
 TLS too benefits from being able to do its connection setup in a few packets. The speed of light is slow enough that we notice, and every round-trip across the globe has been carefully shaved off where possible. 
 But when key sizes are so big you no longer can do that, splitting over multiple packets on its own doesn’t help because loss probability increases dramatically so you need to add retransmissions, flow control, yadda yadda, which needs more roundtrips. 
 So larger keys make the internet a little worse for everyone. So we’d only use them if the alternative is even worse. 

 SSP Says:

 Comment #79 November 30th, 2026 at 5:42 pm 

 Scott — I appreciated you sharing what you vou and found it helpful & clarifying (I heavily discounted the P=BQP rumours due to it). I think you behaved responsibly and helpfully and I hope you continue sharing with the same policy in the future, and ignore the negative criticism 

 VL Says:

 Comment #80 November 30th, 2026 at 5:49 pm 

 DavidM62: This is an important point, thanks for engaging. 
 First, the rank of the underlying lattice is not the rank of the LWE matrix, it’s at least double. 
 But that’s orthogonal to the point that I am making. If one fixes the degree n=256 (as in ML-KEM and ML-DSA) and keeps increasing the rank, the hardness grows at the same rate regardless of what the best algorithm is for the ring part (exponential or quasi-polynomial). So the growth is still exponential in the rank exactly as before (well, now that we have the actual paper out, we know it grows even more than exponentially) . 
 The only thing that the quasi-polynomial improvement does is it starts the problem off easier for some (large-enough) ring degree when the rank is fixed. So it’s misleading to say that there is a quasi-polynomial algorithm for Module-LWE. You have to specify what’s the parameter that you’re varying in the asymptote. If you say that you’re varying the degree, OK … it’s asymptotically quasi-polynomial. But that’s not what is happening in the standards and in many other uses of the Module-LWE problem where the rank is pretty high and grows when you want to increase the hardness. 
 see, e.g. 
 https://cirg.org/statements/1/ 

 Tom Says:

 Comment #81 November 30th, 2026 at 5:54 pm 

 An interesting sliding door moment here: had this result been on factoring / RSA, it would have made the case for building quantum computers weaker, both technically (it’s one of their nominal advantages over classical computers), and by suggesting that quantum algorithms are generically a bit less impressive relative to classical algorithms. Given that the actual result (a) repudiates one approach to PQE, (b) needs a quantum computer, and (c) advances development of quantum algorithms, in fact it makes the case for building a QC stronger. Of course, the story is still emerging… 

 Anthropic and ML-KEM: Post-Quantum Cryptography Says:

 Comment #82 November 30th, 2026 at 5:57 pm 

 […] high cost that existing attacks are still far cheaper. Quantum computing researcher Scott Aaronson explained why this changes the long-term assessment of structured […] 

 MichaelD Says:

 Comment #83 November 30th, 2026 at 6:07 pm 

 Sorry to hear you had to go through all that mainstream net hate. Hope you’re fine personally. 
 Do you think that’s it? 
 This is practically very useful because AI supported research helped us prevent shipping a broken cipher. I applaud Anthropic for finding it. If you’re not in tech/crypto/security it’s not actionable news though. Most people (fortunately) don’t (have to) know what problem this was supposed to solve. ML-KEM was/is already deployed in a few places, but overall this is far less significant than Riemann, the bounds on MM and VP != VNP (as a teaser for work on P ?= NP). I am not sure I would give a full “HOLY SHIT”, maybe a “holy shit”. 
 Just to put breaking a PQC cipher in context: SIKE/SIDH got utterly destroyed by classical research with 1 CPU in 1 hour pretty far into NIST’s process ( https://en.wikipedia.org/wiki/Supersingular_isogeny_key_exchange , https://eprint.iacr.org/2022/975.pdf ). Most of them are based on math that we have not been researching for very long and that we – this is my impression – don’t understand very well. 
 I don’t want to speculate or tempt you or anyone to speculate about the contents of the bag, but I think most longer term readers of your blog know what the big ones would be anyway. This feels too insignificant to cause this much secretive buzz in various places. 

 Noah Stephens-Davidowitz Says:

 Comment #84 November 30th, 2026 at 6:08 pm 

 Hi Scott, 
Two corrections: 
 1) It’s not accurate to say that the NIST standards “are not really “post-quantum” at all”. There’s a quasipolynomial-time galactic quantum attack. It will require more thought to figure out how this should affect the standards if the algorithm stabilizes at a galactic running time. I personally have changed my mind on this repeatedly, and it’s really something that we should think about carefully and deliberately. 
 2) I don’t think Charles Hoskinson was briefed on this directly. Unless there was some other group of people briefed on this, which doesn’t seem to be the case… 
 I agree that we should be much more conservative in our crypto choices, and we should be less aggressive about optimizing speed at the expense of security. There seems to be pretty widespread consensus among the cryptographers that I hang out with that we should use hybrid schemes and increase security parameters. 

 Daniel Tung Says:

 Comment #85 November 30th, 2026 at 6:17 pm 

 It is disappointing that it is Anthropic that made this discovery. 

 Nabam Says:

 Comment #86 November 30th, 2026 at 6:25 pm 

 @ Lawrence: I love the semantics of the term “galactic”. 
 In fact, I would very much appreciate if someone could elaborate on how it matters whether BB(N) type quantities show up in such estimates. 
 Because for some odd reason – which this far has not been clarified by AI to my knowledge – galactic numbers (or constants) tend to be neither explained well by the quadratic reciprocity law nor by physical measurements. 
 Must be crazy numbers indeed. 😁 

 Saverio M. Says:

 Comment #87 November 30th, 2026 at 6:28 pm 

 Hi! Just wanted to say how much I appreciate your good-humored attitude while engaging with intellectually demanding topics but also navigating hostility 😁 

 Jeffrey Goldberg Says:

 Comment #88 November 30th, 2026 at 7:00 pm 

 You have my sympathies. 
 I had read your HOLY SHIT post and thought it was very interesting. I am one of those people who would have thought that LLMs could not do the kind of thing they are doing. And what they are doing goes against my (obviously mistaken) understanding of how they work. But I don’t deny that they are doing what they are doing. 
 Your “bombshell” paragraph piqued my curiosity of course, but that was it. 
 An hour later I started seeing rumors that factoring is in P. When I asked about the source for those rumors I was pointed to the post I had just read. I guess I shouldn’t be too surprised that people read way more into what you said than what you said and ignored the parts where you said this was not a cryptocalypse. 
 So I spent the next few days using the expression, “a rumor of a rumor.” 

 asdf Says:

 Comment #89 November 30th, 2026 at 7:58 pm 

 DJB also looks prophetic in opposing NSA’s efforts to ban hybrid (classical+PQ) cryptography. NSA wanted PQ-only while DJB wants to keep combining it with classical in case something goes wrong with the PQ. Sure enough, PQ just took a hit. 

 Scott Says:

 Comment #90 November 30th, 2026 at 8:00 pm 

 Incidentally, because some people wondered about it: I use the phrase “classical antisemitism” to distinguish it from the newer leftist/Soviet kind, where you claim to be totally fine with Jews as such, it’s just those filthy, scheming “Zionists” who need to be eradicated from the planet. The classical antisemites (typically on the right) are the ones who will straight-out tell you that they hate Jews. 

 Scott Says:

 Comment #91 November 30th, 2026 at 8:06 pm 

 AR #9: Yes, of course I also wondered why Charles Hoskinson, who’s apparently a seasoned cryptocurrency executive, didn’t salt the hash! Someone suggested to me that maybe he didn’t mind the title getting decrypted, and just needed a fig leaf of plausible deniability? 🙂 

 Khoa Says:

 Comment #92 November 30th, 2026 at 8:07 pm 

 CIRG recommends continuing the transition to post-quantum cryptography. Here is a simple thought experiment: had Anthropic’s algorithm been discovered five years ago, would NIST still have selected Kyber and Dilithium for standardization? 
 If the answer is no, should we now be advocating their widespread deployment simply because they have already been standardized? 

 Scott Says:

 Comment #93 November 30th, 2026 at 8:10 pm 

 Clayton #22: 
 Scott, do you think this will be remembered as a crying wolf moment? Or more as replacing the batteries on the fire alarms? In other words, how does this make you feel about the range of responses to the possibility of a real announcement of a fast algorithm for factoring in the next O(months)? 
 I mean, I think if OpenAI or Anthropic were to announce a fast classical factoring algorithm, even without details, people would still pay attention to that. 🙂 Look at how much attention they already paid to a mere rumor, even after I and others explicitly clarified that there was no specific information about any current encryption being in imminent danger! 

 Scott Says:

 Comment #94 November 30th, 2026 at 8:17 pm 

 John Doe #26: 
 Some statements can be simultaneously true and unhelpful, e.g., when they cause a mass hysteria about all practical cryptography potentially being broken very soon. 
 The thing is, we now know for certain that there are blindingly fast entities, of such superhuman mathematical ability that they just proved the literal Riemann Hypothesis , searching for vulnerabilities in our cryptography (the security of which was based on uncertain conjectures from the very beginning) and in at least some cases, successfully finding such vulnerabilities that had eluded human experts. 
 While “panic” is unhelpful almost by definition, it’s not clear to me that this state of affairs shouldn’t cause the world to update in the direction of much greater cryptographic caution. 

 Scott Says:

 Comment #95 November 30th, 2026 at 8:29 pm 

 Thomas K #35: 
 When someone shares something personal with you in confidence, do you consider it a lie not to tell the entire world about it? That’s what happened here. 
 No, it really isn’t. The existence of the Anthropic result was an open secret among academic cryptographers, one they all seemed to be freely discussing with anyone including me. On the one hand, I didn’t want to upstage Anthropic, or “force their hand” into early publication, or get some detail wrong when I relayed my understanding of what they’d proved. On the other hand, it was a bizarre state of affairs that I knew couldn’t continue for long. And when I was directly asked for my thoughts about cryptographic breakthroughs that the labs might be sitting on, to pretend not to have heard this would’ve been a lie, and to say “no comment” would’ve just led to endless followup questions that also would’ve forced me into either a lie or the (suitably redacted) truth. 
 Anyone who’s spent any time on this blog, at any point between 2005 and now, knows that the most fundamental fact about it is that, even when silence on my part would probably be wise, commenters hound me and bait me and bait me and hound me until silence has finally been removed as a realistic option. 

 Scott Says:

 Comment #96 November 30th, 2026 at 8:31 pm 

 Xirtam Esrevni #39: 
 Tangent question, but do you ever consider writing popular science comm books? 
 Yes, extremely often! Alas, Quantum Computing Since Democritus (plus all my free survey articles and lecture notes) was the only stuff I actually managed to get written. 

 Scott Says:

 Comment #97 November 30th, 2026 at 8:34 pm 

 VL #43: OK, thanks very much for the clarification. I’d love to read something by a PQC expert about how they currently think about security parameters, etc. for lattice-based crypto in light of the Anthropic result. 

 Scott Says:

 Comment #98 November 30th, 2026 at 8:35 pm 

 Matthew A. Pagan #48: 
 Is there any evidence that this guy actually was “briefed” by Anthropic? 
 He explicitly said he was and I took his word for it. Of course I don’t know firsthand. 

 Prasanna Says:

 Comment #99 November 30th, 2026 at 8:38 pm 

 Scott, 
Wow, you surely know to keep people on their toes. 
You just elevated the game from cat to snakes and ebola!!! 
Just wait for the tabloid world to go batshit crazy 🙂 

 Maxwell Says:

 Comment #100 November 30th, 2026 at 8:38 pm 

 Thanks for the news, and keep up the excellent work, Scott. 

 Scott Says:

 Comment #101 November 30th, 2026 at 8:39 pm 

 Vaisman #53 (and Qiang #56): 
 Slightly selfish question as a PhD student in QKD who is about to graduate: on a scale of 1 to 10 ( 🙂 ), how much do you think these results (and the inevitable barrage of AI-assisted proofs in the near future) actually help the long-term case for QKD? 
 If all our public-key cryptography gets broken or weakened by AI and/or QC, and if no one discovers any conventional replacements, then yes, I think QKD will certainly seem like a far more attractive alternative than it does right now. This is the exact scenario that QKD was born for! 
 Of course, the need to upgrade nearly every Internet link on the planet to allow quantum communication would still be a significant practical impediment… 🙂 

 Scott Says:

 Comment #102 November 30th, 2026 at 8:47 pm 

 Mathocalypse Slopcore #68: LOL, that was a pretty good one. Bravo to whichever AI you used to generate it! 

 Juan G Mendoza Says:

 Comment #103 November 30th, 2026 at 8:57 pm 

 This and the ETH refutation seem to fall in a similar category, in that both are “galactic”: the asymptotic class changed while practical hardness didn’t. In Quantum Computing Since Democritus you defend asymptotics on the empirical grounds that problems in P tend to have practical algorithms and exponential ones don’t. Do you think that these results weaken that correspondence? 
 If so, could human-designed algorithms be biased toward clean running times? We’ve long had a few intermediate cases like factoring and graph isomorphism, but if AI can find weird-looking algorithms that humans wouldn’t search for, we may learn that natural problems bin far less neatly than we thought. 

 Kyle Pratt Says:

 Comment #104 November 30th, 2026 at 9:11 pm 

 Scott #97: Chris Peikert has a nice X thread about some of the Anthropic results: https://x.com/ChrisPeikert/status/2127543051232907656 

 Alexandre Baldé Says:

 Comment #105 November 30th, 2026 at 9:41 pm 

 >What happened was that Charles Hoskinson, one of the many cryptographers briefed on this breakthrough 
 I have one tangential remark to make here, and I hope you don’t mind the pedantry, Prof. Aaronson. 
 Charles Hoskinson is not a cryptographer. He certainly is: 
* a cryptocurrency entrepreneur, 
* an important blockchain industry executive (I don’t dispute that he was given advanced disclosure by Anthropic, or the validity of that decision) 
* a founder (and funder!) of scientific research organizations, 
* an educator and advocate, 
* and a prominent industry stakeholder with a vast network that gives his access to cryptography experts. 
 But he is not a cryptographer. I worked at one his companies, and I’ll just say that being a founder is not an automatic conferrer of expertise – instant or gradual! – in the scientific field(s) underlying a business. 

 Noah Stephens-Davidowitz Says:

 Comment #106 November 30th, 2026 at 10:38 pm 

 Also, Anthropic did not assemble CIRG. We held a workshop with (roughly) this group; and at that workshop, we both discussed forming a group to handle things like this and learned about this result from Anthropic. 
 And your correction “[at least not in the low-rank case]” still isn’t right. 
1) Even for Ring-LWE, the algorithm is currently thought to be galactic. 
2) The most relevant case is ML-KEM-512 takes k = 2. So, the rank is essentially minimal for Module-LWE unless we’re counting Ring-LWE as a degenerate case of Module-LWE. (See here for necessary subtleties about what we call “the rank” https://x.com/NoahSD/status/2127564186905694499?a=3KrZHdWPl0ctqebTCDo&s=20 .) I think that’s pretty clearly low rank. But, that’s exactly the parameter setting where we’ve been saying very loudly that the algorithm as it is today absolutely does not break anything. So, saying Module-LWE “can no longer be considered quantumly hard” in the low-rank case is both inaccurate and risks suggesting that ML-KEM-512 is broken, which would be a very big deal. 

 Raoul Ohio Says:

 Comment #107 November 30th, 2026 at 10:53 pm 

 Anon #57, 
 So Scott wrote: “I’ve now heard many, many rumors that one or both labs are sitting on Factoring in P.” Many or most readers of SO find this a very interesting fact, and take it for what it is. It is what it is, and what makes you want to nitpick it? 
 Touch grass, dude. 

 Scott Says:

 Comment #108 November 30th, 2026 at 11:08 pm 

 Noah Stephens-Davidowitz #106: Thanks! I made additional edits to the post based on what you wrote, and acknowledged you. 
 On the other hand, I have to confess that your correction to my correction moves me partly back to my original belief, that the new algorithm really is a nontrivial wound to a standard like ML-KEM-512. 
 Fundamentally, I’m uncomfortable with any form of encryption whose security rests “only” on the best known attacks having galactic constants, because I’ve seen galactic constants get galactically improved for “uninteresting” reasons, as presumably you have as well. Whenever the option is available, I will always prefer encryption whose security rests on a plausible hypothesis about any possible attack needing time at least exp(something), together with the option to make the “something” sufficiently large. In this case, this would presumably mean either going to ideal lattices with large rank, or else to lattices without ring or module structure at all, right? 

 Scott Says:

 Comment #109 November 30th, 2026 at 11:17 pm 

 Juan G Mendoza #103: 
 This and the ETH refutation seem to fall in a similar category, in that both are “galactic”: the asymptotic class changed while practical hardness didn’t. In Quantum Computing Since Democritus you defend asymptotics on the empirical grounds that problems in P tend to have practical algorithms and exponential ones don’t. Do you think that these results weaken that correspondence? 
 Not really, no — firstly because we had plenty of examples of galactic constants even before AI, and secondly because it’s been less than two months since the first real AI breakthroughs in algorithms were announced, and we don’t yet know how many of these algorithms could lead to practical speedups, if humans and their AIs put enough effort into it! 

 Anthropic Publishes AI-Discovered Quasi-Polynomial Quantum Algorithm for Structured Lattices - Quantum Computing Report Says:

 Comment #110 November 30th, 2026 at 11:23 pm 

 […] Read the lead paper on GitHub here, access all four papers and the Lean 4 formalization repository here, view the Cryptography Incident Review Group assessment here, and read Scott Aaronson’s technical commentary here. […] 

 Noah Stephens-Davidowitz Says:

 Comment #111 December 1st, 2026 at 12:53 am 

 Yeah. I agree that this algorithm certainly means that we should have notably less confidence in the standards than we did before we learned about this. 
 And, there is a lot of uncertainty right now. We do not yet understand the full algorithm. I’ve spent the last two weeks worrying that there could be some many-order-of-magnitude savings in the exponent that one could easily discover with more work, and trying to convince myself otherwise. (Well, I split my time between worrying about that, worrying that the algorithm could be made classical [which I’m really not so worried about anymore], and hanging out with my niece and nephew watching Bluey.) 
 The good news is that there seem to be multiple reasons that the algorithm is galactic. The algorithm really splits more-or-less cleanly into two steps: 
(1) a beautiful quantum algorithm for finding unit vectors in an integral lattice in n dimensions in time ~n^{4log_2 n}, which after some tricks and a QFT gives you vectors in the dual of such a lattice with length ~n; and 
(2) a quite complicated classical reduction from structured lattice problems to this lattice problem. 
 The quantum part isn’t quite galactic, but it is kind of stellar E.g., the simplest way of interpreting ML-KEM-512 as a lattice problem yields dimension 1024, which is already time 2^{400}, ignoring lower-order terms. This step is also very quantum, in that it reduces to a hidden subgroup problem, and it uses Regev-style quantum usage of an oracle that solves a problem where you already know the solution in order to uncompute. The reason that the running time is so large comes from a quite subtle interplay between the running time of solving a hidden subgroup problem on certain very structured groups and the geometric behavior of some lattice subroutines that are used for the Regev-style uncomputation. 
 The classical reduction is very complicated and I don’t understand it, but it involves taking gigantic tensor powers of a module lattice over the underlying number field (more accurately, over a totally real subfield, though this part of the algorithm is probably unnecessary) to get a much higher-rank module lattice, naively rounding the resulting module lattice to an integral lattice, using short vectors in the dual of this lattice to find a better way to round a smaller tensor power to an integral lattice, and continuing to smaller and smaller tensor powers until you have a very nice way to round the original lattice to an integral lattice, and then you win. (This is a horrible oversimplification. I haven’t even said the words “canonical filtration” or “wedge product”. I haven’t explained how one splits the tensor products into pieces.) 
 The resulting algorithm as written is comically absurdly ridiculously galactic. After all the tensor-product dust settles, you end up with lattices whose dimension is significantly larger than 2^{10,000}. The algorithm then then runs a quasipolynomial-time quantum algorithm on such lattices. 
 But, it is almost certainly the case that some of this is unnecessary. The paper is mostly focused on solving worst-case search problems, while average-case decision problems seem more amenable to the algorithm. This brings the numbers down. Heuristics also bring the numbers down. Using traditional lattice algorithms as subroutines in various places brings the numbers down. And, it seems likely that there are whole steps in the algorithm that are just unnecessary. But nothing we or our AI agents could think of brought the numbers anywhere close to practical. 
 The bad news is that the algorithm is very complicated, the paper is AI slop, and we have not understood it adequately yet. It took me a while just to realize that there are actually two different versions of the algorithm for integral lattices, and that for some integral lattices the second version runs in time ~n^{2 log n}. It took me a while to realize that the algorithm is probably significantly faster for decision than search. Etc etc etc. 

 Scott Says:

 Comment #112 December 1st, 2026 at 1:19 am 

 Noah Stephens-Davidowitz #111: Thanks so much!! I feel like this post is a stone soup to which you’ve just added the meat and vegetables. It sounds like we’re in agreement both about how much work would remain to turn this into a practical attack, and about the undesirability of basing a cryptographic hardness case on constant factors. 

 Vincent Says:

 Comment #113 December 1st, 2026 at 1:31 am 

 #Luke G 55: thanks! 

 Aron Says:

 Comment #114 December 1st, 2026 at 2:40 am 

 Hi Scott, just wanted to say, as an occasional reader of your blog and watcher of your podcast appearances, that I appreciate what you do. I think your technical credibility, independence of the labs, and willingness to both explain the technical things as well as talk straight about where you see this going is very valuable right now. I hope you don’t let the inevitable negative comments that inevitably come with massively increased exposure get to you, and continue what you do. 

 Fulmenius Says:

 Comment #115 December 1st, 2026 at 2:47 am 

 Scott, with all due respect, can you honestly “not understand” why Anthropic executed a theatrical performance around this (from a practical standpoint) absolute nothingburger, calling it “incident” and deliberately not refuting the rumors that they literally broke blockchain/HTTPS cryptography? Fear mongering is their deliberate marketing strategy. Yes, their products can actually be dangerous, but this story is a clear proof they cry “wolf” whether there is one or not. 

 Dan Grey Says:

 Comment #116 December 1st, 2026 at 3:06 am 

 Yes, titling a post “HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT” is *definitely* “answering my readers’ requests to help them through an informational void, by relaying what I was hearing from cryptographic experts as faithfully as I could without violating confidences”. How could we possibly think otherwise? 

 Alex Says:

 Comment #117 December 1st, 2026 at 3:31 am 

 Hey Scott, 
 you write 
> I’m deeply uncomfortable with any cryptosystem whose security rests only on constant factors, rather than on the hypothesis that any attack takes time that scales exponentially with some parameter, and that parameter being sufficiently large. 
 I do understand this from the abstract perspective: using abstract notions of efficiency and safety etc. But, practically speaking, I am much less convinced. 
Lets say we have a bunch of problems $P_i$ (that we use as hardness resource for our crypto scheme), all asymptotically $P_i\in\rm P$, but for each of which we have good reason to to believe that their prefactors are $C_i$ which lets assume are all pretty huge and where we have them ordered such that $C_ii$ and be happy. And practically that is pretty similar to what we already do, with the only difference being that currently, changing from $i$ to $i’$ only requires to update $n\leftarrow n+x$ for some sufficiently large $x$, whereas in the other setting we need a different implementation of the protocol. That is inconvenient, and maybe these other implementations don’t have “nice” scalings in their efficiencies (in the same way as RingLWE would have been more efficient than LWE if RingLWE were safe). The user either way does not implement the scheme himself, he just updates his program and the poor maintainer of the core crypto primitive has to write a different code. But apart form that, I don’t see what changes. You still get practically the same operational behavior. The change is just in implementation of that operational behavior. Which I would expect you not to be too alarmed about. 
 Maybe I am missing something here.. Curious to learn where I am too naive / sloppy/ what not… 

 asdf Says:

 Comment #118 December 1st, 2026 at 3:41 am 

 “ETH (exponential time hypothesis) is dead, long live SH (satisfiability hypothesis)”, https://mathstodon.xyz/@11011110/117707998283749541 
 Original version of SH by Stearns and Hunt in 1990 was weaker than the later ETH which was disproven recently. The tweet above summarizes better than I can, and links to a new paper addressing the situation, https://arxiv.org/abs/2611.02650 

 Dan Grey Says:

 Comment #119 December 1st, 2026 at 4:04 am 

 “So, rather than “vagueposting” — ie, telling my readers as much truth as I possibly could, in response to their questions — you would’ve preferred that I did like my colleagues, and not told the public anything at all?” 
 Yes. That’s exactly what you should have done, because you didn’t have any truth. 
 To be clear: “…as I tried to explain to everyone last week, this is a major development in cryptanalysis, but not an imminent danger to current encryption” is completely different to what you actually wrote on Wednesday: “Because people have been hounding me about it: yes, I’m virtually certain, from multiple reliable sources, that the AI labs are now sitting on one or more bombshells in that area.” If you want to argue that these “bombshells” are not an imminent danger to crypto security, then why are they “bombshells”? Maybe they’re… Simply interesting developments in crypto analysis research? 
 “I do not wish to be responsible for spreading unverified rumors.” So it might be good for you to clarify where you stand now. Are you still “virtually certain” that AI labs are sitting on “bombshells”? And you’re also sure that saying that isn’t repeating rumours, i.e. it’s true? Not something you’re “virtually certain” about, but actually, verifiably, true? 

 Viktor Dukhovni Says:

 Comment #120 December 1st, 2026 at 4:05 am 

 Scott #108: 
> Fundamentally, I’m uncomfortable with any form of encryption whose security rests “only” on the best known attacks having galactic constants, because I’ve seen galactic constants get galactically improved for “uninteresting” reasons, as presumably you have as well. Whenever the option is available, I will always prefer encryption whose security rests on a plausible hypothesis about any possible attack needing time at least exp(something), together with the option to make the “something” sufficiently large. Explicitly parametric algorithms have proved to be a source of many problems that we’ve learned to avoid. 
 The option “to make the something sufficiently large” is deliberately NOT how modern cryptographic primitives are standardised. Unlike the case with older algorithms like RSA (variable modulus) and say ECDSA with explicit Weierstrass-form elliptic curves (variable $F_p$ and monic depressed cubic), more recent standards have emphasised parameterless algorithms. We define a trio of little bear, mama bear and papa bear algorithms at increasing security margins (and size/performance cost). If the chosen parameters later prove weak, we switch a stronger algorithm. Asymptotic hardness is essentially irrelevant, except to the extent that its reduction actually reduces the attack workfactors for the three codepoints non-trivially below the expected levels. 
 Therefore for e.g. ML-KEM what matters is not whether Module-LWE over a field extension of degree $2^n$ is exponentially hard for large-enough $n$, but rather whether ML-KEM-512/768/1024 still meet or exceed their target work-factors (perhaps, as with AES, allowing an underflow of a handful of bits, especially for the larger key sizes). 
 Yes, if the current news is portent of better attacks to come, we may end up having to replace ML-KEM and/or ML-DSA, but it will be because of signs that attacks are continuing to improve and the specific security margins are at risk. So we only care about $2^n = 256$, the specific $q$s (field characteristics) and the three standardised module ranks. What happens for larger $n$ only matters to the extent that “improved” attack asymptotics translate to realistic workfactors for the standard parameters. 

 AlexT Says:

 Comment #121 December 1st, 2026 at 4:24 am 

 I am to hear that the immediate cryoptocalypse has been postponed for now. Keep up the good work !! 
 As for the long-term outlook, I (being merely an amateur) wonder whether Impagliazzo’s five worlds may not be overly simplistic. Just consider a scenario in which P=NP (maybe even for reasonable polynomial orders) but only for absurdly large prefactors far beyond the Bekenstein bound of the observable universe. In this case, one could end up with Algorithmica in theory but Cryptomania for all practical purposes… 

 DavidM Says:

 Comment #122 December 1st, 2026 at 4:35 am 

 Scott #108: My understanding is those two options are sort of on a continuum, in that getting away from the ring structure would mean going from {large ring}^{small power} to {small ring}^{large power}, the limiting case of which is GF(2)^k i.e. classic unstructured LPN. 
 Incidentally is there anywhere I can find a simple explainer of how much the ring structure saves in cost/keysize? (i.e. how bad it would be to go to something like LPN) NS-D’s linked tweet says the computational cost scales as rank^2, but what about keysize (which I assume is usually the main issue in practice)? 

 Michael Says:

 Comment #123 December 1st, 2026 at 5:02 am 

 I really enjoyed the irony in ‘Ever call’! It can’t be helped if some readers don’t get it. 

 wb Says:

 Comment #124 December 1st, 2026 at 6:43 am 

 I guess most people are relieved that the paper is about post-quantum encryption and not about classical factoring … 
 … but perhaps they (we) should be worried that scalable quantum computers become a reality much faster than assumed, in only a few years from now, with the help of AI. 
I think q.c. is an obvious area for AI to work on. 

 Scott Says:

 Comment #125 December 1st, 2026 at 7:29 am 

 Dan Grey #119: Yes. The fact that the security assumptions underlying the main post-quantum crypto standards that the world was planning to rely on, had been seriously battered by an AI, was a bombshell , and was being treated as a bombshell by all the crypto colleagues who told me about it. 
 Thinking about it more, the impulse to dismiss this major cryptographic discovery as a “nothingburger” strikes me as yet another example of the pathological goalpost-moving that’s prevented people from being awed by anything an AI ever does, no matter how nutty and science-fictional an AI doing that thing would’ve been considered just a decade ago. 
 “Oh, it solved an Erdös problem? Doesn’t count, because that’s not real math, just a Hungarian combinatorics puzzle.” 
 “Oh, it proved the Riemann Hypothesis? Doesn’t count, because it’s all just abstract math, not anything that matters in the real world.” 
 “Oh, it seriously damaged the security case for NIST’s post-quantum crypto standards? Doesn’t count, because it hasn’t broken RSA, or done something else that’s exploitable right now.” 
 What makes me suspect that, when (not if) an AI does find some crypto vulnerability that’s exploitable right now, you’ll again have a reason why it doesn’t really count? 

 Rainer Says:

 Comment #126 December 1st, 2026 at 7:29 am 

 “why dance on the ledge? why not just accept the friggin’ larger key sizes, in exchange for a less structured lattice problem that’s less likely to admit some clever algorithm? And I never got an answer that fully made sense to me.” 
 On smart card controllers you have only about 64k RAM and 1Meg NVM (Flash size). 
Therefore, small key sizes is very important. 

 Scott Says:

 Comment #127 December 1st, 2026 at 7:37 am 

 Dan Grey #116: One more time, my “HOLY SHIT HOLY SHIT…” was referring to the determination of the matrix multiplication exponent, and related breakthroughs in circuit lower bounds building on VP≠VNP, which have finally made a proof of P≠NP itself a realistic prospect, for the first time in my life. 
 Can you read? Does it matter that any reading of my post will clearly show this to have been the case? 
 I should add that, for me, a proof of P≠NP would be at least ten times bigger news than a full classical break of RSA, which would almost seem like some random algorithmic accident by comparison. 

 Adam Treat Says:

 Comment #128 December 1st, 2026 at 7:49 am 

 Scott, 
 I wouldn’t waste too much more time with answering these. Those criticizing you now would never be happy. If you didn’t say what you knew, they’d say you were gate keeping info. When you said what you knew, they are unhappy that you didn’t know more about what they in particular care about. Which is usually a form of, “Don’t give me details and don’t bother me unless it affects my stock portfolio and/or my life directly.” Only later will they come to conclude that what you say might very well affect there life, but if they lack the ability to draw the inferences and prepare well, they’re going to criticize you for their lack of ability to deal with the uncertainty. 

 clayton Says:

 Comment #129 December 1st, 2026 at 7:52 am 

 Noah Stephens-Davidowitz #111: well, yeah, like, _duh_, that was all obvious to anyone who glanced at the paper 😳 jk thank you (and Scott!) so much for giving a bit of an explainer here, this is wonderful 

 Mathocalypse Slopcore Says:

 Comment #130 December 1st, 2026 at 7:54 am 

 Scott # 102. Glad you liked it! 
 FYI I knew nothing whatsoever about any of this until this weekend. I have no musical talent at all. Claude and I did the lyrics and storyboarding. Suno put it to music and did the scene generation and Claude put it all together with the text effects. Claude’s video editing skills are simply incredible – scary even. I had no idea. 

 Fan of the Blog Says:

 Comment #131 December 1st, 2026 at 8:05 am 

 Scott, 
 I’m seeing buzzing online that “Euclidean Geometry in the asymptotic spectra of tensors” (very recent OpenAI paper) is firmly outside of math’s “convex hull,” perhaps the first such example. Would you agree? 

 Isaac Duarte Says:

 Comment #132 December 1st, 2026 at 8:11 am 

 I, for one, am happy with the increased posting frequency here. I am also looking forward to the next “Ask me anything” session, so I could ask about your thoughts on how AI is impacting the soft arts (writing, paiting, translating…) and whether people are right to frown upon using LLMs for them. 
 Keep up the good work! 

 Fulmenius Says:

 Comment #133 December 1st, 2026 at 8:43 am 

 Scott #125 
 Calling it a nothingburger in this context is not goalpost moving. Yes, what Anthropic did was another significant theoretical achievement, which, by your own admission, poses exactly zero danger to the cryptography people actually use now or might use in the foreseeable future. Yet Anthropic did everything they could, save for direct lies, to fuel the psychosis proclaiming the end of the Internet security. It would have sufficed for them to clearly state: “No, we have not broken RSA, we have not proved factorization is in P, actually, we haven’t discovered any attack on any widely used protocol that could be implemented with the current level of technology”. But no, they pretended their discovery was so dangerous it needed a special committee to oversee its publication, instead of simply uploading it to arxiv. I don’t see any other explanation but hype for this behaviour, which has probably costed the global economy billions as a result of the panic. 

 Paul Says:

 Comment #134 December 1st, 2026 at 9:02 am 

 Just a note of appreciation Scott, you may not be perfect but its this imperfections that define humanit and the courage to stand and share it make you the hero we need Take care 

 The Selph Says:

 Comment #135 December 1st, 2026 at 9:23 am 

 The situation with math is as if we were living in a world where cartography was still about getting around uncharted territory on foot or canoes, with porters, hacking through jungles looking for trails and notable landmarks, painstakingly recording it all in notepads using lovely watercolor. 
And overnight we replaced it with satellites taking a thousand high resolution images from low orbit. 
The satellite imagery doesn’t tell you whether there’s a known trail to go from A to B but you’ll can potentially zoom in on any arbitrary tiny area. 

 Martin Says:

 Comment #136 December 1st, 2026 at 9:49 am 

 You wrote: 
 “yes, I’m virtually certain, from multiple reliable sources, that the AI labs are now sitting on one or more bombshells in that area. However, until I either see details or hear directly from someone at a lab, I feel much, much less confident about the specific nature of those bombshells. I do not wish to be responsible for spreading unverified rumors.” 
 In my own mind, for something to be a “bombshell” it needs to have immediate or near-term practical implication. What Anthropic has released so far is decidedly *not* a bombshell in my eyes. 
 There are three possibilities the way I see it: 1) we have vastly different definitions of “bombshell” and this quasi-polynomial quantum lattice result is the bombshell you were referring to; 2) you *did* spread unverified rumors and what you were lead to believe was a “bombshell” turned out to not be that significant; or 3) there’s another shoe which hasn’t dropped yet. 
 Which is it? 

 Martin Says:

 Comment #137 December 1st, 2026 at 9:52 am 

 Sorry, I should have read through the rest of the comments here because. It seems I’m not the first to ask, and it looks like this is the “bombshell”. 

 AG Says:

 Comment #138 December 1st, 2026 at 9:57 am 

 Mathematicians are being cast as the canary in the coal mine. This is a tragic role. Mathematicians — rather — are the first responders: first to confront the AI tsunami on behalf of everyone else. 

 Ted Says:

 Comment #139 December 1st, 2026 at 10:39 am 

 Scott, the classical Cobham’s thesis draws the boundary between tractable and intractable at polynomial time complexity (not at exponential time, as is often incorrectly claimed). So this quasipolynomial-time algorithm (with runtime 2^O((log n)^2) in n) would still be considered computationally intractable according to Cobham’s thesis, even setting aside the question of whether n or k should be thought of as the proper scaling parameter for the input size. 
 But you seem to think that this asymptotic scaling should be considered tractable. Where do you put the boundary between computationally tractable and intractable asymptotic scaling? Presumably it has to be somewhere well short of exponential, because the general-field number sieve scales subexponentially (in the broader sense of the word) as ~exp(n^(1/3) log(n)^(2/3)), and factoring is still considered safe against classical attacks. 
 Do you think that actually quasipolynomial time complexity should be considered the upper edge of computational tractability? Or maybe some faster-growing time complexity, like O(2^(n^\eps)) for all \eps > 0, i.e. subexponential in the narrower sense of the word? 

 Random Spectator Says:

 Comment #140 December 1st, 2026 at 10:43 am 

 Hey, just wanted to write that I really appreciate the work you put into this blog. I’ve been reading it for years. These days, I check it daily for updates and evolving context on all the amazing stuff happening. 

 Cam L. Says:

 Comment #141 December 1st, 2026 at 10:59 am 

 I think you’re making some kind of error when you say “refused to lie,” if there’s anything to criticize about what you did it’s “chose to respond.” Coulda just said nothing. I can’t say I know it’s the better course of action but it’s at minimum the best alternative to what you did. 
 i think there’s some kind of common wisdom about this with rumors especially. I always feel like exactly what’s gonna happen with rumors is kind of mysterious but they sure seem like a thing where everyone just saying what they heard sometimes makes some crazy fucking outcomes 

 Aaron Rotenberg Says:

 Comment #142 December 1st, 2026 at 11:03 am 

 Fan of the Blog #131 
There’s a claim by David Bryant that OpenAI’s “Euclidean geometry in the asymptotic spectrum of tensors” paper is in fact substantially similar to prior work he was involved in. See page 10 of this program : 
 > […] In the words of Chat GPT Astral: “The overlap is substantial, and the November 24 manuscript should cite the diversity literature. …. ”. The fact that the manuscript includes several of our published results without citation and uses the same notation as us is a bit of a smoking gun. […] 
 I have no knowledge or opinion on the matter, but it’s worth calling attention to. If for no other reason than – if they are in fact closely related – then people looking to build on the techniques used in OpenAI’s new lower bound results should also look at Bryant and Tupper’s Diversity Theory work to see if there are relevant foundations. 

 Scott Says:

 Comment #143 December 1st, 2026 at 11:29 am 

 Fulmenius #133 and Martin #136: Here’s a thought experiment. Suppose that—as I consider overwhelmingly likely on priors, no private information needed—an AI lab does discover some cryptanalytic attack within the next year or so that’s immediately exploitable. 
 Would you then accuse Anthropic, or me, of having “fueled a psychosis,” spread “hype,” or caused “panic”? Or would you instead say: oh, turns out they were right after all that the AI threat to cryptography was a big deal that would rapidly become a bigger and bigger deal? And while both Anthropic and Scott made mistakes in how they handled the PR around the first major cryptanalytic discovery made by an AI (that we know about), fundamentally they were both struggling with how to communicate the truth about something actually important? 
 In other words: how much of the “hype / panic / psychosis” accusation rests on the unstated assumption that AI cryptanalytic attacks are obviously going to remain impractical, so that the most important part is not to “frighten” anyone about the prospect of such attacks becoming much more practical rather soon? 

 After Musk’s RSA rumor, Anthropic says unreleased Claude found a theoretical post-quantum attack - LJ News Opinions Says:

 Comment #144 December 1st, 2026 at 11:38 am 

 […] attack lands. These are the new locks that, in the words of University of Texas computer scientist Scott Aaronson, people “had been switching to, on the advice of standards bodies like NIST.” The National […] 

 Prasanna Says:

 Comment #145 December 1st, 2026 at 11:57 am 

 Scott#143 
Do you think the current wave of cyber attacks on 3 letter agencies and other defence organizations is some AI discovered weakness and indeed a cryptanalytic attack? 

 Harsh Says:

 Comment #146 December 1st, 2026 at 12:03 pm 

 Scott, “I can’t verify that” would have been an honest answer. You chose to repeat the factoring rumour on your blog, then told readers the next day you were “virtually certain” the labs had “one or more bombshells” in cryptography. You gave people a reason to connect those dots. How is it fair to criticise others for fuelling speculation without owning your part in it? 

 Scott Says:

 Comment #147 December 1st, 2026 at 12:24 pm 

 Harsh #146: You are being unduly … harsh. 
 I explicitly distinguished the “one or more bombshells” that I knew the AI companies were sitting on from Factoring in P, which I called a rumor that I had heard but couldn’t confirm and that may have resulted from a game of Telephone. (At that point, I genuinely wasn’t sure how much to credit the rumor.) 
 And then, as soon as I realized that people on Twitter were “connecting those dots” — in other words, wildly misinterpreting what I wrote — I wrote multiple posts to clarify things as much as I could without upstaging Anthropic. 
 In retrospect, it probably would’ve been better if I’d just said outright, “look, the thing that they’re sitting on is a quasipolynomial-time quantum attack on currently deployed forms of lattice cryptography albeit with impractical constants, it’s an open secret in academic cryptography,” however unhappy with me that would’ve made people at Anthropic and CIRG. 

 doesntmatter Says:

 Comment #148 December 1st, 2026 at 12:36 pm 

 I hope you ignore the trolls. They’re idiots and not worth your time. Your blog is a rare haven in the tsunami of slop and sheeple that is today’s internet. Also since at this point I’m just saying affirmations for what it’s worth I also think you’re a quite compelling public speaker. The first time I ever heard about complexity theory was a podcast I heard in high school where you were on as a guest. I can’t remember anymore what show it was but it made me fall in love with the topic. 

 Harsh Says:

 Comment #149 December 1st, 2026 at 12:49 pm 

 Scott #147: I agree with your last point, and I’d apply it equally to the AI labs and to researchers with firsthand knowledge of the result. I think the public is always better served when people say plainly what they know. In this case, naming the actual result and explaining its practical limits would have given readers a way to judge its significance for themselves. The word “bombshell” told them how big you thought the news was while leaving them to guess what it was. 

 Alexandre Baldé Says:

 Comment #150 December 1st, 2026 at 1:08 pm 

 Two brief remarks: 
* I posted #105 before browsing the thread to see others had commented about Hoskinson before me; apologies for the oversight 
* Prof Aaronson, I see that you changed the previous line to “cryptocurrency executive”. I am not implying you did so in deference to me, but I am grateful you considered my previous comment (along with others’!) 

 asdf Says:

 Comment #151 December 1st, 2026 at 1:19 pm 

 As soon as it became clear that the bombshell was a quantum attack on a PQ algorithm, it was obvious that there was no reason to keep the world on the edges of its seats. I’m not claiming you could personally have done anything better, but Fulmenius #133 seems right about Anthropic. As a historical analogy, it was never secret that 56-bit single DES could be brute forced with enough resources. Single DES was phased out, maybe not soon enough, maybe it shouldn’t have been standardized in the first place, but there weren’t any bombshells claimed. 

 BasicQuestion Says:

 Comment #152 December 1st, 2026 at 1:42 pm 

 You never mentioned if the results surprised you. Do you expect breakthroughs in your own areas of Boson Sampling which are basis of quantum supremacy to impact cryptography? 

 Thomas Debris-Alazard Says:

 Comment #153 December 1st, 2026 at 2:43 pm 

 The ML-KEM scheme has fixed a n=256, and growing k=2,3,4, giving respectively MLKEM-512/768/1024. Therefore I do not think presenting the attack as quasi-poly with a large constant is asymptotically valid. It’s rather super-(duper)-exponential, maybe with a small constant due to k=d/256. 

 hasher Says:

 Comment #154 December 1st, 2026 at 2:56 pm 

 Scott, I just wanted to say thank you. Your writing has been something of a guiding light for me during this AI era, and honestly part of what kept me sane. For a long time it felt like most experts were brushing off what AI is doing in math and elsewhere, calling it stochastic parrots or fancy autocomplete while A(G)I was happening right before our eyes. It started to feel surreal. Seeing someone at your level say plainly that this is astonishing, was a huge comfort. I’m sorry about the abuse you’ve taken this week. From where I’m sitting, you handled it with honesty and integrity. Please keep writing the way you do. 

 Adam N. Says:

 Comment #155 December 1st, 2026 at 3:02 pm 

 All this teasing, rumours and gossip, and we end up with a nothingburger that does nil except make NIST look stupid or corrupt and DJB vindicated (re hybrids), admittedly not a high bar. Makes one think if something else is at play. 

 Adam Treat Says:

 Comment #156 December 1st, 2026 at 3:06 pm 

 Sigh. People complaining about you using the word “bombshell” are saying *you* are responsible for them *misinterpreting* and reading into something you did not say. You own them *nothing!* This is and was a *bombshell* in my and many others reading as well. 

 anon-hummus Says:

 Comment #157 December 1st, 2026 at 3:09 pm 

 I’m confused – the “HOLY SHIT HOLY SHIT…” was about this? 

 Scott Says:

 Comment #158 December 1st, 2026 at 3:24 pm 

 Adam N. #155: 
 (1) This is clearly at least a something burger. To my knowledge, it’s the first substantive cryptanalytic attack [ADDED: on an accepted cryptographic standard] discovered by an AI, at least that the world knows about! And I’ll bet everything I own that it won’t be the last. 
 (2) DJB seems obviously right about the desirability of hybrid systems. I wonder if this is the first nontrivial issue where he and I have ever agreed? 🙂 

 The Selph Says:

 Comment #159 December 1st, 2026 at 3:42 pm 

 Scott #156 
 “ it’s the first substantive cryptanalytic attack discovered by an AI, at least that the world knows about!” 
 Wrong. 

 Scott Says:

 Comment #160 December 1st, 2026 at 4:01 pm 

 The Selph #157: Alright, there were the AI attacks on HAWK and SpoC-128 from July of this year. From what I gather, though, those were submissions to NIST but had not been accepted by NIST as cryptographic standards? Will edit the comment to clarify. 

 Nabam Says:

 Comment #161 December 1st, 2026 at 4:06 pm 

 I really have no means of telling how it would interfere with your incentives – including the understandable desire to both remain sane and actionable and keep your inbox at bay – but may I suggest that it could be helpful to have some guidance as to whether the steps of a (now maybe possible) proof of np unequal to p (as still conjectured by most knowledgeable experts) might involve some “bombshells” as well along the way, presumably by means of the mechanism which you dubbed “ironic complexity theory” in your survey on the subject? 
 But given the stakes – for everything and everybody involved – I understand perfectly well if you decide that this is a subject for a paper or a talk, not for this blog. Or maybe even an X-rated subject. It would be perfectly possible to call it that. Which – of course! – would be very interesting in itself. Really fancy times for meta guesses as well… 

 Nabam Says:

 Comment #162 December 1st, 2026 at 4:31 pm 

 No. 159 cont’d: let me be slightly more specific in two ways. 
 First, a concrete question is whether current industry standards in cryptography might be among the “collateral damage” of such a proof of np unequal to p, “ironically”, as it were. 
 Second, there’s a fun question about meta guessing itself. This being REALLY fancy times, they might ALSO give rise to some fun extensions of Kripke’s modal logic, let’s say enhancing some semantic theories that can be useful for epistemology. In a sense, it would be pretty odd if an AI “summer” went without improvements on that front, wouldn’t it? 

 Scott Says:

 Comment #163 December 1st, 2026 at 4:39 pm 

 anon-hummus #157: 
 I’m confused – the “HOLY SHIT HOLY SHIT…” was about this? 
 No, you dumbass. As I already reminded multiple people (and as you can clearly see from the post), “HOLY SHIT HOLY SHIT…” was about the spectacular progress toward a proof of P≠NP, including VP≠VNP and the determination of the matrix multiplication exponent. I care a lot more about proving P≠NP, than I do about the relatively “accidental” question of whether Factoring happens to be in P. 

 a recent blog reader Says:

 Comment #164 December 1st, 2026 at 4:41 pm 

 I am very much enjoying your writing, and find it perfectly tuned to the moment that your last several posts have covered some of the world’s most advanced math and human feelings in equal measure. 
 Thank you for putting the the time, effort, and personal vulnerability into daring to explain things to a room full of millions. The number of people who are reading and cheering for you, who enjoy hearing your voice, vastly outnumber the weird angry detractors. 

 Nabam Says:

 Comment #165 December 1st, 2026 at 5:06 pm 

 @ Scott 157: let’s say this is proof why it’s hard to answer the trolls correctly. 
 Because calling Factoring accidental is the kind of thing that fills your inbox “beyond desire”. 
 But you’re safe. Here’s why: if Factoring were in P, then chances are the RH would not have remained open for 167 years. That’s not a proof. But a darn good guess. 
 In the terminology of Hawking-Hertog, 167 years ago the “hardness” of the RH was a “frozen accident” and as such was almost indistinguishable from Factoring. RH is solved, Factoring isn’t. But if it were in P, we would probably observe a different universe. 
 Applications to quantum gravity are welcome. 

 Viktor Dukhovni Says:

 Comment #166 December 1st, 2026 at 5:47 pm 

 On the topic PQ/T hybrids, vindication and DJB, nothing in the announced result specifically supports deploying said hybrids. Any PQ algorithm that may weaken ML-KEM and/or ML-DSA requires quantum computers that are sure to break RSA and ECDSA. 
 For PQ/T hybrids to be warranted there’d need to be a **classical** attack on the new PQ scheme, not a quantum attack that would already break the Traditional scheme. The AI labs might invent such an attack, before quantum computers arrive, but they could equally find classical attacks that break the traditional schemes. We don’t know… Either way it is too early to declare vindication. 

 steve Says:

 Comment #167 December 1st, 2026 at 6:10 pm 

 Martin #136: I definitely disagree with you on this. As someone with decades of experience working in the theoretical CS and cryptography research communities, I do consider this result to be a “bombshell.” In that research community, practicality or application is frankly just not an important measure of the worth of a result and whether it is a “bombshell.” Did we gain understanding? Did previous assumptions get shattered in unexpected ways? Yes and yes. 
 I’d put it this way: some people considered the disproof of the Exponential Time Hypothesis a bombshell, because it proved that a long-assumed hypothesis was false. The improvement in known time complexity in that case was far, far less significant than in this new result. Going from assumed exponential time to quasi-polynomial is HUGE. Not in practice, but it’s huge in our understanding of the problem. That’s what matters in this research world. Unfortunately, the reach of Scott’s comment got far outside the theoretical CS world, where a lot of people seem to think that if something doesn’t have immediate impact on practice then it’s not important. 

 Lou Scheffer Says:

 Comment #168 December 1st, 2026 at 6:53 pm 

 Scott #163: I think you are perhaps suffering from a personal bias. 
 From the 20,000 foot level, article reads “HOLY SHIT … lower bounds … factoring”. I completely agree that *from your point of view* the HOLY SHIT applies to the lower bound, not the factoring, for exactly the reasons you stated (we had no methods for this, it’s a completely new technique, progress towards P vs NP, etc.) 
 But to the average reader (even the reasonably technically competent reader) it’s exactly the opposite. Improved factoring could lead to huge banking/security/etc issues even though it would not be too surprising to a theorist. Lower bounds, in contrast, seem only of interest to a few theorists. And even if the are well-versed enough to see this as step towards P != NP, that too seems unimportant (after all, we strongly suspect it’s true anyway, so a proof would have few practical implications). 
 So I think when you are surprised, you are mis-reading the audience. 

 Scott Says:

 Comment #169 December 1st, 2026 at 7:28 pm 

 Lou Scheffer #168: I’m not suffering from personal bias, the rest of the world is! 😀 
 If people can’t accept that I’d be more excited by the most significant progress in decades toward proving P≠NP than by some break of this or that cryptosystem largely chosen by accident of history — even after I’d clearly and explicitly told them as much — then it’s like, why are they reading a theoretical computer scientist’s blog in the first place? 

 Cat Paws Says:

 Comment #170 December 1st, 2026 at 7:46 pm 

 Scott, I love your writing! Been a fan for a while. 
 All those HackerNews comments can mostly be summed up by saying you engage with haters and trolls too much, which is true; they’re not worth your time. 
 I do think you could have and should have said “the thing that they’re sitting on is a quasipolynomial-time quantum attack on currently deployed forms of lattice cryptography albeit with impractical constants” – since so many people knew, I don’t think there was any reason to keep it secret or that anyone could have been upset. It probably would not have been the first internet comment to say that! 
 I wanted to ask – do you think there are likely any other bombshells they are sitting on? 
 and, say they found Factoring is in P. What course of action should they take at that point? 

 Dacyn Says:

 Comment #171 December 1st, 2026 at 9:04 pm 

 Scott, what probability would you give for factoring being in P? (If this depends too much on private information, pretend I asked you a week ago or whenever) 

 Scott Says:

 Comment #172 December 1st, 2026 at 9:06 pm 

 Dacyn #171: I’ve given it 50/50. Unlike P≠NP, I don’t feel like there’s any “deep, structural” reason for factoring to go one way or the other. 

 Dacyn Says:

 Comment #173 December 1st, 2026 at 9:52 pm 

 Scott #172 thanks for the answer! 

 clayton Says:

 Comment #174 December 1st, 2026 at 10:35 pm 

 Scott #172: surely if your prior had been 50/50 on factoring being in P, and you believe a nontrivial amount of Claude-hours have gone into searching for a fast algorithm, and you haven’t heard a reliable rumor that they’ve found it, then you must update more towards factoring being hard, right? (This a superposition of {a gotcha question to suss out more rumors} and {a semi-serious request for more rigor and consistency in your epistemology}) 

 Tu Says:

 Comment #175 December 1st, 2026 at 11:29 pm 

 Noah Stephens-Davidowitz #111 you are the man! 

 Tu Says:

 Comment #176 December 1st, 2026 at 11:30 pm 

 I want to go on record: 
 I do not think that factoring is in P. 
 In case it is not already clear from reading this comment, I am too dumb to figure out how to hash this prediction, let alone salt it. 

 Max Says:

 Comment #177 December 1st, 2026 at 11:46 pm 

 I learn a lot from your blog posts and generally appreciate your online temperament and sense of humor. Thanks for keeping the posts going and putting up with the nasty mean people >:( 

 Prasanna Says:

 Comment #178 December 2nd, 2026 at 12:53 am 

 The most authentic naysayer for the current AI revolution, still sticking to his guns, says the “physical world” impact will be minimal. 
 https://www.youtube.com/shorts/t7EX8oc21eU 
 Given that these AIs, in spite of such impressive breakthroughs on theoretical/digital side, have not had such demonstrable improvements on the engineering side – building better batteries, aircraft engines, improvements in internal combustion engines, better solar panels, wind turbines, better semiconductor chips across the board etc etc. There should have been a flurry of improvements by now, given the economic and competitive advantages for corporations. Note that this is about the current genre of LLM+RL based AI , not the traditional ML/AI based approaches already being used. 
Also these don’t need breakthrough technologies to be invented, but more of incremental progress to be achieved. 
Even in digital physical overlap world, its hard to see such improvements being talked – from Amazon, Uber etc 
Case in point : The melting pot of all these technologies – Tesla self driving cars – with an obsessive founder to back it – should have seen dramatic improvements by now 

 Raoul Ohio Says:

 Comment #179 December 2nd, 2026 at 1:00 am 

 Steve #167: 
 so in the theoretical CS and cryptography research communities “practicality or application is frankly just not an important measure of the worth of a result”? 
 I am going to guess that practical application is actually of interest to a lot of people and agencies. 
 maybe it is time to have Pure cryptography and Applied cryptography? 

 asdf Says:

 Comment #180 December 2nd, 2026 at 1:42 am 

 “To tell if a number of 15 or 20 digits is prime or not, all time would not suffice for the test, whatever use is made of what is already known.” 
 — Marin Mersenne, 1644 

 Manuel Says:

 Comment #181 December 2nd, 2026 at 2:21 am 

 Trail of bits has published an FAQ that I find pretty balanced: https://blog.trailofbits.com/2026/12/01/answering-your-questions-about-anthropics-lattice-cryptography-results/ 
 This can be both unimportant to the layperson right now, pretty important for actual cryptographers right now, possibly important for crypto implementers & devops teams in the medium term, etc. 
 Structured lattice crypto (at the sizes we use today) is not practically broken right now, but this should cause us to update our perceived probability that it might be in the not-too-distant future. 

 Fulmenius Says:

 Comment #182 December 2nd, 2026 at 2:40 am 

 Scott #143 
 But I already believe LLMs might discover cryptography-related math that would be dangerous if published. Exactly zero % of my calling the Anthropic release a “nothingburger” rests upon the assumption that they can never ever discover anything dangerous, because I simply don’t hold such an assumption. On the contrary, if I believed that, I would blame the Internet stupidity for believing an obvious unsubstantiated falsehood. The fact that Anthropic/OpenAI pose a credible threat is precisely the reason why their behaviour is so infuriating! 
 Again, they might discover something truly dangerous some day (well, counting their models and the fact that human intellectual labour can largely be automated in the near future, they already have), but this wasn’t the case here. Yet they deliberately behaved as if it was , calling their discovery an “incident”, not disavowing the rumors that they broke encryption, assembling a group of experts and “experts”, etc. Again, I don’t see a single explanation for this behaviour other than market manipulation, and I don’t buy this “ah they are just dummy smol beans, it was just poor communication from their side” narrative. This is (excuse me) not rocket science, they understood perfectly that their discovery posed no immediate danger to anyone. What’s worse, when eventually they do discover something that is actually dangerous, nobody will believe them at first because of such stunts. 

 Leave a Reply 

 You can use rich HTML in comments! You can also use basic TeX, by enclosing it within $$ $$ for displayed equations or \( \) for inline equations. 

 Comment Policies: 

 After two decades of mostly-open comments, in July 2024 Shtetl-Optimized transitioned to the following policy:

 All comments are treated, by default, as personal missives to me, Scott Aaronson---with no expectation either that they'll appear on the blog or that I'll reply to them.

 At my leisure and discretion, and in consultation with the Shtetl-Optimized Committee of Guardians , I'll put on the blog a curated selection of comments that I judge to be particularly interesting or to move the topic forward, and I'll do my best to answer those. But it will be more like Letters to the Editor. Anyone who feels unjustly censored is welcome to the rest of the Internet.

 To the many who've asked me for this over the years, you're welcome! 

 All comments are placed in moderation and reviewed prior to appearing.
 You'll also be sent a verification email to the email address you provided. YOU MUST CLICK THE LINK IN YOUR VERIFICATION EMAIL BEFORE YOUR COMMENT CAN APPEAR. WHY IS THIS BOLD, UNDERLINED, ALL-CAPS, AND IN RED? BECAUSE PEOPLE ARE STILL FORGETTING TO DO IT. 
 This comment section is not a free speech zone . It's my, Scott Aaronson's, virtual living room. Commenters are expected not to say anything they wouldn't say in my actual living room. This means: No trolling. No ad-hominems against me or others. No presumptuous requests (e.g. to respond to a long paper or article). No conspiracy theories. No patronizing me. Comments violating these policies may be left in moderation with no explanation or apology. 
 Whenever I'm in doubt, I'll forward comments to Shtetl-Optimized Committee of Guardians , and respect SOCG's judgments on whether those comments should appear.
 I sometimes accidentally miss perfectly reasonable comments in the moderation queue, or they get caught in the spam filter. If you feel this may have been the case with your comment, shoot me an email.
 -->

 Name (required) 

 Mail (will not be published) (required) 

 Website 

 XHTML: You can use these tags: <a href="" title=""> <abbr title=""> <acronym title=""> <b> <blockquote cite=""> <cite> <code> <del datetime=""> <em> <i> <q cite=""> <s> <strike> <strong> <sup> <sub> <ul> <ol> <li> -->

 Δ 

 Shtetl-Optimized is proudly powered by WordPress Entries (RSS) 
 and Comments (RSS) .
