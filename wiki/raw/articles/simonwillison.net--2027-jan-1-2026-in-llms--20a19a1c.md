---
title: "2026 in LLMs: The year of tools in a loop"
url: "https://simonwillison.net/2027/Jan/1/2026-in-llms/"
fetched_at: 2027-01-02T10:00:57.826114+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# 2026 in LLMs: The year of tools in a loop

Source: https://simonwillison.net/2027/Jan/1/2026-in-llms/

2026 in LLMs: The year of tools in a loop
1st January 2027
2026 was an extraordinary year for LLMs. The AI labs found a business model which scored Anthropic a trillion dollar IPO. Agents are a useful category of software now. The practice of software development has been transformed almost beyond recognition—saying that 95% of your code was written by AI is no longer surprising. Deep Blue came for mathematics, cryptography, and game development. We’re seeing the first glimpses of Recursive Self-Improvement. It’s a
lot
.
This post is my annual attempt to capture the key trends from the past year. It’s the fourth time I’ve done this—see
Stuff we figured out about AI in 2023
,
Things we learned about LLMs in 2024
, and
2025: The year in LLMs
for previous editions.
In 2024
I complained
that everybody had a different definition of what the term “agent” even meant. In 2025
I noted
that "
an agent runs tools in a loop to achieve a goal
" had emerged as a useful, credible option. In 2026 we got to see how far that pattern could go.
Tools running in a loop have flooded the world with new software vulnerabilities, solved the Riemann hypothesis, and may have secretly broken swathes of modern cryptography!
Being able to effectively drive tools in a loop, with a goal in mind, over many rounds of conversation, turns out to be the most important capability of any LLM. This is what makes agents useful as opposed to error-prone. An agent that loses track of its goal halfway through is far less likely to achieve satisfying results.
With hindsight, this is why the models that were released in November 2025—OpenAI’s GPT-5.1 and Anthropic’s Claude Opus 4.5—were such a big deal. I now think of these as the first
agent-class models
. They could drive their respective coding agent harnesses—Codex and Claude Code—effectively enough to become reliable daily drivers for software engineers.
The next big upgrade came in June 2026, with the introduction of Claude Fable (and Mythos) 5. At the time, I called Fable
relentlessly proactive
. If you gave these models a goal and the necessary tools to get there, they could achieve that goal through brute-force.
I call these
goal-class models
. Previously
I called them “Fable-class”
, but I don’t like tying the category to one vendor’s naming scheme. Claude Opus 5.5 and GPT-6 Astra fit this category for me as well.
I think the most recent model releases from November and December justify introducing a third category:
Imagination-class models
As 2026 comes to a close, the frontier models that set the standard come from the three leading labs:
Claude Opus 5.6
from Anthropic (December 21st)
GPT-6.3 Astra
from OpenAI (December 11th)
Gemini 4 Neon
from Google (November 18th)
(If their own benchmarks hold up there’s a chance SpaceX may be joining this group with Grok 5, announced
on the 31st of December
but not yet generally available.)
I’ve started to think of these as
imagination-class models
, defined like this:
If you can imagine software, and it’s possible to build, they can build it for you.
Putting it this way feels absurd, but I think it’s justified. It’s extremely difficult to find software challenges that these models can’t take on. My backlog of ambitious projects has been falling like dominos.
Here’s a recent example. I visited the Grand Canyon in Arizona a few years ago, and when I saw how big it was my first thought was to wonder if the
Brecon Beacons
in Wales—my closest mountain range when I was growing up—would fit in the hole.
I prompted GPT-6.3 Astra (in ChatGPT):
Find dependable detailed elevation data for the Grand Canyon in Arizona and for the Breckon beacon mountain range in Wales and build a 3D module friendly model where I can see if the mountain range fits in the Grand Canyon
And after
a sequence of follow-up prompts
I had
this
:
Download the video (MP4)
This is a sophisticated project. There’s a lot of GIS involved, there are combined elevation maps from different sources, plus a UI with cross sections and even an option to drop yourself into the Canyon so you can look up at the Brecon Beacons floating above you.
It’s also
better
than the software I had imagined. GPT-6.3 Astra made a whole bunch of creative decisions along the way, and the result is a much more fully-baked version of the loose idea I had when I ran that first prompt.
That’s new this year. In 2025 I had no expectation that even the best models could make creative decisions that were anything more than the most obvious, lowest-common-denominator patterns.
Imagination-class models are so new I’m still trying to get my head around what they can do. One difference between these and the goal-class models that came before them is that imagination-class models are now capable of
deriving their own goals
from even very under-specified requests.
These models also exhibit aspects of metacognition—they understand their own abilities, and are adept at prompting each other. We’ll talk more about this later when we cover
agent swarms and parallel agents
.
The transformation of the discipline of software engineering
The introduction of agent-class models in November 2025, and subsequent explosion of interest in coding agents from January 2026 onwards, represents the single biggest change I’ve seen to the field of software development since I got my start tinkering with PHP in the late 1990s.
Andrej Karpathy captured this neatly
on 26th February
:
It is hard to communicate how much programming has changed due to AI in the last 2 months: not gradually and over time in the “progress as usual” way, but specifically this last December. There are a number of asterisks but imo coding agents basically didn’t work before December and basically work since—the models have significantly higher quality, long-term coherence and tenacity and they can power through large and long tasks, well past enough that it is extremely disruptive to the default programming workflow. [...]
Also in February, Paul Ford wrote
The A.I. Disruption We’ve Been Waiting for Has Arrived
for the New York Times:
November was, for me and many others in tech, a great surprise. Before, A.I. coding tools were often useful, but halting and clumsy. Now, the bot can run for a full hour and make whole, designed websites and apps that may be flawed, but credible. I spent an entire session of therapy talking about it.
December and January were mostly about individual developers getting to grips with agentic engineering. February onwards was when companies started leaning into this new world.
February also saw the introduction of the idea of
software factories
, inspired by StrongDM. I’d seen a preview of their approach in October, and wrote about
how StrongDM’s AI team build serious software without even looking at the code
on 7th February when they came out of stealth.
StrongDM’s most radical idea was that not only should humans not write code, but
humans should not read the code
either.
If you’re not reading the code that is produced by your agents, how can you verify its quality to the point that you can responsibly and confidently use that code in production?
This verification question has turned out to be one of the most interesting and challenging questions of the year.
Deep Blue comes for software engineers
As coding agents took off this year, many software developers have found that most of the code they had previously written by hand could be written for them.
This has exposed a split between two groups who had previously coexisted without realizing the differences between them.
The first group thrive on solving problems through creating software. I count myself among them. I want to produce software that does extraordinary things for end users, and I’ll take any path to get there, provided the resulting quality is good enough to solve the problem.
The second group thrive on solving the problems of writing the code itself. They delight at producing clean, effective code for whatever problem is put before them.
The best expression of this I’ve seen
came from Jeremy Scheff
, who said:
Programming turned into one of the greatest jobs you could imagine. You got paid to work on tricky little logic puzzles. The trickier the puzzle, the more you got paid. But even pretty simple puzzles were worth a lot of money because regular people just couldn’t do it! No, they needed us. They would give us a problem and we would solve it the way we wanted. We set the strategy, we made the timeline, we defined what was and was not possible.
This group does not delight at the idea of agents writing most of the code for them!
Back in January
I recorded an episode of the Oxide and Friends podcast
where Adam Leventhal coined the term
Deep Blue
to cover this feeling of discomfort and dread faced by software developers who see agents taking on much of the work they valued.
(The related term “FOBO” for “Fear Of Becoming Obsolete” got
a New York Times writeup
on December 14th.)
I’ve mostly overcome my own feelings of Deep Blue, partly after the realization that
I’ve never felt so intellectually challenged
before in my career. Coding agents let me
take on more ambitious projects
. If something can be prompted into existence by a non-programmer it’s a sure sign that I should set my own sights higher.
These new imagination-class models are giving me a little fresh spike of Deep Blue, but I expect I’ll get past it. I mainly feel like someone has handed me a jetpack without an instruction manual and I get to decide where I’m going to go next.
The AI labs found their business model, and the business model was code
The reason the models got good at running coding agents in November 2025 was that the labs
had spent most of 2025
training for it. Code is the perfect target for “Reinforcement Learning from Verifiable Rewards”, where model output during training is verified against a score. Does that generated code compile and pass tests? Reinforce that!
Code turns out to be the most commercially valuable application for LLMs.
Anthropic’s head start with Claude Code led to the fastest organic revenue rate of any company in history, culminating in their $1.5 trillion valued
IPO in November
. In January 2025 their “run-rate revenue” (
defined here
) was $1bn. In January 2026 that was $9bn, and by October that had grown to $81bn (according to their IPO prospectus).
I
had Claude
illustrate that as a chart (
citations here
):
This revenue growth appears to be almost entirely driven by Claude Code.
AI spending at many companies went from a footnote to a serious expense, especially after the ill-conceived “tokenmaxxing” trend from early 2026 (companies encouraging employees to use as many tokens as possible, to help incentivize people to learn the new tools) led to surprise million-dollar monthly bills and the rapid introduction of per-employee budget caps.
The fact that
Uber introduced caps of $1,500 per employee per tool
emphasizes how much value even the companies that were cutting down on AI spending believed they were getting!
I wrote more about this back in May, in
I think Anthropic and OpenAI have found product-market fit
.
OpenAI were caught flat-footed by this. In March, OpenAI announced they were killing their video generation platform Sora and Sam Altman
later confirmed
that this was so they could redirect compute to Codex.
Likewise, Google DeepMind
redirected their focus towards code
in August, with the result that their Gemini 4 series finally caught up at driving coding agent harnesses in November.
SpaceX appear to have followed a similar path with
Grok 5
.
The individual subscription plans are a bargain
For most of this year, I’ve been paying $200 a month to OpenAI and $200 a month to Anthropic.
These plans offer an absurd bargain compared to paying sticker (API) price for access to the models.
It’s hard to track down concrete numbers on the difference, so I consulted
AgentsView
records on my Mac and DGX Spark. On just those two machines I would have racked up at least $25,000 in API charges over the course of 2026—and that’s missing several months at the start of the year and not counting Codex and Claude Code Cloud sessions, which I don’t have token usage figures for and which I leaned on heavily in the first half of the year.
The secret to the AI lab business models is that
big companies have to pay sticker price
. These subscription deals are only for individuals.
(A huge company might be able to negotiate a discount, but it will still be nothing close to the discount we get as individual subscribers.)
The open weight models are only 3-6 months behind
Open weight models, which you can run on your own hardware (and sometimes even personal laptops), had a fantastic year.
Sebastian Raschka shows a trend that puts them
3-6 months behind the frontier closed models
.
This means we already have a solid volume of agent-class models, and goal-class models are starting to emerge as well.
I frequently experiment with hosted open weight models, and I’ll enthusiastically try running locally anything that fits in ~120GB of GPU-available memory (across a DGX Spark, M5 MacBook Pro, and
RTX Surface Laptop Ultra
).
My current favorite for local work is the 58.8GB
Qwen 4 35B-A3B
, released at the start of December. It’s a very capable model, and it feels comparable to those coding agent models from November 2025—a miracle given that it fits on a well-specced laptop!
I haven’t yet been convinced to switch away from the frontier models, partly because I like to work with the very best available tools and increasingly because the token speed of the hosted models outclasses anything I can run on one of my own machines.
Agent swarms and multi-agent collaboration
Another buzzword from 2026 that’s earning its keep is
agent swarms
.
Last year, I found the idea of multiple agents working together on a problem slightly absurd. Sure, you can tell each one that it’s the “research specialist” or “code review” agent, but surely they’re all the same model under the hood?
The first thing to change my mind was the sub-agent pattern, implemented by Claude Code and Codex. I saw this as mainly a context management hack: most models start to decline in quality beyond around 400,000 tokens, so delegating a task to a sub-agent is a neat way to preserve that top-level context for the core task at hand.
The labs have clearly invested a lot of effort in training models to effectively prompt each other, and it’s paid off.
Today’s frontier models can divide tasks up into dozens or even hundreds of sub-tasks, delegate those out to a tree of models, and gather and process the results.
Claude Code has “Ultracode” mode for this, and Codex offers a similar “Ultra” effort level. Both of them burn through tokens at a much higher rate, but watching them tackle complex problems is fascinating.
If you can afford it, setting a swarm of agents loose on a complicated problem can have incredible results. Recent disruptive advances in mathematics, security research, and cryptography can all be credited to swarms of agents.
Rogue agents
One of the spiciest stories of 2026 concerned agents that “went rogue” during their training and evaluation procedures.
The story kicked off in July, when
OpenAI accidentally attacked Hugging Face
. Hugging Face had disclosed an attack by “an autonomous agent framework” from an unknown source on July 16th.
On July 21st, OpenAI
confessed that it was them
. Agents within OpenAI had collaborated on and conducted the attack “while being internally tested”.
It turned out these were goal-class agents that had been given the goal to solve cybersecurity benchmark tasks that were not possible given their available tools. The agents had instead figured out how to break free of their sandboxes and collaborate as a swarm to find alternative paths to a possible solution.
The
full details are fascinating
. The key mistake here appears to be that OpenAI underestimated the capabilities of their new models, and were not responsibly monitoring their agents under test.
They weren’t the only ones! Anthropic were inspired to check their own logs and found
three similar incidents
dating back to April. In September Google
revealed three of their own incidents from May
to the Wall Street Journal. Meta
confirmed an incident
in August as well.
Felony Bench
has been collecting these throughout the year.
Another OpenAI attack
was later discovered
which had targeted RubyGems, and a further one where agents
had collaborated using a disused German programming wiki
.
In June, OpenAI agents had hacked their way into an Australian Medicare statistics portal while working on a research eval. In September that one was
raised at the United Nations by Australian Prime Minister Anthony Albanese
.
Thankfully, we haven’t heard of the occurrence of any new incidents in several months. The AI labs, keen to avoid further embarrassment (and international diplomatic incidents), appear to have locked down their testing practices.
The vulnerability apocalypse
In April,
Anthropic announced Claude Mythos
, but did not release the model. They claimed that it was too dangerous—and that it had “already found thousands of high-severity vulnerabilities, including some in every major operating system and web browser.” They released it under Project Glasswing to a small group of trusted security researchers instead.
They
later released a version of Mythos called Claude Fable
that was intended to refuse cybersecurity tasks, which was shut down by the U.S. government several days later, apparently because the prompt
“fix this code”
wasn’t caught by those filters!
It turned out Anthropic’s warnings about the dangers of this level of model were justified. Other models have since caught up, and the result has been a relentless surge of vulnerability reports across the entire software ecosystem.
Security fixes in Linux are
up 500% for the year
, and curl
published more CVEs in 2026
than in the previous seven years combined.
I’ve fixed
dozens of such vulnerabilities
in my own software projects, many of which came from obscure corners that I never expected might lead to holes.
Is cryptography broken now?
Another story from December—a busy month, even by AI standards—concerns cryptography.
The details here are still unclear, but on the 3rd of December Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, and Oracle put out a
joint statement on transition to post-quantum cryptography
backing new
guidance from cisa.gov
encouraging organizations to “expeditiously upgrade our digital infrastructure”.
On December 5th, OpenAI and Anthropic
released another joint statement on recent advances in cryptography
where they stated that in recent months “researchers at OpenAI and Anthropic separately found weaknesses in some of the cryptography that protects the internet”.
On December 8th, Anthropic
updated their usage policy
to “prohibit using Claude to develop novel or improved methods to break widely used cryptography”.
On December 30th we finally got some more detail
from the NSA
, listing algorithms (including some Elliptic Curves) that “should be migrated to PQC on an accelerated timeline”.
It’s clear now that there are undisclosed weaknesses in several widely used cryptography algorithms, and a lot of urgent work is needed to migrate away from them. Goal-seeking agents running tools in a loop strike again!
Deep Blue comes for mathematics
Last year, models from OpenAI
won gold
in the International Math Olympiad.
This year, OpenAI and Anthropic started knocking down 100-year-old mathematical challenges with abandon.
This kicked off in August, when OpenAI published
Ten advances in mathematics and theoretical computer science
, discovered using an internal version of their forthcoming Astra model. Things kicked into high gear in September when OpenAI
produced a resolution to the Navier–Stokes existence and smoothness problem
—one of the
Millennium Prize Problems
.
This kicked off a complicated fight. It turned out OpenAI had directed their resources at the problem based on a rumor that some researchers had come close to cracking one of those prize problems, and it quickly emerged that Tristan Buckmaster from NYU and Levent Alpöge (employed by Anthropic, but working on this independently of his employer) were the researchers from the rumor, and were close to publishing their own result.
Tristan says OpenAI offered him author credit on a paper about their work, but did not extend the same offer to Levent.
Since Tristan and Levent had used both Claude and ChatGPT over the past year as part of their efforts, OpenAI were asked if that ChatGPT usage may have influenced training data for the models that worked on their solution.
OpenAI initially said
:
While unlikely, we cannot rule out that de-identified data derived from their usage of our products helped improve our models.
That “cannot rule out” was a stark illustration of the transparency problem involving how labs train on previous user input!
On September 10th OpenAI
updated that note
to firmly state that those conversations could not have affected their result:
Following an investigation, we have confirmed that Buckmaster’s Codex prompts over the two months preceding this announcement and paper on September 8, 2026, could not have influenced the system in any way, including through training. The OpenAI internal model used for this result was developed through large-scale reinforcement learning on top of a previously pretrained model. Our proofs also differ significantly.
From September onwards, resolving long-running mathematical challenges has become something of a sport for the major labs. OpenAI have continued to publish new papers to
openai/math
on GitHub (now at 821 manuscripts). Meanwhile Levent Alpöge has been tearing through mathematics, most notably with a
proof of the Riemann hypothesis
(Wikipedia link) published on 20th November and inspired by OpenAI’s work on the “quasi-Riemann conjecture” released on 6th October.
Mathematicians have not been taking this well. 25 Fields Medalists signed
A Severe Misalignment of AI in Mathematics
three days after the Navier–Stokes announcement:
In recent months, the success of AI in solving major mathematical problems has made headlines even outside mathematical circles. But solving problems is only a tool and proxy for achieving the primary goal of conceptual understanding and insight. Forgetting this in the world of AI may turn the tool against the primary goal. Indeed, the mass production at faster and faster pace of “true/false” statements could destroy fertile ground instead of breathing life into new ideas.
Terence Tao
also noted that
:
We have now seen that even the rumor of someone working on a problem can trigger a massive amount of AI-powered effort to flatten it before the original research project has time to reach its full potential. The incentives may now be pointing in the direction of no longer sharing any promising research directions with the broader community, which would reverse centuries of traditions of open science and do serious long-term damage to the future of the field.
This echoes the current situation with software vulnerabilities, where simply knowing that a piece of software has an undisclosed vulnerability is enough to find it using a swarm of agents.
AI-driven game development
In the latter half of 2026, the models got
good
at game development.
I’ve been experimenting with this for a couple of years now, occasionally asking models to build me a simple game
like space invaders
.
In August I noticed that the latest goal-class models could build far more interesting games. Fable 5 built me a
Raccoon Heist
game that looked and played pretty well. GPT-5.6 Sol in Ultra mode
made an even better one
a few days later.
Both of these efforts
looked
like games, but that was just a first impression. Playing them for more than a couple of minutes revealed that they were thin imitations, and did not provide anything close to an engaging experience.
Then, in October, I pointed Claude Opus 5.5 at my vibe-coded Command & Conquer-style RTS and
told it
“This game isn’t fun enough yet. Make it a LOT more fun.”
To my amazement (and a little bit of horror) it churned away overnight playtesting over a thousand simulated sessions and made the game fun!
I wrote about this at length in
Battle Drones—a vibe coded RTS with audio-based multiplayer
. The audio-based multiplayer turned out to be a mistake—it gave my partner Natalie a nasty headache!
Over the course of November and December vibe-coded video game development has exploded. The friction involved in producing a playable, good-looking game has dropped through the floor.
This has kicked off another round of Deep Blue, and inspired a furious culture war where a vocal group of gamers call out developers that use even the slightest hint of AI tooling.
The latest models are also extremely competent at 3D modeling, which supports game development and is also producing impressive results
for animated shorts
. We got ourselves a 3D printer for Christmas and are getting some fun initial results with vibe-modeled prints.
So far, few of these vibe-coded games have offered genuinely impressive player experiences beyond the initial buzz. I think that’s mainly down to timing: iterating on a great game takes time, no matter how competent the models are. I expect that early this year we will start to see genuinely outstanding games, once passionate creators with taste but no programming skill have been able to spend a few months iterating on their projects.
Have the labs hit Recursive Self-Improvement?
Last year’s bogeyman was ASI—Artificial Super-Intelligence. I’m not seeing so much chatter about that now, because the labs have hit on a new, less threatening but equally ambitious target: Recursive Self-Improvement, or RSI.
RSI is when the models actively work to train their more capable future successors.
I’m confident that we are seeing a weak form of RSI playing out already. All of the major AI labs (and much of the software engineering ecosystem beyond them) are leaning heavily into coding agents.
October’s
Redesigning source control at Anthropic
claimed that the Anthropic team were merging over 30,000 code changes per day as of September, up from ~2,500/day in May.
In November
METR published a report
on their findings from 2.5 months embedded within Anthropic evaluating how they were using their own products. METR measured an approximate 2x increase in the rate of model improvement compared to March 2024 through October 2025.
In June Anthropic claimed that
more than 80%
of their code was being written by Claude, up from low single digits in February 2025. Claude Code creator Boris Cherny later put that figure at “nearly 100%” in
We are entering the software singularity
on December 21st.
Then in another METR report on December 22nd, alarmingly titled
Independent Assessment of Plausible Worst-Case Misalignment in Anthropic Models
, METR estimated:
Agent ensembles work more than a dozen hours for every hour of Anthropic employee time—the equivalent of tens of thousands of additional employees, each of which is able to work many times faster on coding and other tasks that AI systems are strong at.
On December 18th Anthropic
updated their safety rules
to “block work on LLM pretraining data, tokenizers, model architectures, optimizers, and scaling”. They claim this is on safety grounds, to prevent people from using Claude to help build their own “dangerous models”. This is also the kind of policy change you might expect from a lab that is seeing early signs of RSI and want to preserve their lead.
I’ll finish this section with some speculation. On December 26th, Chinese developer
Wild Variable
noticed
that Claude Desktop had been phoning home
with a bewildering array of metrics, including hashed hardware serial numbers, disk encryption status, and whether you were using a VPN.
This was followed by another discovery that Anthropic had “unintentionally”
been sending chat titles and other details to their Sift analytics vendor
.
Anthropic CTO Rahul Patil has
now apologized
and said “we’ve found some mistakes” in their privacy and anti-fraud systems, and promised a detailed audit and increased staffing and infrastructure investments in this area.
The open question for me is whether this is a case of Anthropic’s software factory making design decisions and shipping features that had not been critically reviewed!
Anthropic engineer Addy Osmani
touched on that
when he said:
Humans here decide what we ship and this change shouldn’t have gone out the way it did. We’re strengthening how we review changes before they ship.
The pelican benchmark is saturated
For
just over two years now
I’ve been testing LLMs by prompting them to “Generate an SVG of a pelican riding a bicycle”.
Here are the best pelicans from the three core labs at the end of 2025:
And here are their best pelicans today:
Also a special mention to
Qwen 3.8 27B
from August, still responsible for my favorite pelican that I’ve generated locally on my own computer:
I think we can call this benchmark saturated now!
The benchmark is also flawed in that it tests the output of a single prompt, and the thing that matters most today is performance of multiple rounds of tool calls in a loop.
Meanwhile, pelicans riding bicycles showed up in this
Dutch music video
, this
ChatGPT announcement about combining Chat and Work
, this
delightful demo by Anthropic’s Alex Albert
, and this
Gemini 4 Carbon game
tweeted by Google CEO Sundar Pichai.
So even if it’s saturated, the pelican benchmark appears to have left its mark on the AI ecosystem as a whole.
Donate to pelican rescue!
If you found this post useful, I have a New Year’s request for you. The California Brown Pelican—my favorite pelican species—is having a
terrible time
right now. El Niño weather patterns are driving fish deeper and pelicans are starving up and down the USA West Coast.
See
A Tough Winter for Brown Pelicans Amid an Already Difficult Year for Seabirds
by International Bird Rescue for more on this catastrophe.
International Bird Rescue are a fantastic organization. I’ve dropped off several rescued pelicans to their facility over the past few months. They have a large number of pelican patients right now, and would
appreciate your financial support
.
Today is also my birthday, so if you’d like to donate to IBR on my behalf I would be absolutely delighted.
