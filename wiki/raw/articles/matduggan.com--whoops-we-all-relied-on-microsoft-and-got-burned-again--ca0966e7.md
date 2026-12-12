---
title: "Untitled"
url: "https://matduggan.com/whoops-we-all-relied-on-microsoft-and-got-burned-again/"
fetched_at: 2026-12-12T10:00:18.632632+00:00
source: "matduggan.com"
tags: [blog, raw]
---

# Untitled

Source: https://matduggan.com/whoops-we-all-relied-on-microsoft-and-got-burned-again/

Stay in technology long enough and you learn each company's tic. Fire the CEO, reorganize, rebrand, merge, it never matters.
IBM ruins whatever it buys because it tries to slot it into its global sales channel and nobody can survive that process. When every customer can now demand new features, you end up making no progress. Oracle seems like a good idea but at the end of it everyone from customers to its own employees seem to get screwed by them. I've never had an employee preemptively apologize for where they work like Oracle employees have in two different situations. More shame than a Lockheed Martin engineer. PayPal is always gonna end up holding onto your money somehow.
Nobody has this worse than Microsoft.
The iteratively self reinforcing cycle
The mediocre cycle can be described as the following. Microsoft will do something genuinely good. MS-DOS, Windows 95, DirectX, Excel, Active Directory, NT Kernel, etc. Something that when you see it you you think "oh that's a great product that really solves a problem in my life". You will assume that Microsoft will take care of this product and do a good job with it. Then they will fuck it up and destroy you because you were idiotic enough to rely on it.
You will consider leaving the Microsoft ecosystem, but because the
previous iteration was good
there hasn't been enough oxygen to make a competing product. The next version will be juuuuuust good enough that you don't leave, then the one after that will be terrible.
You cannot have 2 good releases of Windows one after another. One must be good enough to give you hope that the company has turned around, then the next must cause you actual pain and fill the internet with tips on how to get on whatever super extended support release system they offer for the previous version. Nothing screams "successful OS launch" like piracy websites launching crackers to let you
not
use the latest OS you got for free.
To me there's no greater example of this cycle than Exchange 2010. Database Availability Groups legitimately changed the uptime of Exchange in a fundamental way. Email in 2010 was as mission critical as any piece of software has ever been and you just couldn't dethrone Exchange. Email was a problem that sysadmins needed to deal with, Microsoft showed up and so completely solved the problem there wasn't
really
a point in competing.
Exchange 2013 shipped GA at the end of 2012 and was one of the biggest disasters I'd seen up to that point. I was young. It needed a lot more memory, "Managed Availability" was the management plane that restarted services to keep stuff working that ended up being so aggressive that it caused a lot of outages. The Client Access architecture  broke HA designs, and coexistence with 2010 didn't actually work properly until CU1 in April 2013. So the mandated migration path was broken at launch.
Once the word got out, people
fled from it
. Until SP1 dropped 15 months later it was unusable software. Then Exchange 2016 was 2013 but fixed. Microsoft established the professional on-prem email server, trashed it, saved it
enough
to keep anyone else from picking up momentum and then finally killed it and moved to the cloud.
Microsoft is apparently doomed to repeat this cycle forever as some sort of hellish Faustian bargain with the devil in return for their success.
GitHub enters the cycle
Here's the problem with Microsoft having good years and bad years. We all collectively decided that we would put GitHub into every hot path we could.
We all decided that GitOps, or repository-based operations for everything was the way forward. When GitHub was so good for so long, this risk seemed reasonable. It was unlikely that
your application
would have better uptime than the legendary GitHub. Repo as the source of truth became Actions as the deploy system, then GitHub OIDC as the source of truth for identity for those actions and then finally GitHub outages became production freezes. A GitHub security issue becomes a full supply chain incident.
GitHub is my compliance deployment check, it's my security scanner, it's my source of truth for whether a commit is verified or not, it's my CI/CD system, it's my container registry. My dependencies that we are scanning
come from GitHub.
It slices, it dices, when it goes down once a week I might as well go home.
With the increased load on GitHub of LLMs and Microsoft's mismanagement, the folly of that approach became painfully clear.
The end result is everyone huddling together and asking whether we should be ripping out GitHub and if so, where do you go? Every conference dinner, it comes up. Somebody leans in and lowers their voice, the way people do when the subject is either a coup or a rash. "We're looking at Forgejo," they say. Someone else mentions they "evaluated Forgejo," in the tone most people reserve for a second divorce. A newcomer asks what's wrong with GitLab, everyone immediately pushes back from the table in anticipation of an argument. It feels like plotting against a Roman emperor: whispering at tables in bars that maybe it's time to stab the venerable GitHub in the back except the conspirators still can't agree on a successor.
Part of the problem with leaving is that the follow-up questions don't have answers yet. What do git operations look like in this new world? What "velocity" is someone expected to maintain? Are we still reading pull requests?
Are we still reading pull requests?
For a long time, when working on a sizable new feature, your normal velocity was roughly one to two PRs a day. These would be normal sized, nothing overwhelming. There was a liturgy to it where you open the PR, write a description nobody would read but whose existence proved you were serious, request review from the one teammate who actually reads things, and somewhere a manager squinted at a dashboard and felt informed.
Pull requests became a unit of trust. I'm writing something that you know I wrote and understand. You take the time to review it with the assumption of positive intent on my part.
With LLMs, there's sort of no upper threshold on how many pull requests you can issue in day and how big they might be. On top of that, it's not clear what the "rules" are for pull requests anymore. Do you review a pull request that a person didn't write? Does another LLM review it? A lot of the old designs aren't really holding up under the weight of this shift.
It gets even messier when I consider how many people I've been speaking to are trying to put in "automated LLM issue remediation" where the LLM monitors the health of the application, then issues a pull request and/or merges in the change to resolve problems in the middle of the night. I've seen three of these get demoed for me and they all follow roughly the same design. Concerns around whether LLMs should be trusted for incident response (I have no idea, all the models change every month) aside, this also introduces
yet another
critical dependency on GitHub.
You need a system with a hard record of what happened, so git becomes the natural choice. But now
nothing
in the forge can break in order for this system to work. You don't want to give the LLM an SSH key into your backup secret bastion box for extra special emergencies. However the LLM doesn't know what to do if you get stuck "waiting for a worker" to run your test suite for an hour and a half.
So if everyone is going to be generating a lot more code, potentially untrusted code and finding more issues, does it still make sense to have this centralized workflow built around the idea that we're human gating the release? The AI companies have rolled out their own forge designs for dealing with this flood which, unsurprisingly, consume a lot more tokens and then kick some of the reviews up to human review. But if the LLM
writes
the code and then also
merges the fix to the code at 3 AM
how would I "review" it?  At a certain point this has nothing to do with me.
Where do we go from here
Now unlike Exchange there ARE a lot of competitive forges. The problem is that right now they all have exactly the same problem as GitHub. You can self-host, sure, but combine the LLM code flood with the sheer rate of security issues that we're all drowning under and that's a platform no team will want to run. All downtime is punishing, and the migration itself is a nightmare that promises a multi-quarter project whose real deliverable is finding out which of your colleagues can endure the most suffering.
As someone who has self-hosted GitLab at a medium sized company of around 3000, I'd rather get a tooth ripped out of head unmediated than do it again with more volume.
First like "what is a forge" when you break it down and what would we need it to become in order to work in this new world.
Git truth
objects + refs — the actual history
vendor's bespoke fleet
you
— a bucket you own
Coordination
PRs, issues, review state
vendor DB
rentable, swappable
CI/CD execution
compute
vendor runners
any runner fleet
Identity & authz
keys, tokens, the OIDC root
vendor
your keys, federated
The UI
views
vendor
whoever's view you like this quarter
The obvious answer is you break the forge apart. Not "rip it out" because that assumes the basic design is going to work, which we can all see isn't true anymore.
The vendor needs to be demoted from landlord to view-supplier. In their good phase, you enjoy the conveniences. In their bad phase, you point a different view at the same ledger and bucket.
Now I know what you are going to say. "Why would anyone agree to make this? Doesn't it reduce their hold over customers?" Yes
but
in the end I think hosting the entire forge is too much risk in 2026 onward.
Nobody
rsyncs tarballs from their laptops to their production servers anymore like when I started (which to younger readers I swear was normal). We're all relying on these features more and more and with that comes higher and higher expectations for uptime and availability.
Decentralizing these operations makes sense from a customer risk perspective, but I would also argue it makes a lot of sense from the forges perspective. If you can make an amazing UI layer and an amazing coordination layer and gate layer, you still get to capture most of the revenue, it's just not your fault when the git operations fail because of an S3 problem. You can still host and charge for workers for CI/CD, which the vast majority of customers will use, but then you also don't need to attempt to scale to
infinite on demand capacity
for them. And you can still pitch them your LLM products which seems to be all anyone cares about right now anyway.
Historically waiting for Microsoft to get better is a waste of time. Sure they'll get better for a year. They'll make it a high priority and really focus on it. Then as soon as they've beat off the competition the problems will come back, which will cause more reorgs inside of GitHub which will trigger more problems. The engineering-centric Microsoft is dead, this is the venture-capital style Microsoft where the only thing that matters is the next quarter. Like Google and Boeing, their best days are behind them.
Now is the moment to rethink the design. The result serves everyone. GitHub and other forges keep the parts they do well and offload the parts they don't care about. The forge gets promoted from "developer convenience tool" to what it already is in practice: load-bearing infrastructure, as important as any service you run.
