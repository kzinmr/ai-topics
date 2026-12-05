---
title: "I Have Post-Quantum Depression"
url: "https://blog.miguelgrinberg.com/post/i-have-post-quantum-depression"
fetched_at: 2026-12-05T10:01:06.468909+00:00
source: "miguelgrinberg.com"
tags: [blog, raw]
---

# I Have Post-Quantum Depression

Source: https://blog.miguelgrinberg.com/post/i-have-post-quantum-depression

The sites I go to for tech news, as well as my social media timelines are all infested with the craziest takes about encryption and cryptography. If you are to believe what people are saying it's pretty much game over for encryption and online security.
And who is in the middle of all this nonsense? Well, none other than Anthropic, who appear to have figured out how to control the narrative and make the entire industry eat out of their hand. It makes me sad to see so many people who used to be credible now posting (
vibeposting
?) about rumors as if they were facts, and doing Anthropic's marketing work for them.
For those of you lucky enough to have missed all the noise, I will share a brief summary of what happened over the last few days. And for no reason at all I'm going to plot the main events on top of the Anthropic stock price chart:
November 24th
I first heard about potential new discoveries in the field of encryption on the 24th of November on a
reddit post
. To be accurate, the rumors started spreading a week or so before this day, but this is when some people with recognizable names started saying that they were certain that the AI labs were sitting on a "bombshell" discovery. Most of the rumors claimed that
RSA encryption
, widely used on the Internet, was cracked.
On this day, the stock price for Anthropic, which had been falling quite epically and was below the initial IPO price, bounced back and started to climb again. Coincidence, I'm sure.
November 28th
For the next four days, the rumors continued to spread wildly. Even the most reputable news sites picked up these rumors and reported on them. For example, The Guardian reported of an
imminent bombshell revelation that could cause global caos
, with no facts to support these claims.
But on the 28th there were some news. A new site for the
Cryptography Incident Review Group (CIRG)
appeared online, organized by Anthropic. The site listed a number of well known cryptography experts as being part of this group, and indicated that there was a "forthcoming statement" from the group.
Interestingly, ANT stock continued to climb.
November 30th
Two more days of agony passed, with people continuing to drown all the social channels with baseless rumors and speculation.
Finally on the 30th our friends from the CIRG released a report titled
Initial Assessment of Anthropic's Findings on Lattice Cryptography
. In case you don't know this,
lattice cryptography
is in a category called
post-quantum encryption
, because their complexity is believed to be so high that not even a quantum computer (once they become viable) would be able to break them. The so-called "classical" encryption algorithms, such as RSA or
Elliptic Curve
, are not as complex and are believed to be at reach of quantum computers, which I repeat again, do not exist yet and may not exist for a long time, if ever.
You are welcome to read the report I linked above, but I will leave here the two statements I've found most revealing:
"We recommend continuing the transition to post-quantum cryptography. At present, the reported attack falls far short of compromising the current NIST standards, and delaying the transition would prolong reliance on existing systems that can be broken with far fewer quantum resources than this new attack requires."
"By contrast, Anthropic said it found no improvement in classical (non-quantum) attacks on any mainstream lattice cryptosystems of either flavor, or in quantum attacks on the unstructured ones."
So yeah, this appears to be the reverse of what all the rumors were saying. It turns out that classical encryption is safe (or as unsafe as it was before, at least), but these post-quantum encryption algorithms based on lattices have a novel attack method. But this is such a far fetched method that the experts in this group recommend to continue to migrate to these advanced algorithms anyway. A
nothingburger
, in other words.
And how was the ANT stock doing by then? Still climbing and now above $100.
December 2nd
Three more days of never ending takes about how encryption is doomed passed. Many people were saying that the lattice cryptography discovery wasn't the bombshell referenced by the early rumors, and that there is another discovery that is so big that it would be irresponsible of Anthropic to share it. The type of thing that the US government would put a gag order on, so it wouldn't be shared even if Anthropic wanted to. Of course, there were no facts to substantiate these rumors.
On the 2nd of December the
NSA
, the American organization in charge of cybersecurity, threw their hat on the ring with a
statement
urging everyone to "immediately" migrate to post-quantum encryption.
Here is the interesting bit in this statement: "Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use. This threat, alongside the existing concerns about quantum computing, presents a significant threat to cryptographic systems protecting sensitive information."
This statement leaves a lot to interpretation. What did the labs tell them? Is it the same discovery about lattice cryptography or is there more? To me, it feels their statement is not architected to inform or add anything new to the discourse, but to encourage fear and more rumors to spread, which is exactly what continued to happen.
Of course, Anthropic stock climbed even more.
Do not panic
When the whole industry appears to be set on creating and spreading falsehoods it is easy to start believing them.
The most important thing you need to know is that the popular RSA and elliptic curve encryption algorithms that power security on the Internet have not been broken and remain practically impossible to break with a regular computer. Yes, I did say "practically" impossible. In theory you could do it, but it would take millions of years, even with access to the most advanced GPUs.
What about quantum computers? It has been known for some time that quantum computers could theoretically crack these encryption methods in much shorter times. But all the quantum computers built to date are experimental and can be considered toys when compared to the processing power they would need to have to actually be able to break encrypted communications. Usable quantum computers may not be viable to build for a very long time. We may never be able to build them.
Another important detail that most people appear to have forgotten is that a migration to post-quantum encryption algorithms have been a recommendation for a while, and it is not related to the events of the last few days. A few years ago, the
National Institute of Standards and Technology (NIST)
set a timeline to deprecate classical encryption methods by 2030, and to disallow them completely by 2035. If you are interested in the full details, see their
IR 8547
report. So we were already going to migrate to post-quantum cryptography over the coming years in a fairly aggressive timeline, so all this theater around a fabricated emergency is uncalled for.
I know it is hard to keep hearing all these alarms everywhere, but take a breath. Aside from how depressing it is to be part of an industry that behaves so poorly, everything is, in fact, okay.
Thank you for visiting my blog! If you enjoyed this article, please consider supporting my work and keeping me caffeinated with a small one-time donation through
Buy me a coffee
. Thanks!
