---
title: "Rebuild What, Exactly?"
url: "https://samhenri.gold/blog/20261209-rebuild-what-exactly/"
fetched_at: 2026-12-12T10:00:18.356305+00:00
source: "daringfireball.net"
tags: [blog, raw]
---

# Rebuild What, Exactly?

Source: https://samhenri.gold/blog/20261209-rebuild-what-exactly/

Mark Gurman spent this past weekend
advocating for Apple to fundamentally rearchitect iOS
for the AI era. John Gruber wrote
a good response to it
, which quoted a particularly…
irritated tweet of mine
. I want to elaborate on that tweet because there is an honestly interesting discussion to be had here, and I worry that some of the more interesting details are getting lost by chucking fortune cookie sized quips past each other.
When somebody says Apple needs to rebuild iOS, I would like to know at what level of abstraction they are proposing this happen. Are we replacing XNU? Is there something about the way iOS manages processes that he takes issue with? Does he want Apple to relax some of the
restrictions on background execution
? I could imagine a lengthy and productive argument about sandboxing alone. Or are we talking about the part of the phone with the little pictures of apps on it?
If you work on any of this stuff for a living, being told to fundamentally rearchitect iOS is about as actionable as being told to fundamentally rearchitect a hospital. I’m going to need to know whether you take issue with the plumbing or the practice of medicine.
Gurman spends quite a bit of the article lamenting the persistence of the app grid, so I have to assume at least some of this is about SpringBoard. He invokes George W. Bush’s presidency and LeBron James’ early career to convey how old this interaction model is. Man, oh man do I have some troubling news about how old the text insertion cursor is.
The historical analogy Gurman makes is particularly weird because the
development of the original iPhone
is a spectacular example of the utility of software abstractions. Apple brought over the kernel, the BSD underpinnings, the Objective-C runtime, and a whole bunch of infrastructure from the Mac. The physical characteristics of the device necessitated a new UI framework, new interaction conventions, different resource management policies, and so on. They had to figure out which parts of the Mac were specific to the Mac and which parts were useful for computing more broadly.
“
iPhone's OS was called OS X
” by
Nobuyuki Hayashi
,
CC BY 2.0
The beauty of having spent decades building all that infrastructure was that Apple didn’t have to reinvent computing to invent the iPhone.
I don’t understand why we’re invoking this as an argument for a rewrite.
What is an app?
Something that frustrates me about the discourse around agentic computing is that people use the word app to describe a number of things that happen to have been bundled together for most of the history of personal computing.
An app is a unit of software distribution. It’s a collection of executable code and resources. The system ascribes certain entitlements to that code and imposes restrictions on what it can access. For the purposes of Gurman’s article, though, an app seems to be mostly a rectangle full of UI that appears when you tap something on your home screen.
Getting rid of the rectangle doesn’t absolve Apple of having to figure out what to do with the code.
I worked on the NY Times’
App Intents
implementation in 2024. One of the interesting things about that project was having to think about what constituted a game or an election result in the absence of any of the UI we’d designed for it.
Say you want Siri to know something about a game. Ordinarily, all the information needed to answer your question might already be somewhere in the app. It would be fairly ridiculous, however, to have Siri launch the app, navigate to the appropriate screen, and read the text off of it. We can just give the system a representation of the game and declare some operations that can be performed on it. There’s no reason for the view tree to be involved at all.
If you’ve written an
MCP server
before, this should all sound remarkably familiar.
What I’m particularly interested in is what happens when the work outlives the invocation of an intent. Suppose something I’ve initiated on my iPhone is going to take six hours and involve four different apps. I’d like to be able to go about my day, come back to it whenever I want, and see how far it’s gotten. I don’t particularly care if any of those four apps are still running.
There’s quite a bit of API design to be done here. I’d also have a tremendous amount of fun designing the UI for it. I keep thinking about the app switcher, which is a nice spatial representation of the places I’ve been on my phone but would be a fairly useless representation of the work my phone is doing for me. Where do I go to intervene in something that’s already underway? Can I revise the instructions halfway through?
Anyway, we’ve already gotten considerably further into the weeds of what Apple might actually have to do here and have yet to establish why we need to throw out the fucking CPU scheduler.
Sometimes I don’t know what I want.
A peculiar characteristic of a lot of the demos of this stuff is that the person in the demo knows exactly what they want before they’ve even picked up the computer.
Fair enough. I know exactly what I want when I visit Delta’s website 24 hours before a flight. I have absolutely no interest in the intervening activities. I’d be delighted if my phone just checked me in and plunked the boarding pass in Wallet.
What am I asking an agent to do when I open Maps and start panning around Manhattan? Half the time I’m just being a snoopy lil scamp. I do something similar in Photos, where I’ll open the app to find a picture and then end up scrolling through an entirely different year.
A lot of my job is like this, too. I can spend an inordinate amount of time moving something around by a few pixels or tweaking a particle emitter’s lifetime by one second increments. If you asked me how far I wanted to move it before I’d started moving it, I wouldn’t know what to tell you. That’s why I’m moving it. With my hand.
Consider the amount of information you get out of dragging the warmth slider in Photos all the way to the right and then slowly bringing it back. I can do that in about two seconds. Now imagine having to sit there dictating successive amendments to the white balance of a photograph. A little warmer. No, less than that. Somewhere between the second and third ones. You’d start to lose your goddamn mind.
I want an extraordinarily capable agent on my phone. I also want a warmth slider. In the course of using my phone on any given afternoon, I suspect I’ll avail myself of both.
And I can’t fathom why the two modes of computing need to be mutually exclusive.
Someone has to figure this shit out.
The part of Gurman’s article I take the most issue with is his characterization of Federighi and the role of Apple’s privacy and security establishment in all of this.
Let’s say Delta cancels my flight at three in the morning. I’ve previously told my phone to rebook me if this happens. There’s a flight leaving JFK in the morning for $900 and one leaving Newark in the afternoon for $300. I live on the Upper East Side. I have a meeting at two. I’m also asleep.
What, specifically, did I consent to when I told my phone to rebook me? I certainly didn’t give it carte blanche to spend $900 every time an airline inconveniences me. Does Delta’s app get to know the contents of my calendar now? Presumably something has to coordinate with whatever service is arranging transportation to the airport. How much does that service get to know about me? And God help us if somebody figures out how to get a prompt injection into the description of a fare.
Somebody has to sit down and design the UI in which I stipulate all of this without making me feel like I’m doing taxes.
These are not a bunch of pesky little questions that the privacy people bring up at meetings to make everybody else’s day worse. This is what the entire field of HCI is barreling towards.
And if you’re Apple, you have to codify that contract in a set of APIs that thousands of developers (and millions of coding agents) with wildly different degrees of competence are going to implement. Good luck!
I could be sympathetic to the idea that Apple needs to move with more urgency than an annual cycle. There’s a nonzero chance that the most important software platform on the iPhone ends up belonging to not-Apple. Gruber points out the irony of Gurman criticizing Apple for layering AI atop iOS while its competitors are apparently posing an existential threat to the company by doing just that.
I’d go a step further. The fact that these companies are able to build increasingly sophisticated computing environments atop iOS should engender some curiosity about what is possible when you have full control over the underlying platform.
Think about how much infrastructure OpenAI has had to build to get a computer to do things on somebody else’s behalf, all while being subject to the restrictions Apple imposes on a third-party iOS app. Apple could ship a daemon. Apple could fuss around with the permissions system. Apple could introduce a new new kind of app extension, with its own execution semantics, and give developers the means to participate in all of this.
Apple could even put something on the home screen! We do, in fact, have the technology.
I’m dying to know what the people who spend their days thinking about operating systems at Apple have in mind for the next few years. I’d like to read about their ideas and their disagreements in considerably more detail.
I find those questions considerably more interesting than the question of what the home screen should look like.
