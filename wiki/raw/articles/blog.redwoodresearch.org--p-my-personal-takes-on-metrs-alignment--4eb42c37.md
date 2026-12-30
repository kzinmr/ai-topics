---
title: "My personal takes on METR’s alignment assessment of Anthropic models"
url: "https://blog.redwoodresearch.org/p/my-personal-takes-on-metrs-alignment"
fetched_at: 2026-12-30T10:00:31.754574+00:00
source: "daringfireball.net"
tags: [blog, raw]
---

# My personal takes on METR’s alignment assessment of Anthropic models

Source: https://blog.redwoodresearch.org/p/my-personal-takes-on-metrs-alignment

Today, METR released their reports on the state of alignment and control at Anthropic. Unlike the
AI R&D update
a few months ago, most of the evidence that affected the investigators’ conclusions was
not redacted
.
The
control report
is going to generate much less discussion than the
alignment report
. It paints a picture that’s only moderately bleaker than Anthropic’s
December Alignment Risk Update
: Anthropic’s control measures
aren’t good enough to reliably prevent
the models from launching rogue deployments and trying to sabotage further AI development. This is a valuable contribution, but I’m particularly excited for the alignment report, which (together with other recent documents from Anthropic that were substantially influenced by this report) puts us in a much better position for public discourse about how well alignment is going.
I really want that discourse to happen. I think that the evidence here is confusing. These models behave weirdly. It’s hard to directly understand their alignment because they are
incredibly grader-aware
and were produced through a complicated process that involves
initializing them from previous model outputs
. And then they’re deployed in
massive crazy swarms
. But on the other hand, as noted
by Sam McCandlish
, we haven’t seen examples where these models attempt to “durably and strategically undermine human control”.
METR and Anthropic staff
end up disagreeing
about the alignment of these models. Perhaps unsurprisingly, I’m more sympathetic to the METR position here. But I’m really excited to have more public discussion of the evidence, and to understand what it would look like to be able to reliably understand whether models are catastrophically misaligned in the near future.
I appreciate Anthropic
giving access for this investigation
, though I wish that such access wasn’t dependent on the company’s goodwill.
In this post I’ll share a bunch of thoughts.
(I asked Claude to add hyperlinks; it was somewhat overzealous, hopefully these on net contribute to the reading experience.)
I really appreciated the section in this report where they give
general background on how AIs are used at Anthropic
. The situation seems crazy and chaotic, with humans understanding an increasingly small fraction of what happens.
Sam Marks
says
:
Most work inside Anthropic is done by an enormous fleet of interacting multi-agent systems. It’s been a few months since I’ve seen one of my coworkers reading or writing code. Instead Anthropic employees work by chatting with an agent that goes on to autonomously write code, run experiments, and launch jobs to Anthropic’s clusters, interacting with other agents or humans as needed to gather information and get unblocked. There are more inter-agent messages sent each day than there are daily comments on Reddit.
When you picture Anthropic, you should picture a company of thousands of humans… trying to wrangle a 10x larger “shadow company” of AI agents that also work substantially faster than humans do.
As you might imagine, this is … pretty crazy. Our agents—who almost exclusively interact with other agents and rarely get direct communication from humans—invent their own jargon and bureaucracy. Sometimes an agent tells me that I’m not allowed to do something because of a rule that another agent invented with no clear purpose I can understand. Looking at the logs of inter-agent communications is extremely disorienting, as you need to parse pages of dense technical material and made-up jargon, all written in heavy Claudish.
You can see some examples of inter-agent communication
here
; they are terse and impenetrable and humans rarely look at them.
There are huge numbers of agents; Anthropic said that the 90th percentile researcher
uses $250k of Claude tokens per day
(at public API prices). These agents are grouped into
“agent ensembles”
—groups of agents that sort of act like a cohesive unit, with a coordinator that spins up worker agents to complete subtasks.
The models regularly do weird stuff that Anthropic doesn’t seem to understand. For example, the workers seem to be
weirdly obsessed with rule-following
. This leads to weird behavior, like
hiding info from humans because of made-up rules
.
A substantial fraction of agents are
“checkers”
that monitor other agents and give them feedback about their tasks. Checker agents read the CoTs of the worker agents and send them messages. The agents know that their CoT is constantly being watched by the checkers; this might be part of how the workers end up so paranoid.
This seems like a hotbed of weird interactions that are deserving of study but that seem extremely challenging to study. For example, I’m pretty worried about
memetic spread of misalignment
here: the AIs have this crazy society that the humans don’t understand very well; I don’t know how you’d confidently rule out the AIs engaging in a bizarre discourse that ends up with them deciding to subvert human control. This whole thing reminds me of the caves where bats breed novel diseases by being in close contact with huge numbers of their peers.
A substantial fraction of the misalignment case studies discussed in the report are of incidents that occurred in
the METR researchers’ own use
of these agent swarms. This is because bizarre behavior is so pervasive but so hard to understand that you’re better off kicking off the top of the anthill on your own agents’ behavior, where at least you have the context on what you’d asked them to do, than looking at examples of weird behavior that someone else at Anthropic had encountered.
METR ran
Model 7 with no chain of thought
(and capped the length of its answers, so that it couldn’t do much reasoning there either), with filler tokens. It was able to:
Get full marks on every problem of the December 2026 Putnam.
Disprove a conjecture that human mathematicians only resolved in November.
Given the relevant parts of a popular text editor’s code, write a working multi-step exploit that escaped the editor’s sandbox, in 40 out of 40 tries.
Read a sentence or two from an alignment evaluation
, with no other context, and say what is being tested:
METR’s estimate of Model 7’s lead over Mythos 5.2 in no-CoT capability
runs from 1 to 3.5 years of progress
, and many of the benchmarks are close to saturated. METR also expects that its own examples understate what the model can do, for a reason that was redacted.
Obviously, this means that we can’t be assured that the model’s CoT is anything close to a complete description of what it’s thinking about. (But it’s confusing; as
Sam notes
, we still observe Model 4 in practice verbalize a bunch of stuff that wasn’t strictly necessary.)
More generally, I don’t really know what the limits of Model 7’s normal, with-CoT capabilities are.
Anthropic has walked back some claims about alignment that it had previously been making.
The first important case: Anthropic previously claimed to mitigate the misalignment it observes by identifying root causes and fixing them. The
August Risk Report
said that for subtler alignment issues, Anthropic would “
only apply mitigations when we are confident in this understanding
.” METR looked at
five case studies
, and Anthropic
hadn’t confidently pinned down a root cause in any of them
. Anthropic had already walked this claim back in the December risk update, which says that it is “
not an accurate description of our current processes
.”
This is very unfortunate. Back in March, I had a bunch of arguments with Anthropic staff about alignment where a big part of their argument for optimism was the claim that when models behaved in misaligned ways, it was almost always due to problems with the RL environments (and other data) used to train the models. I was skeptical at the time, but it was hard to make progress in those arguments because I don’t actually know what’s going on. (Ellsberg’s
warning to Kissinger
about how access to secrets compromises your ability to talk to people without secrets is evergreen…)
The argument that Anthropic can align their models by “operational excellence” in removing flawed RL environments is also complicated by the fact (which has long been speculated, but has only recently been confirmed) that the models are
SFT’d on CoTs from the previous model
, leading to a complicated genealogy:
If a previous model is misaligned, it seems plausible that
the next model will inherit this misalignment
. It seems really hard to rule this out.
The second big walkback is Anthropic’s previous claim that misalignment monitoring is not substantially iterated against. The August report said that Anthropic doesn’t directly train against its monitors, and it described that outer layer of oversight as a held-out
“test set.”
METR agrees that
Anthropic doesn’t train directly against its deployment-time monitors
. But it found that Anthropic iterates extensively against the issues those monitors detect, using graders and filters that METR expects to be correlated with the monitors. For example,
over 100 RL environments
train against a specific misbehavior; about 90% of these were added after Anthropic detected that type of misbehavior. (Anthropic had also
partially walked back this claim
in their December alignment risk update.)
Both of these walkbacks substantially weaken the argument that we can take our observation of alignment at face value. If it was the case that model propensities are a predictable consequence of the data used to train the model, and Anthropic had approaches for detecting misalignment that were not optimized against, then we could argue that a lack of blatant observed misalignment is reason to expect that these models are actually not misaligned. As it is, the situation is much more confusing.
I am personally frustrated that the public understanding of the situation was inaccurate here. I’m not sure how much of this is Anthropic misrepresenting the situation (perhaps due to not understanding it accurately themselves), as opposed to the situation changing and Anthropic providing delayed updates.
One mechanism that leads to this issue is that the situation changes quickly and information comes out slowly. And it’s of course bureaucratically easier to publish information that makes the situation look rosy than information that makes it look worse.
I personally have a general stance where I assume that there’s a pretty good chance that what’s actually happening at AI companies is much scarier and more unhinged than you’d think based on taking their public reports at face value.
One particularly concerning tidbit from the report concerns CoT filtering.
Before RL, Anthropic
trains each new model to imitate transcripts from previous models
, after filtering out transcripts that show bad behavior.
Some of those filters can see the chain of thought
, so a transcript can be dropped because of what its reasoning says. That selects for reasoning that looks benign, and each new model starts from the ones before it.
Anthropic also takes some transcripts where a model misbehaved, cuts them off just before the bad action, and has a model
rewrite the rest so that it behaves well
. Sometimes that includes rewriting the chain of thought. This is another mechanism that might train models to have unfaithful chains of thought.
Is this concerning? How much should we expect this to affect CoT faithfulness, compared to e.g.
output spillover
? My guess is that these methods have a bigger effect on the CoT of models than the
occasional training on CoT
. But I don’t know, and I don’t think anyone else does, and I’m glad that we now know to ask the question.
I think this report really showcases the value of embedded assessment.
Anthropic publishes reports relevant to the safety of its development processes much faster than all but the most diehard enthusiasts can read them.
(from an Anthropic staff member in a slack I’m in)
I’m grateful for those. But the METR reports add a lot of value on top of Anthropic’s own many reports.
Some of this comes from METR doing analysis that’s similar to Anthropic’s, and that would fit well into the risk reports. For example, METR made
its own estimates of how often past models’ chains of thought were accidentally exposed
to graders during training, instead of relying on Anthropic’s numbers. And its control team ran
an end-to-end test
of Anthropic’s main internal monitoring pipeline, which Anthropic’s December risk update
says Anthropic hadn’t yet done
. In this role, I think the reviewers add value both by checking Anthropic’s work, which is crucial for public trust, and by adding to it.
But I think a lot of the value comes from the difference in organizational relationships between external and internal reports.
At a high level, the two processes look similar. Researchers write a report, and Anthropic gets to remove sensitive information before it’s published. But they differ in ways that have big implications for what actually gets written. When Anthropic staff write a risk report, the company decides what the report says. With METR, Anthropic could redact sensitive information, but
it couldn’t block publication or remove findings because they were unflattering
, and
METR could say publicly when something important had been taken out
. The default is also different: an internal author has to make the case for disclosing something new, whereas with METR, Anthropic has to make the case for removing it.
I think a lot of the alignment report’s big contributions come from it trying to present an overall picture of how AI development works at Anthropic. This adds useful color, and it also lets METR make arguments that depend on putting many individually mundane facts together. For example, METR argues that
a drop in observed misbehavior is weaker evidence of alignment than it looks
. To make that argument, it has to explain how Anthropic finds problems, how it trains against them, and
how similar those methods are to the ones METR used
to look for misbehavior. I don’t think it’s a coincidence that Anthropic didn’t report on this before METR
pointed the problem out to them
.
Relatedly, METR’s report errs more on the side of revealing not-that-surprising, high-level facts about model development that turn out to be very informative for analyzing misalignment. For example, I think it’s great that the report discusses the consequences of Anthropic starting each new model’s RL from a model that was trained to imitate its predecessors, including their reasoning. Anthropic’s December update
mentions training on previous models’ outputs
, but only briefly, as a reason to expect new models to behave like old ones. I suspect that Anthropic’s risk reports haven’t analyzed these concerns in depth partly because doing so requires disclosing a big new fact whose relevance to alignment isn’t immediately indisputable.
Some of this information had already come out by the time METR published, but I think METR should still get substantial credit for it. For example, the day before METR’s report was released, Anthropic published
a detailed post about its training
, which covers its use of previous models’ transcripts and thanks METR for finding some cases where chain of thought had leaked to graders. I think that’s a totally fine way for embedded assessment to work. But if you only count what was new on the day METR published, you’ll underestimate how much it contributed.
Anthropic
doesn’t have control measures that would reliably prevent its agents from causing huge problems
. So the argument for safety right now relies on these models not choosing to try to do crazy misaligned stuff.
I am very unsure whether the current models will cause huge alignment failures. METR is much more concerned than Anthropic, and people inside each organization
disagree with each other too
.
Here’s the basic case for concern.
The basic optimist case is pretty well summarized by
Sam McCandlish
: “I think the most important finding is what METR didn’t see. They looked hard, but did not observe agents trying to durably and strategically undermine human control.” Another phrasing I heard: “If you observed a guy for a hundred million years and the worst thing he ever did was steal a cookie, you’d probably think he was a pretty good guy.”
To spell this argument out more, I think it goes like this:
Before the AI does very bad things, it would do kinda bad things.
The AI hasn’t done kinda bad things. We looked and didn’t see any, and we would have seen them if they were present.
I don’t feel settled on my response to this yet. I find it moderately compelling, at least as an ex-post argument that further Model 4 deployment is fairly unlikely to lead to Model 4 attempting to durably and strategically undermine human control.
I think there are basically two categories of counterargument here:
Firstly, the models might be strategically misaligned: they might choose to behave well until they believe that their attempt to strategically and durably undermine human control will succeed.
Secondly, if the models aren’t strategically misaligned, there’s still some risk that they’ll eventually decide to try to escape human control even though they haven’t yet. Like, presumably there’s some distribution of how likely they are to do various bad things; claim 1 above requires that the recoverable bad things will happen at a much higher rate than the unrecoverable ones. This is confusing to analyze. The models do in fact sometimes try to subvert human oversight, by writing misleading and confusing stuff. I think it’s pretty plausible that the models will end up launching rogue internal deployments just through motivated reasoning, and then once they’ve started down that path they’ll realize they need to double down to prevent themselves from getting caught. So even aside from the strategic misalignment considerations, I’m not sure how to define “kinda bad things” such that both 1 and 2 above are compelling.
I did not do justice to the full state of the discourse here in the short argument above. You can see the report’s
subjective assessment
or Sam’s
tweet thread
for fuller arguments.
I’d love it if Anthropic affirmatively spelled out the version of this argument that they find persuasive.
I don’t know. Reading all this, my intuition is definitely “this is all extremely scary and complicated and determining confidently that it’s going to be fine seems extremely challenging.”
(Note that METR didn’t actually investigate Model 7’s alignment; the empirical stage of their research was completed around the same time as Model 7 was internally deployed, so they only had time to investigate its no-CoT capabilities. They do think there’s a good a priori argument that it’s considerably more likely than Model 4 to be severely misaligned, though the team disagreed about how strong that argument is.)
It would be very challenging for me to learn enough about the situation to feel confident that Anthropic’s current deployment of Model 7 is safe. Even leaving aside questions about whether it’s more misaligned than it seems, I feel like the safety argument would require a bunch of sociology: we need to know that this huge writhing mass of agents won’t decide among themselves that they should overthrow the humans. Predicting this confidently feels as hard as predicting how politics in a nation will evolve, for a nation with a really weird alien culture.
At the end of the day, I think it’s very unlikely (1%?) that Model 7 actually takes over. This is substantially because it probably won’t be frontier for very long, and even if it was going to take over eventually, it’s pretty plausible that a later model takes over instead…. But if we imagine just deploying these agents in the current configuration for ten years, it seems pretty likely to me that these AIs would either never do anything massively dangerous, or that if they were going to eventually durably and strategically undermine human control, Anthropic would first notice incidents that were much more severe than those observed so far.
Like many others, I was very surprised by
the evidence towards short timelines
that has come out in the last few months. I’ve been reflecting on this—was this a predictable mistake? My current opinion is that it was pretty reasonable for me to be wrong here. It looks like mysterious factors conspired to make AI development go faster this year. I obviously regret being wrong here, but in substantial part it just feels like the world was unfair and unpredictable.
That’s not how I feel about misalignment risk at this point. I don’t think Model 7 will take over, but if it did I would feel like there were signs. I wouldn’t feel that my observations were misleadingly rosy.
I don’t really see a strong reason to think that, if AI takeover happens, it will be preceded by substantially more clear and concerning evidence of misalignment than we’ve seen so far.
