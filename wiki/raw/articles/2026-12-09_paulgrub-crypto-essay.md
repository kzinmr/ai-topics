---
title: Un cri de Coeur chiffre (Paul Grubbs)
source: https://web.eecs.umich.edu/~paulgrub/essay.html
date: 2026-12-09
type: raw
sha256: 23e56b1a0eede19a7c27432069f8fbb6a5f5db6d199e05097be75bf9d3965706
---

Large language models are proving to be extraordinarily powerful instruments of scientific and mathematical discovery. Cryptography, and in particular cryptanalysis, is no exception. The events of the past several months have made this abundantly clear: AI-assisted cryptanalytic discoveries have already been deemed sufficiently serious to prompt urgent calls from the US government for migration away from widely deployed cryptography. 

 In the wake of these discoveries, there have been increasingly sweeping proposals to restrict the use of LLMs for cryptographic research. What appears to have begun as internal restrictions at frontier AI laboratories has evolved into a matter of increasing government involvement. The precise scope of these restrictions, and the mechanisms by which they would be enforced, remain unclear. But I am already hearing from colleagues whose attempts to use frontier models for ordinary academic cryptographic research are being rebuffed, in some cases for work that these same models would readily have assisted with only weeks ago. Even as this essay was being written, Anthropic announced sweeping new restrictions on the usage of their LLMs for cryptography. 

 The thesis of this essay is simple: although the safety concerns motivating these restrictions are legitimate, the restrictions now being contemplated could be nothing short of a catastrophe for public cryptographic research. Over the long term, they could allow the National Security Agency to accomplish in one fell swoop what it has sought at various points over the past half-century: the strangulation of independent, and especially academic, research in cryptography. 

 The NSA could win the next Crypto War without firing a shot, all in the name of AI safety. 

 In the remainder of this essay, I'll explain the timeline of recent interactions between governments, the tech industry, AI labs, and academic cryptographers. I'll then explain why these proposed restrictions would be so damaging, suggest some alternate approaches, and end by giving the reader some suggestions on next steps. 

 Timeline and proposals 
 Impact of restrictions 
 What's the right approach? 
 What can I do about this today? 

 1. Timeline and proposals 

 On December 2, the NSA called for an immediate transition to post-quantum cryptography , citing previously undisclosed discoveries by frontier AI companies affecting deployed cryptographic systems. The same day, the White House, NSA, and CISA issued a joint statement acknowledging the discoveries, and a group of major technology companies endorsed accelerated migration. 

 Within days, the conversation turned from migration to restriction. The Financial Times reported on December 4 that the NSA had asked frontier labs to pause their cryptographic investigations and confine further work to small teams cooperating with the agency. On December 5, OpenAI and Anthropic jointly acknowledged undisclosed weaknesses in deployed cryptography, and announced restrictions on access to their findings, the withholding of their research methods, and additional safeguards on their models. On December 6, Axios reported that these discussions between government and industry had been under way since the summer, and Reuters reported that the NSA is weighing security clearances for sensitive AI-assisted cryptographic research, limits on commercial users' cryptanalytic capabilities, and privileged NSA access to discoveries. The same day, Sam Altman endorsed government authority over sensitive cryptographic research and its dissemination. On December 7, the New York Times identified elliptic-curve cryptography as an area of concern. 

 On December 8, Microsoft president Brad Smith proposed that certain dangerous AI capabilities, explicitly including the ability to break encryption, might be reserved for government institutions and national laboratories ( AP ). He also called for mandatory government testing of advanced models and customer verification requirements for cloud providers. The NSA responded that its collaboration with AI laboratories is meant to protect their research and personnel from foreign espionage, and denied that it seeks to slow technological progress. (They then said that they have a very nice bridge they can sell us for a reasonable price.) 

 In short, what began as a muted buzz of discussion has crescendoed into a deafening roar from frontier labs, major industry players like Brad Smith, and the government. Incredibly, even as this essay was being drafted, Anthropic announced new restrictions on cryptography . The scope of the new restrictions is still unclear, but Anthropic's own announcement concedes that the safeguards, which apply to all customers, "may block some non-violative work, including the design of new cryptography and math research that overlaps with it, like number theory and computational complexity theory." 

 Anthropic's Usage Policy now prohibits "using Claude to develop novel or improved methods to break widely used cryptography, or to solve the mathematical problems its security relies on." The new safeguards cover "research aimed at finding new ways to break widely used cryptography, such as attacks on today's standard algorithms, their post-quantum replacements, or the design of secure communication protocols," and they apply to "all customers, including those in the Cyber Verification Program." According to Anthropic, the changes "aren't intended to restrict adding encryption to an app, developing non-cryptographic quantum algorithms, or finding bugs in cryptography code," and are expected to "affect less than 0.006% of sessions on Opus." Anthropic also acknowledges that the safeguards may "flag permitted work by mistake." 

 Anthropic's announcement chills me to the bone. Next I'm going to try to make the case that you should feel the same. 

 2. Impact of restrictions 

 Broad restrictions on LLM-assisted cryptographic research would be an unmitigated disaster. To understand why, it is worth considering their effects on both industry and academia, over both the short and long term. 

 Industry 

 In the near term, poorly designed model safeguards would almost certainly impede efforts to mitigate the very cryptanalytic discoveries that prompted these safeguards in the first place. Understanding the implications of a cryptanalytic result, identifying vulnerable systems, evaluating alternative constructions, and designing secure replacements are all activities for which frontier LLMs could be enormously valuable. To deprive the engineers responsible for securing the Internet of these tools, at precisely the moment when they are most needed, would be an extraordinary own goal. 

 Over the longer term, American technology companies, and in particular their research laboratories, risk becoming considerably less innovative than their foreign counterparts because they have been denied access to modern scientific instruments. I suspect that companies like Google and Oracle will be able to negotiate exceptions for themselves, obtaining access to versions of frontier models with fewer restrictions. Smaller companies, startups, and independent researchers will be shit out of luck. Among other things, this would constitute a substantial new barrier to entry in the information security industry. 

 Academia 

 In the near term, the consequences for academia will appear comparatively trivial. A bunch of cranky assholes, your author chief among them, will bitch and moan about having to go back to working out their proofs with pen and paper and reading LaTeX package documentation. Nobody outside the field will notice or care. Why would they? 

 In the medium term, some American cryptographers may decamp to European universities, where they hope to enjoy fewer restrictions on their research and free health care. Others will leave academia for frontier AI laboratories, where they will conduct increasingly secretive, effectively classified cryptographic research, punctuated by the occasional global shitstorm when the existence of a particularly interesting result becomes public knowledge. 

 Some of the best young cryptographers from around the world, many of whom would ordinarily come to the United States for their graduate studies, will instead elect to study elsewhere or stay in their home countries. Xi Jinping will be happy. 

 It is the long-term consequences for academia, however, that I find genuinely frightening. 

 As LLMs become increasingly powerful scientific instruments, the expectations placed upon scientists will evolve accordingly. Academic researchers will be expected to produce more results, pursue more ambitious research programs, and accomplish things that would have been prohibitively labor-intensive only a few years earlier. The competition for faculty positions, research funding, and talented graduate students will reflect this new reality. 

 Cryptographers, starved of the same resources available to their peers in adjacent disciplines, will publish less, raise less money, and recruit fewer students. Computer science departments will become less interested in hiring cryptographers, who will appear considerably less productive than researchers in other areas of computer science. The most ambitious undergraduates will gravitate toward fields in which the possibilities for scientific discovery are expanding, rather than contracting. 

 As the number of academic cryptographers dwindles, fewer universities will be able to offer courses in cryptography, or even competently teach the subject as part of broader courses in computer security. This, in turn, will diminish the pool of prospective cryptographers and security engineers. 

 Over the course of a generation, a self-reinforcing process of institutional decline could effectively extinguish public cryptographic scholarship in the United States, which has for decades been the world's preeminent center of cryptographic research. 

 On the bright side, our great research universities will have a few hundred thousand extra dollars to put toward football coach buyouts. 

 Xi Jinping and J. Edgar Hoover dance a merry jig together in hell. 

 Why can't cryptographers simply use models from other providers? 

 Perhaps we can. There are increasingly capable models produced by Chinese and European laboratories, and there is already some evidence that Chinese frontier laboratories are willing to make their models available to cryptographers. 

 But aside from the present disparities in research capabilities between these models and the best American models, there is no particular reason to assume that restrictions will remain confined to American model providers. A government sufficiently concerned about the cryptanalytic capabilities of commercially available LLMs might well contemplate restrictions on any provider offering access to American customers, analogous in spirit to the controls on cryptographic software that we saw during the original Crypto Wars. 

 Whether such restrictions are legally or practically feasible is a separate question. It would be extraordinarily shortsighted to predicate the future of an American scientific discipline on the assumption that the US government will permit its practitioners to circumvent restrictions on domestic scientific instruments by purchasing access to their foreign equivalents. 

 Won't comparably capable open-weight models be available in six months anyway? 

 Maybe. I sincerely hope so. The availability of sufficiently powerful open-weight models would considerably ameliorate many of the problems I am describing. 

 But running these models at the scale required for serious scientific research is expensive, and the model itself is only one component of a sophisticated LLM-assisted research system. The frontier laboratories are investing enormous sums not only in developing better models, but also in developing the reasoning infrastructure, agentic scaffolding, tool integrations, and inference-time techniques that allow those models to solve difficult problems. Reproducing this infrastructure is not a weekend project. 

 Furthermore, a relatively consistent lag between open-weight and proprietary models, even one of only six months, could have increasingly significant consequences for scientific competitiveness as the capabilities of these systems improve. Six months is a long time in a rapidly advancing research field, particularly if the researchers with access to the best models are themselves using them to accelerate the development of subsequent generations of models. 

 There is also no guarantee that the present relationship between proprietary and open-weight model capabilities will persist. It would be prudent for cryptographers to invest in open-weight models, but profoundly imprudent to assume that their existence absolves us of the need to preserve access to frontier models. 

 Cryptographers got along perfectly well without LLMs until eighteen months ago. Why should this be such a big deal? 

 This is perhaps the most superficially reasonable objection to my argument. 

 In the short term, many of us have already substantially reorganized our research workflows around the availability of LLMs, and frontier models in particular. Forcing us to undo this work, or to develop alternative workflows using less capable tools, would constitute a tremendous collective waste of time. 

 But this is not my principal concern. The fundamental problem is one of relative , rather than absolute, scientific productivity. 

 Imagine that a new mathematical instrument becomes available tomorrow that increases the research productivity of mathematicians tenfold. Imagine further that the government, for whatever reason, decides that algebraic geometers are not permitted to use this instrument. 

 The algebraic geometers have not become any worse at algebraic geometry. They can still produce beautiful mathematics using the same methods they have used for decades. But they now inhabit a scientific ecosystem in which everyone else is operating under an entirely different set of expectations about what a researcher can accomplish in a given amount of time. 

 How many talented young mathematicians will choose to study algebraic geometry under these circumstances? How many departments will prioritize hiring algebraic geometers? How many interdisciplinary grant proposals will be written with algebraic geometers as collaborators? 

 Academic cryptography does not exist in a vacuum. We compete with other scientists for students, money, jobs, institutional resources, and intellectual attention. It is entirely possible to destroy an academic discipline without prohibiting its practice, simply by denying its practitioners the means to remain competitive with their peers. 

 Surely the proposed restrictions will affect only cryptanalysis of deployed schemes, and not ordinary academic cryptographic research? 

 There is something about cryptography and cryptanalysis that I suspect is poorly understood outside our discipline: they are not two independent scientific activities. They are, in a very important sense, the same activity. 

 Just as an architect must understand what makes buildings fall down in order to design buildings that do not fall down, a cryptographer must deeply understand how cryptographic constructions fail in order to design constructions that do not fail. An understanding of cryptanalysis is not an optional component of a cryptographer's education. It is a prerequisite for doing competent cryptographic research. 

 Indeed, modern cryptography's emphasis on the methodology of provable security has baked the construction of attacks into the intellectual DNA of the entire discipline. A cryptographer attempting to prove the security of a new construction will typically do so by demonstrating how an attack on that construction can be transformed into an attack on some underlying cryptographic primitive or hardness assumption. 

 In other words, when I sit down to prove that my new cryptographic construction is secure, a substantial part of my job is to design a cryptanalytic attack. This is not a metaphor, nor is it merely analogous to designing an attack. It is quite literally what I am doing. 

 There is a second, equally important point. One of the most valuable contributions of public cryptographic research is the discovery of previously unanticipated ways in which deployed cryptographic systems can fail. Some of the most consequential breakthroughs in the history of our discipline have involved not the development of better algorithms for solving familiar mathematical problems, but the identification of entirely new ways of thinking about what it means for a cryptographic system to be secure. 

 Consider Paul Kocher's seminal work on side-channel attacks, or Serge Vaudenay's work on padding oracle attacks. Both emerged from the independent, public cryptographic research community. Both fundamentally changed our understanding of the security of cryptographic systems. Both had enormous consequences for the security of deployed systems, and ultimately for the security of the Internet. 

 Would an academic attempting to undertake either of these investigations today, with the assistance of a frontier LLM, be able to do so under the restrictions now being contemplated? Would the model participate in a line of inquiry whose express purpose was to discover previously unknown vulnerabilities in ubiquitous cryptographic protocols? And if not, how exactly are we supposed to discover the next class of vulnerabilities before our adversaries do? 

 Nor is this a hypothetical concern. Anthropic's new safeguards cover "research aimed at finding new ways to break widely used cryptography, such as attacks on today's standard algorithms, their post-quantum replacements, or the design of secure communication protocols." Read the list carefully: its third item is not attacks on protocols, but "the design of secure communication protocols" itself. Taken at its word, Anthropic's policy places constructive protocol design, the bread and butter of applied cryptography, within the scope of its cryptanalysis safeguards. And even on the most charitable reading, the restriction is defined by the aim of the research rather than by a list of named schemes, and research aimed at finding new ways to break widely used cryptography is precisely what Kocher and Vaudenay were doing. 

 Finally, designing effective model safeguards is extraordinarily difficult. The AI safety community knows this better than anyone. Even a narrowly written restriction on cryptanalysis of widely deployed schemes could have an enormous practical footprint if the model cannot reliably distinguish between a legitimate mathematical investigation, a security proof, an attempt to improve a cryptographic standard, and an effort to compromise a deployed system. 

 Any argument for these restrictions that depends upon model safeguards being able to make these distinctions with high reliability is, in my view, simply not grounded in the present reality of AI safety. 

 The next Crypto War 

 We should understand the NSA's reported proposals for what they represent: the beginnings of a new Crypto War, one whose battleground is the scientific landscape, and consequently the public Internet, of the future. 

 I believe the potential stakes of this conflict are considerably higher than those of the fights over Chat Control, exceptional access legislation, or even the key escrow mandates and export controls of the 1990s. They are higher, too, than those of the battles over the freedom to publish cryptographic research in the 1970s and 1980s. 

 Those earlier controversies were principally concerned with who could possess cryptographic knowledge, who could disseminate it, and who could put it to use. What is now being contemplated goes a step further. 

 It is the prospect of government and corporate control over access to the instruments by which new cryptographic knowledge is created . 

 In a world in which frontier AI systems are indispensable instruments of mathematical discovery, the institutions that control access to these systems will exercise enormous influence over what scientific research can take place, who can undertake it, and whose interests that research will ultimately serve. A sufficiently restrictive regime for AI-assisted cryptographic research could accomplish something that the opponents of public cryptography have never previously been able to accomplish: the effective elimination of independent scientific expertise capable of keeping pace with the cryptographic capabilities of the state. 

 The most privacy-hating, jackbooted, hippie- and commie-hating, J. Edgar Hoover portrait-hanging government thug of the dark days before the Church Committee would have positively drooled at the prospect of such a capability. 

 That the NSA reportedly feels empowered even to contemplate it should frighten anyone who cares about the future of privacy, the security of the Internet, or the independence of scientific research. 

 3. What's the right approach? 

 I don't know. But backroom handshake deals between Dario, Sam, and Uncle Sam are not the answer. 

 A good start would be to develop a framework for responsible model safeguards in collaboration with academic and industry cryptographers, with narrowly tailored restrictions that do not impede clearly legitimate research and development. [It is a bitter irony that, for all their public pronouncements about "pacing the frontier", AI companies are perfectly willing to make hasty ill-considered decisions when faced with government pressure. Pacing indeed.] Frontier laboratories should also establish accessible programs through which independent researchers can obtain access to models without these restrictions. Such access should not require US citizenship or a government security clearance, nor should it be contingent on personal relationships with researchers at frontier labs. 

 Over the longer term, frontier AI laboratories should invest in developing deep and sustained relationships with the scientific communities whose work is affected by AI safety restrictions. This is not a problem unique to cryptography: researchers in virology, nuclear engineering, aerospace engineering, and other fields are likely to confront similar challenges. These communities possess considerable expertise not only in the substance of their respective disciplines, but also in managing the risks attendant to scientific discovery. 

 The scientists whose livelihoods and disciplines are affected by AI safety policies should have a meaningful role in developing them. They should not simply be presented with the outcome of private negotiations between a handful of technology executives and government officials. 

 4. What can I do about this today? 

 If you're reading this essay and you are convinced by my argument, please share it as widely as possible to anyone who will listen. I do not care about receiving personal credit for it; i only want the message disseminated. [You have my permission to share it anonymously if you choose, or even claim it is your writing! As long as people read it!] 

 If you're a cryptographer in academia or industry, my advice is: hope for the best, prepare for the worst. 

 Hope for the best. Even the frontier AI laboratories acknowledge the importance of legitimate public cryptographic research. They do, after all, occasionally have things they would like to keep secret from sophisticated adversaries. The laboratories themselves have begun contributing to the cryptographic literature, as exemplified by Flashprove and CryptanalysisBench. They have a vested interest in the continued health of our discipline. 

 Moreover, as several observers have pointed out, it is far from clear that the NSA has the legal authority to impose the restrictions reportedly under consideration. Of course, if the agency can secure the voluntary cooperation of the frontier laboratories through private agreements, as it seems likely they have already done, it hardly needs such authority. 

 Prepare for the worst. A Mac Studio equipped with the highest-end M5 Ultra, 512 GB of unified memory, and a 1 TB SSD currently costs $22,299. For running very large open-weight models on a single machine, it is one of the most compelling hardware platforms available for building a locally controlled LLM-assisted cryptographic research and reasoning system. 

 If you are pessimistic about how the current situation will resolve itself, and you have the research funds to spare, buy one of these machines and start learning how to build your own AI research tools. (Buy a fast external SSD while you're at it. These models are really fucking big.) 

 Open-weight models may lag behind the best proprietary models, and building effective research agents around them is a nontrivial undertaking. But developing the expertise and infrastructure to do AI-assisted cryptographic research without the continuing permission of a frontier laboratory is a worthwhile investment in the independence of our discipline.
