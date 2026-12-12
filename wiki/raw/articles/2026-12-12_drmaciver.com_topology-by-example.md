---
title: "Topology by Example (blog post)"
source: "https://drmaciver.com/2026/12/topology-by-example/"
author: "David R. MacIver"
date: 2026-12-12
type: raw-article
scraped: 2026-12-12
shared_by: "@drmaciver (X scan 2026-12-12, tweet 2131750372431860117)"
tags: [raw]
---

# Topology by Example

David R. MacIver's Blog — 12 December 2026

In my Post on AI in mathematics I mentioned this interesting little project that I was working on. It's since graduated from "interesting little project" to "potentially world-changing obsession", so I'm going to tell you about it in more detail.

> I once went to a talk by, I think, someone from Mozilla. I remember very little about it except for one line, which is that she said something like "People often say to me that they can't change the world, but of course you can. Everything you do changes the world". Anyway this is a little more world-changing than "Everything you do changes the world" but not necessarily a lot. I rate it as likely to cap out at between about 500-2000 milli-Hypotheses in terms of amount of world-changing for things I've done.

Topology by Example is an attempt to provide one answer to the question "What genuinely new ways of doing mathematics can AI enable?", rather than just having AI do the old way of doing mathematics at a break-neck speed.

It starts from a pretty basic question: What sorts of topological spaces are there? For example, is there a biconnected Polish space without a dispersion point?

> [footnote] This is an absolute bastard of a problem. I've spent so many tokens on it, and I don't have the first idea of how I might tackle it myself.

There's a pretty long track record of asking this sort of question. Point-set topology has a bit of a deserved reputation of being a field of just coming up with weird and wacky examples. Steen and Seebach's "Counterexamples in Topology" is a classic of the field for a reason, and π-Base is a modern version of that, with an online searchable database of spaces and their properties.

But it occurred to me… really only a week or two ago… that this was a great way to use one of my favourite features of AI: **You can devote an unreasonable amount of effort to relatively minor problems.** We've already seen the success of this approach with the Equational Theories project which looked to prove or refute every implication between a class of equational laws a magma can satisfy.

In the context of topological spaces, this means we can ask all questions of the form "Does there exist a topological space with these properties?" as long as we have an adequate database of topological properties, which we can easily get from the existing pi-base database and formalising more as we encounter them.

More precisely: Pick some set of assumptions, and some properties of interests. Given those assumptions, which combinations of those properties are possible?

I've been roughly grouping questions like this into monographs, which explore some set of properties and assumptions, and provide good exposition about the properties and how they relate, and walks you through all of the constructions. [footnote: Well, as good as an LLM can currently write, which is pretty good. Still needs work.]

Because these properties are quite tightly interlinked, you can scale to pretty large sets of properties. Topology by Example 1: Separation, Connectedness, and Covering covers 30 properties, but that's only 1467 actual possible combinations rather than the billion or so that you'd get if every combination was possible.

Once you start asking questions like this, something neat falls out: **You get to start automating problem discovery as well as problem solving.** Any set of properties you care to name gives you a table of rows to work through, and from that you get to start to find out where the interesting bits live by finding which parts of those combinations are actually hard. I've got quite a few work in progress monographs in the list that just arose because I was curious about a particular group of properties or type of topological space.

Currently the one I'm most excited about is a new one that will be landing soon about finite topological spaces.

One of the reasons why I think this is neat is that it gives us quite a lot of ability to get LLMs involved in the production of new research frontiers in mathematics rather than just the consumption. Don't get me wrong, I've got a leaderboard like everyone else and if you want to donate tokens in exchange for topology points, I'd be delighted. [footnote: I unironically think these leaderboards are a great innovation in mathematical research, even if they're a bit obnoxious. Very much remind me of the SETI at home days.]

But I think there are two very interesting things about my open problems.

- A fair number of them are semi-automatically produced from my dataset. For example, combinations of topological properties that we've never seen and haven't proven are impossible, or proving transfer theorems for particular constructions or properties of particular spaces. [footnote: They're not fully automated because I have an LLM in the loop that looks at the generated problems and checks if they're trivially solvable and if they are it solves them instead of putting them on the list.]
- They're designed to contribute to a cohesive body of theory around a shared problem domain, so the thing you're doing by submitting an entry is not just solving a problem, but contributing something that can lead to making the whole project better.

> is important, because another thing I'm trying to do with this project is something like… put so much theory in one place that new theory just starts falling out automatically from it.

"That's not how it works, David" you might reasonably reply, but I actually think it is! Innovation often comes from combining different ideas well, and what you need is a way to accelerate serendipitous encounters between things that work well together. Normally the sites for that are like one person's head, or a maths department. Being able to gather all of this information together in one place where you can see how all the pieces fit together coherently is a genuinely novelty, enabled by both Lean and LLMs. [footnote: And most of this is gathering. There's plenty of novel research in this project - probably far more than I know - but most of it is still gathering results from literature, and I regard that as a good thing.]

This is useful for both machines and humans.

**For humans:** Each of the monographs I'm putting together is something that shows one small segment of how things fit together, and would previously have been years of work to write. Now it's days of mostly automated work. It's now incredibly easy to get a custom piece of fairly high quality exposition about the particular parts of the problem you need to understand.

**For machines:** One of the reasons why LLMs have been so productive in mathematics is that they're very good at pulling in disparate bodies of theory. But actually once you've already got the material formalised, you can also just treat this as a search problem - there are a large number of formalized theorems about properties, constructions, and how they relate, and once you have those a lot of the time you can resolve things with pretty classic automated theorem proving because you've already done the hard parts.

Anyway, I think the future of mathematics is going to have a lot more artefacts like this: Things that act as databases and repositories of mathematical knowledge, where a lot of the routine grind is at least semi-automated. I think, at least for now, there's still plenty of space for human mathematicians in the loop of the grind, [footnote: Many of the hard open problems on the site are ones that I suspect an LLM plus a good topologist could crack, but I am very much not a good enough topologist for and they get stuck on too.] but I think there's also a lot of room for treating these as objects of study. You've got this giant zoo of weird and wonderful things, but why does it work like that? How does it all fit together? How can you use it? What's really going on here?

It's going to be a very different way of relating to mathematics, but I think it's a genuinely interesting one, and I'm excited to see how projects like this can be part of the future of mathematics.

And in the meantime, if you're interested in this, point your LLM at the Agent FAQ and go earn yourself some topology points.

## Related

- Site: https://topologybyexample.com/
- Repo: https://github.com/DRMacIver/topology-by-example
- See also raw/articles/2026-12-12_topologybyexample.com_home.md, 2026-12-12_topologybyexample.com_tbe-op-0169.md, 2026-12-12_github.com_pr-356-finite-t0-spaces.md
