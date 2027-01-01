---
title: "How software development lost its way, and how we can continue to make serious software"
url: "https://berthub.eu/articles/posts/how-software-development-lost-its-way-but-we-should-continue-with-serious-software/"
fetched_at: 2027-01-01T10:00:37.175324+00:00
source: "berthub.eu"
tags: [blog, raw]
---

# How software development lost its way, and how we can continue to make serious software

Source: https://berthub.eu/articles/posts/how-software-development-lost-its-way-but-we-should-continue-with-serious-software/

As I write this,
I am in a state of mourning
. The world of serious software development had been declining for a long time now, but now it is near death. People are leaving our world in droves for agentic pastures new. Pastures which I think can’t in the foreseeable future be recognized as serious software development.
Unabridged audio version of this article (narrated by me)
Here is the short version, but do read
the whole thing
for nuance and supporting references:
This article is for people who rely on, or who write serious software. Serious software powers services that people long term depend on in order to get on with their lives, sometimes quite literally. Software with staying power grows new features and use cases, and inevitably also complexity. And over time, such complexity makes it difficult to add functionality or fix bugs without creating all new issues.
This is true for both human and AI-generated code. “Programming is understanding”, and a human team over time develops a great understanding of software. This understanding allows them to manage complexity and shoehorn in new functionality, while maintaining quality.
Such understanding can come from physically typing in the software, and thinking things through well. The managing of complexity is also strongly encouraged by programmers feeling in their bones that doing it badly will be very painful down the road. A well-functioning software team develops a store of knowledge with a deep appreciation of what is good and not.
When software code is emitted by AI, no such understanding develops.
The speed at which code is generated is such that developers profess (or boast of) not even reading the code anymore. This sets us up for inevitable problems down the road. Complexity is not a solved problem, and in fact, LLMs appear to excel at creating more of it. It is already observed that over time AI has ever more problems adding in new capabilities without disturbing existing behaviour.
This despite AI being able to deliver incredibly impressive stunts in emitting software in the short term.
My thesis is that “programming continues to mean understanding”, and that current AI-powered developers are not building up such understanding, and that this constitutes a bet that if the AI codes itself into a problem one day, we’ll always be able to rely on AI to “understand” not only the mountain of software, but also the needs and requirements of the users, and save the day.
For now this seems like a very risky bet for serious software. And structurally, I don’t see this changing anytime soon. The very best developers may be able to document and study the AI output continuously and gain such an understanding. But this is not what most “agentic” teams are doing. Very much not so even.
The article then continues with the challenges facing us remaining “serious software developers”, and how we might still eke out a niche. This will be hard work, and means having to work vastly differently from the mainstream, which in turn also means having to maintain our own infrastructure.
Eventually the world may come round to our point of view that programming means understanding, and that it is good if some humans do that understanding. And by that time I hope we’ll still be in business.
Before opining on this article, please do read the whole thing, including the Q&A section at the end! Also, many thanks are due to the proofreaders who helped to improve this post. Here goes:
Serious software is the stuff the people rely on to get on with their lives, sometimes quite literally. Software that might live for a decade or more, having to be adjusted to changes in environment and demand along the way. Serious software is not a one-off thing, it is a process.
Writing serious software has never been easy. First, we don’t have a proven process to craft good software. Not even close (except maybe in spaceflight). But secondly, people are also demonstrably terrible at understanding
the complex
world
the software has to work in
. We learn by doing. No one can write the requirements up front, because before you automate something, you won’t find any explicit and correct record of the expectations and rules of the system.
Although we’ve found no formal way for writing correct software that also reliably pleases users, some people had over the years found ways of incrementally getting (and
staying
) there. This is what I call serious software development.
Note that a lot of corporate software is definitely not serious & breaks all the time. We tolerate this because of what has been called
bug blindness
. It may be regarded as ’normal’ even. But you can’t fly an airplane this way.
Programming is understanding (Kristen Nygaard)
This excellent quote by
the co-inventor of object oriented programming
actually goes two ways - you can’t successfully write code if you don’t (yet) understand the problem. And the other way around, once you HAVE written working code, you end up with a superior or perhaps even supreme understanding of the problem. And your code.
As they say, if you want to understand something, teach it to someone else. To which I add, if you really
really
want to understand it, also write a computer program that has to do it.
Successful computer programs embody this. There is an iteration between what we thought the program would have to do, and what it turns out it actually has to do. While doing, we also learn the errors of our ways in
how
the software does what it does.
As development and maintenance progress, both our understanding of the software (‘how it does it’) and our understanding of our deliverables (‘what should it do for people’) increase.
And eventually we end up with a group of people who can reason about both, and do so coherently. Bad ideas for expansion are understood to be problematic. That group also understands why some things in the code are easy, and which things are terribly hard and best avoided.
These people will also be able to defend the solution against product managers, sales people, industry hypes and senior management. All in the interest of maintaining quality.
That at least is the hope. This did not always work, but sometimes we had pieces of software that stayed good for a decade or more. And I think this incremental
learning
process is the only way to get there, as also captured by this quote, which is universally true: “A complex system that works is invariably found to have evolved from a simple system that worked” (by
John Gall
).
The right amount of friction
As the programmers and designers type in the code, they face friction. Typing is no fun. Refactoring is no fun. This friction favours thinking ahead. “
Measure twice, cut once
” comes to us from the world of carpentry, for a similar reason. Cutting it wrong is expensive.
Or from biology, “
A couple of months in the laboratory can frequently save a couple of hours in the library
” (by Frank Westheimer).
It really pays to think the problem through, and the physical act of typing it in provides a lot of encouragement to in fact think things through first.
And over time, as a developer gains experience, they will develop a sense of which code will cause problems down the road. This is almost a physical feeling while typing in the actual lines of code. A smell perhaps. “This is going to suck in a few years”. So let’s instead do something else.
In addition, the physical typing/thinking work involved also strongly favours modular code that can be reused later or even in other projects. This is also good.
Similarly, if adding a dependency to a project involves significant work, you do think twice. Without full automation you’d never end up with 1600 dependencies including ‘
left-pad
’. It would simply be too much work to make that happen.
Complexity is widely recognized as the biggest enemy of quality. The sheer effort of crafting code prevents codebases from ballooning in size. And one of the guaranteed ways to get unmanageably complex code is by having way too much of it.
So friction is good. But not necessarily always. Electrical screwdrivers are pretty good things. But even there you can see how people might think through a design if they knew they’d had to manually work in 250 screws. The analogy does break down a bit because the act of manually driving in a screw is not very educational, unlike typing in a function that mangles data in some way.
So I’m not here to say that you should bang in the ones and zeroes directly and eschew such niceties as a compiler or text editor!
However, we do need an appropriate level of friction. And guess what takes that all away.
The brave new world of AI-powered development
LLMs perform
astounding coding stunts
. It is no use trying to deny this. It is remarkable what people are able to achieve with AI-assistance. It is incredibly interesting how LLMs, the famous “stochastic parrots”, are able to do this. I suspect we don’t really know. This is not to add to the mysticism promoted by the likes of OpenAI and Anthropic. I
wrote about this conundrum earlier
, and is fascinating. If this is a parrot, it is a very special parrot indeed.
Despite this fascination, we can still be sure that LLMs aren’t actually little human beings, let alone human beings who care about the long term stability and maintainability of our important software.
Programming is understanding
. But if the AI does the actual programming, who gains the understanding of the resulting project? Not the person commanding the AI for sure. This means that inevitably, the human beings will lose control over the mountains of code produced. LLMs themselves also
do not build up a persistent understanding of the project and its historical trade-offs
. They are not coworkers or team players in that way.
Now, there are some people who can probably benefit from AI
and
remain in control of the software.
I think the SQLite folks stand a chance of doing so
. But they are an entirely exceptional group of people. Almost no one does it like they do. That a few people could get that right does nothing for the majority that very much won’t. I could envision the very best developers amplifying their prowess with AI. But I can far more easily envision the majority of developers enfeebling themselves.
Experience clearly shows that AI-powered developers scarcely look at the code that is generated for them.
They boast of this even
. And it is a lot of code they cause to be created too. And the more code there is, the more important that people understand what is in there. It also appears that once programmers have offloaded their programming to LLMs their own coding skills atrophy rapidly.
Software development late 2026 is truly flying blind here - we know the developers are not building an understanding of the huge amount of software they are causing to be emitted. And programming used to mean understanding. We also accept the risk of losing those original coding skills. But apparently this is fine.
The bet appears to be that if needed we can always ask LLMs to find out what the pile of code all means. Because eventually there will always be problems and challenges and we’ll have to know what is going on. And we’ll simply have to ask the LLM since the programmers have not built that level of understanding. The sort of understanding we used to rely on. Which was already a struggle to maintain for larger codebases also.
The hope then is that in the future the LLMs can do
everything
without us. Relying on future “as a service” LLM’s being able to continue to master the ever more gigantic and complex codebases seems quite risky, but it is a risk people are taking.
Another conceivable future route is ‘disposable software’, where we simply start anew once a codebase has become too complex. And when we restart we might prompt it right in one go. And hopefully the LLM will be able to migrate our data and users from the earlier attempt. For some purposes this will be good enough.
However, I’m not convinced any of these approaches will be tenable, except for software that is used briefly or where failure can be tolerated. Yet, everyone is charging ahead to the brave new world of agentic software development. Even for ‘serious software’.
As an aside, few people talk about this, but try to get Anthropic or OpenAI indemnify you
fully
against intellectual property claims on the output of their tooling. Seems more thought should go into this. Who owns the rights to all this code?
Why people do this: the pre-AI state
Pre-AI, software development was already in a rather bonkers place. As I wrote earlier,
no one blinked an eye at a birthday calendar featuring 1600 dependencies and clocking in at millions of lines of code
. In addition, quality was already dire.
It appears that there can never be enough layers between the intent and the transistor. We now have frameworks that build on frameworks that pull in millions of lines of
untrusted
and
unvetted
complexity before they’ve delivered a proper ‘Hello World’. People look at you weirdly if your project is a few thousand lines of code based on one or two programming languages, and which does not need all kinds of cloud services, transpilers, and vast dependency frameworks and ‘bundlers’ to deploy.
The complexity of software development was reaching such levels that it was getting nearly impossible to get started from scratch. In this way we were imposing a lot of cost on new entrants. It is not weird therefore that an AI that does all the boilerplate for you was welcomed with great enthusiasm.
If we want to relate to the current AI software development trends, we must be very honest about where we come from. It was not good, and we need to return to a simpler and more robust time.
And now what?
At first I thought I was no longer part of the world of software development. But as a famous Californian actor once said,
I did not leave the Democratic party, the Democratic party left me
.
I’m still trying to do serious software development. I’m unsure what most everyone else is doing, however. And I don’t think they know either.
Serious software - Photo by
Ana Garnica
on
Unsplash
Maybe a new field will develop, where AI-assisted developers find a way to re-implement “Programming is understanding”. Because if they want to stick around, they’ll have to - you can’t do multi-year software development without knowing what is in the code or how it works.
A proof of concept easily rocks. But let’s see your software go out there for a few years and see how it evolves with the changing needs. Initial signs are not yet encouraging.
The remaining serious software developers
Our world is becoming smaller. We’ll have ever more problems with the tooling we use. Will there be old school compilers and languages you can use without AI support a decade from now? Will there be documentation? Will there be sufficient libraries to help us interact with the world? I’m not so sure.
We’ve become somewhat of a ‘special interest group’ this way. Much like people manually repairing old watches, or keeping historical (but still useful/used) equipment alive.
Yet I suspect at least some of us will continue to see our services in demand. There must be people in aviation (avionics), spaceflight, medical systems (think implanted defibrillators, insulin pumps), industrial control systems, (nuclear) power plants, election systems, telecommunications, bridges, elevators, tunnels, etc. that still care about people knowing what they are doing.
Most software development was already crap, and this was accepted.
People are oddly accepting of things not working well, to the point that they might not even notice
. The critical niches I mentioned above have always had to distance themselves from “shoe-store grade software”. I know they too are struggling though - there are now cloud controlled elevators, for example. And yes these stop working without internet.
Even as LLMs progress, I suspect there will remain a (niche) interest in software teams that can still deliver “programming is understanding”.
A key issue is that much of our clientele was not that interested in quality software anymore, even as we strove to deliver it. And you can now easily create software which at least appears to function without us.
So it is going to be quite cold out there for many serious software developers.
Taking care of ourselves
To continue developing serious software will require us to maintain our own infrastructure. And we should likely divorce ourselves from frameworks based on frameworks with 1600 dependencies.
This effectively entails a double divorce - we’re going to type in our software ourselves, and understand it. And we are going to use different frameworks from most of the rest of the world.
The good news is that many of the tools we enjoy working with already exist, even as their maintainers are
frequently losing their way
. We may have to fork projects at the point where their developers still understood their software, and take it from there and gain our own understanding.
Because that should be our goal, build serious, dependable software, based on dependencies of which we know that the developers there are doing the same thing.
And we should also ourselves strive to be useful dependencies for other developers similarly longing for working with code that people understand.
And maybe eventually the world will come round to our view again, that programming is understanding, and that it is good if a bunch of humans are doing that understanding.
Q&A
Q: AI can do great things and you should not be so negative
A: I do mention the great stunts AI can perform. But we really don’t know how AI-powered development will build up an understanding of projects (or where). And by definition we do not yet have a few years of experience that could tell us.
Q: Any use of AI is unacceptable for ethical and environmental reasons!
A: I also have grave issues with AI for that reason,
and I even wrote that up
Q: AI in the right hands is great!
A: That may well be, but is it in such hands? The article posits that some groups could really amplify their skills, if they go about it very carefully. It is just that we’re not seeing that.
Q: Previously, code was also bad, so don’t complain about AI problems
A: This is also in the piece. We should strive to do better.
Further reading
