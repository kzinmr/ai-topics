---
title: "Funding incentives for OSS are changing"
url: "https://jyn.dev/funding-incentives-for-oss-are-changing/"
fetched_at: 2026-12-14T10:10:48.311740+00:00
source: "jyn.dev"
tags: [blog, raw]
---

# Funding incentives for OSS are changing

Source: https://jyn.dev/funding-incentives-for-oss-are-changing/

This post is part 2/4 of
What should Rust do about AI reimplementations?
.
The next post is
Open Source is about design work
.
You can’t sell software, the only thing you can sell is infrastructure.
I'm going to have to take the software and figure out infrastructure that's really hard for people to build, and then sell them that, and then we'll run our code on it.
Ashley Williams
Previously, I talked about how OSS projects need to consider the needs of companies, even if only for their own self-interest. Now, I want to talk about how those needs are changing.
Show me the incentives and I'll show you the outcomes
In order for us to talk about why funding is changing, we have to talk about how funding works today.
For companies to
use
open-source, it has to be worth more to them than just rebuilding the software internally.
A few years ago, the tradeoffs here were relatively clear:
Building software is hard, the open-source software exists already, why bother rewriting your own thing when you can use curl for free?
But
using
free software is different from
paying
for it.
Some companies will pay the maintainer of curl, Daniel Stenberg, a pittance, but most of them will just ship a GPL license and call it a day.
If Daniel actually wants to make money, he has three main choices:
Run hosted infrastructure, a.k.a. the AWS model.
Sell feature development, a.k.a. the Igalia model.
Sell a support contract, a.k.a. the Red Hat model.
Daniel does in fact do this
.
Often these are combined in a single company, or paired with donations.
Hosted infrastructure
Some hosted infrastructure is essentially "you can self-host this, or you can pay us to host it for you".
Confluent, Bitwarden, Zulip, and other medium-sized companies tend to work this way.
The problem with this is that it's really really easy for AWS to build Amazon Managed Streaming for Apache Kafka and shoot your margins down to a razor's edge.
They have the compute, they have the economies of scale, and they have the engineers.
As Evan Czaplicki says,
“Jeff Bezos is out there. He's looking for you.”
.
This is how we get "open-core" software, like Cloudflare Workers.
You can look at
workerd
on GitHub, but you can't run it, not really.
It's not useful unless it's running on
Cloudflare's edge
, or testing a program meant to run on Cloudflare's edge, because it's too interwoven with the rest of their product suite.
So workerd is Open Source, in the sense of an open community, OSS license, and source-available, but it's not
free software
in the "libre" sense; you can't change it in any meaningful sense without Cloudflare's approval.
This means that AWS can reuse ideas, by noticing new features from Workers and rebuilding them in AWS Lambda, but they can't reuse the code itself, it's just not useful to them.
We'll come back to how workerd is interesting later.
LLMs are changing incentives
LLMs, love 'em or hate 'em, are changing the software industry.
In particular, if you look at our three models—hosted infra, feature development, and support contracts—LLMs are
really good
at those things.
They can help you
self-host the homelab of your dreams
.
They can build features in hours, not days.
They can't be legally responsible for bugs in the way that Red Hat can, but they sure can fix the bugs for you,
even when paid support gives up
.
How does this affect what open-source
is
?
If you want to build, for example,
a tool that searches Bluesky posts
, there's not really much point in reusing the code anymore because people can just
vibe-code up something similar
in a few minutes.
Small devtools, as a category, are generally either going to date to before the LLM era, or be relegated to
situated
use only.
Forks are becoming cheaper—but also less destructive
Large projects are affected too.
It used to be that maintaining a fork was quite expensive.
Libav, Waterfox, and io.js all eventually died or merged back into mainline because it was just too hard to keep them up-to-date.
BoringSSL survived, but only because Google dedicated a team to working on it.
"Soft-forks" were more often things like
KLEE
:
research projects that rebase only once every few years, and are accepted to be massively out of date if necessary.
The forks that did survive turned into "hard-forks", which gathered their own community.
We can see this in the "lineage" of software programs:
We talk about Linux and BSD "deriving" from Unix, Rust being "descended" from C++ and OCaml, and rewrites like Mozilla's Quantum and Fission.
Some of these aren't literally forked from the same code, but we can trace their ideas back to earlier projects, we can follow ideas as they spread through a community.
Notably, these new projects tend to divert funding from the old ones.
With LLMs, forking isn't so expensive anymore.
You can literally tell an LLM to fix all the merge conflicts for you (including semantic conflicts!) and it will go and do it.
People have used LLMs to soft-fork
Forgejo
,
vLLM
,
Godot
, and
Immich
.
These are not trivial projects!
What's interesting is that these aren't "sucking the energy out of the room" in the way that forks used to.
There's not a giant community split between 2dog and Godot, like there was for BoringSSL and OpenSSL.
Instead, LLMs make it so that there are "fuzzy clusters" of projects around a core: interacting, rather than competing.
Even "semi-hostile" projects, like the
Relax
compiler (a rewrite of Rust that changes the language, not just the toolchain that implements it), can serve to show the main project what's possible if we give up on backwards- and forwards-compatibility .
Previously, this only tended to happen through entirely new projects, such as when Python added pattern matching in response to Rust/Haskell/OCaml; but now experiments can be done on the original codebase itself.
These experiments and interactions can happen intentionally, through issues and discussions, but they can also happen unintentionally.
Take for example Pi, a minimal open-source agent harness.
If you tell an agent to build a Pi extension, the first thing it does is to search online for examples that other LLMs have built.
In a way, this is a total rejection of the idea of copyright:
Not only have the LLMs trained on every text a human has created, but now they go out and read the text that other LLMs have created, which
cannot be copyrighted
.
There's "tacit knowledge", spread through GitHub and forum posts and agent sessions, that isn't documented anywhere.
Sometimes there aren't even humans involved!
It's as-if for decades programming has been
invented
, but all of a sudden, it's instead being
discovered
.
Compute is still expensive
So far, we've talked mostly about software.
But you need hardware to run software; sometimes quite a lot of it.
Let's take Rust as an example.
Rust needs compute
The Rust Foundation spends quite a lot every year: their
2025 annual report
shows nearly 5 million USD spent, most of which goes directly to
employing or contracting people
to work on the Rust Project.
But looking at cash alone doesn't give us a good sense of what's happening, because most of the funding comes in the form of credits:
GitHub Actions credits
,
AWS credits
,
GCP credits
,
CDN credits
,
AI tokens
.
In other words, compute.
Why does it need all this compute? Where is it even going?
Most of it goes to CI and rustup downloads.
By my numbers , Rust spends about a million and a half on that infra alone.
OK, but does it
need
that compute?
“Rust is just bloated”, I already hear Hacker News say.
No. Wrong.
Python spends
$6 million in cash
and
$4.5 million in in-kind donations
every year—and that's for an interpreted language.
TypeScript
uses
$2.5 million
(estimated) worth of Azure credits on downloads alone;
Go
uses
$2 million at GCP
.
At this scale, there just aren't that many order-of-magnitude improvements possible.
Buy or build? Rent or own?
The incentives around hardware spending are interesting.
With software, there's a high fixed initial cost, plus a much lower ongoing cost for maintenance.
Every piece of software is bespoke; engineer time and design are not fungible.
With hardware it's the opposite: because it's so commoditized, you can slot just about any piece of compute into a time-sliced VM.
How does this affect behavior?
Well, for software, there's a strong incentive to reuse the existing code so you don't have to repay the initial cost.
And for some companies, hardware really is a large up-front cost; not many companies are buying dozens of Oxide racks a month.
But the Magnificent Seven already own millions (billions!) of dollars of fungible hardware.
This is one of the reasons they're so willing to make in-kind donations; they're paying wholesale on existing capital.
So actually running a million and a half of CI is not unthinkable for them, especially if they only support the platforms and download sources they actually care about.
This means that the infrastructure costs of a fork are quite high for medium businesses, but rather low for hyperscalers.
The same is true for token costs: expensive for small business, cheap for hyperscalers and frontier labs.
Burning half a million dollars in tokens is quite expensive for Makepad, but relatively cheap for OpenAI.
Earlier we talked about
workerd
.
What makes
workerd
interesting is that exactly the same model that made it useless to AWS earlier still makes it useless today.
Having cheap LLM tokens doesn't make it any easier for AWS to reuse
workerd
's code; they still don't have Cloudflare's product suite, nor the settlement-free peering agreements that make it cheap for Cloudflare to give you free egress.
So
companies
have a way to avoid the Jeff problem, by owning their own compute and product suite, and centering their code around that suite.
What about open source? How can we avoid getting Jeff'd?
What can we make of all this?
I've talked a whole lot about how things are changing.
The main takeaways I think are important are:
All existing funding models for selling open-source software are being undermined by LLMs: hosted infra, service contracts, paid development.
Hosted infrastructure can still be a differentiator, but only if your software can't be self-hosted, or if you own the underlying compute.
Forks have become massively cheaper, while also becoming much less destructive.
In my next post, I'll talk about what open source projects can do in response.
Appendix: Compute calculations
NOTE: all numbers in this section are derived purely from public information.
That said, given my insider knowledge, these numbers look about right, at least to an order of magnitude.
CI
Rust's CI is on a whole 'nother level.
It starts
92
GitHub Actions jobs
on each full workflow (PR merges and
@bors try
runs
), split between hosted runners and
self-hosted AWS EC2 instances
, which take a total of 144 runner-hours (3 hours wall-time). 
It runs about
1750 full workflows in a month
.
If it were to pay
full pricing
for that compute, it would spend about $600,000 USD on CI alone every year.
Crater
Crater runs
once per release
(possibly including multiple beta releases),
and
on-demand as requested by a Rust team member
, about 275 times a year in total, nearly continuously.
Each
run
takes about 40,000 CPU-hours.
At
full pricing
, it would cost about $1,300 per run.
Accounting for smaller subsets and cancelled runs, Rust would spend about
$200,000 USD on Crater in a year
if it paid full pricing.
CDN Egress
Fastly
reports
that the Rust Foundation used about 2.5
petabytes per month
in 2024; it's likely higher now.
Naïvely extending their
8 cents/GB
to that scale would give $2,400,000 USD per-year;
but if we compare against CloudFront's pay-as-you-go
blended pricing
of 3 cents/GB for the first 5 PB, a large company would probably pay closer to $1,000,000 USD.
It's still a staggering amount of money.
This post is continued in
Open Source is about design work
.
