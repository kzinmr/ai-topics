---
title: "How Harvey Uses Harvey: 2026 Edition"
source: "Harvey Blog"
url: "https://www.harvey.ai/blog/how-harvey-uses-harvey-2026"
scraped: "2026-12-15T06:00:31.413217+00:00"
lastmod: "2026-12-14T15:30:00.000Z"
type: "sitemap"
---

# How Harvey Uses Harvey: 2026 Edition

**Source**: [https://www.harvey.ai/blog/how-harvey-uses-harvey-2026](https://www.harvey.ai/blog/how-harvey-uses-harvey-2026)

Welcome to the third annual edition of How Harvey Uses Harvey. If you’re new here, you can read the
2024 edition
and the
2025 edition
to see how our thinking and usage has evolved. A lot has changed (again), and it felt like a good time to share where we are.
Harvey remains incredibly useful for the things we’ve talked about before: getting the lay of the land on novel legal issues, assisting on drafting, and organizing large amounts of unstructured data in Vault. Those capabilities haven’t gone away; they’re table stakes for us now and we’ve built material improvements to them in the last year. But the big story of 2026 is something else entirely:
This was the year that Agents hit the big time for us.
Agentic AI has come into its own, and it has fundamentally changed how our legal team operates. Before I dive into the specifics, let me zoom out a bit.
What We Mean by Agentic AI
In the early days of AI, I could ask Harvey, “Tell me about data localization law and data sovereignty laws in Indonesia” and it could prepare a really great response. Useful? Absolutely. But it was still fundamentally a question-and-answer interaction.
Now, because Harvey includes agentic models, I can ask Harvey something like: “Prepare me a report that analyzes each region in which we operate, what the data localization and data sovereignty rules are for each, and analyze that in the context of our established frameworks for data localization and data sovereignty, and flag any issues that we need to review.”
Harvey can figure out the task, ask follow-up questions as necessary (including asking me if I want it to access any of our over 1,000 data sources as part of its response), and generate the work product my team needs to do our job. This is the power of agentic AI and it’s a game changer.
The difference is the gap between “answer my question” and “do this project for me.” An agent doesn’t just respond. It reasons about what needs to happen, decides what information it needs, asks for clarification, pulls from multiple sources, and delivers a complete piece of work product. It’s the difference between a knowledge engine and, well. . . an agent working on my behalf.
Our Phased Journey
When I think about the journey my team has been on in re-inventing ourselves as an AI-first legal department, it breaks down into three phases:
Phase One: Adoption and Trust.
The initial stage is fairly straightforward: make AI tools available to the team. AI requires users to re-evaluate how they interface with technology, and you need to give folks some time just to figure out the basics. What is it good for? What isn’t it good for? The key is to start getting team members to appreciate where AI can make them more efficient.
Phase Two: Efficiency.
It's been important to our journey to let our folks start by using AI as they see fit. Everyone has their own way of doing things, and everyone needs to figure out which parts of their process can be replaced or augmented by AI. In this phase, everyone is getting more efficient by using AI, but there is definitely some inconsistency between different people and different teams. It’s a perfectly good place to be (the AI tide is rising overall and delivering efficiency gains), but there is still room to improve.
Phase Three: Capacity.
In Phase Two, everyone (more or less) is using AI, but in their own way. In Phase Three, we are now relying on our Legal Operations team to help coordinate usage. They meet with all team members, figure out how each person and team is using AI, then coordinate the creation of “a golden set of agents” (that is, agents that reflect multiple lawyers’ input on how best to get something done) and new processes that they roll out at the team level. In this phase, agents now reflect our collective thinking on the best way to get something done. This is where things get really interesting.
My team is on the cusp of fully transitioning from Phase Two to Phase Three. Similar to how our customers have access to Harvey’s team of 250+
legal engineers
who help them progressively move along that curve, we are now hiring our own legal engineers who will embed in our department to help us more deeply integrate AI into our work.
Here’s what that shift looks like in practice. Earlier, when we had a task, we thought about the ten steps we performed to complete it, asked ourselves how AI could make us more efficient at any of those steps, and lightly reorganized our work process accordingly. That was Phase Two thinking. Now, we ask ourselves: “
How can we reimagine the entire process now that we have agentic AI at our disposal?
Let’s blow up the old ways of doing things and rebuild them from the ground up as AI-native processes.” That’s Phase Three.
Harvey Agents: Reimagining Legal Processes
So what does it actually look like when you blow up an old process and rebuild it as AI-native? Here are a few examples from our team.
The Patent Process
Patent programs run on invention disclosures, which can be time intensive to fill out — think 30 minutes of an engineer’s valuable time. To fix this,
Jocelyn
, Senior IP Counsel at Harvey, used Agent Builder to create an Invention Disclosure Agent that takes as quickly as five minutes to run. The agent runs from a Shared Space called the Inventions Hub, enabling close collaboration between Legal and the business:
The agent prompts the user to upload any documents relevant to the invention, or to complete a light Q and A:
The agent quickly generates an invention disclosure for Legal review from the information provided:
The completed invention disclosure lives in a Vault within the Shared Space.
From idea to review-ready invention disclosure, in as little as five minutes
.
Rebuilding Procurement Review
Vendor contract review used to be manual: pull the request out of our procurement system, then work through each document against our playbook one at a time, redlining as you go. On a complex deal, that means an MSA, a DPA, an order form, and whatever supplemental terms are hyperlinked into them. Most of that time went to reading and cross-referencing, not judgment.
Jason
, who manages, among other things, the procurement function on our team, rebuilt the process as a Procurement Legal
Agent
. Give the agent a request number and it pulls the request details and contract documents from a Harvey
Vault
, extracts the facts that drive the review (such as the scope of data processing), and routes low-risk requests to a fast track. Here's the agent partway through a review Jason kicked off, redlining all three documents at once:
The review runs in layers: a universal playbook on every request, the playbook for the procurement category, and overlays such as DPA only when the facts call for them. The agent retrieves the vendor's hyperlinked supplemental terms on its own, and one set of drafting rules keeps redlines, memos, and escalations consistent regardless of who runs the review. One pass produces tracked-changes redlines for each document and a risk memo that covers only material issues:
On a complex, multi-document deal, a first pass that used to take two to four hours now typically arrives in under 20 minutes, with follow-up cycles in under 10.
The hours our team used to spend working through the paper now go to the calls only we can make: where to hold, where to bend, and when the risk isn't worth the deal. We get to the decision faster; the decision itself is still ours.
Anyone on the team can run the agent on a request whenever they need a standalone review. It also powers our end-to-end procurement review in Contract Intelligence, where that same first pass now starts on its own.
Contract Intelligence: Built for Agents, Not Workarounds
Perhaps the most incredible example of reimagining a legal process in an AI-native way is our new
Contract Intelligence
product. It’s no surprise that our legal team was one of a handful of design partners for our product team in building it. About 60% of the lawyers on the Harvey Legal team are commercial attorneys who support our go-to-market teams. Commercial contracting is the lifeblood of our business. We live this stuff every day.
Contract Intelligence addresses common in-house problems: requests coming in through fragmented channels, playbooks in static documents that go out of date, manual review leading to inconsistent outcomes, and useful information getting lost in executed agreements. It’s built around three core capabilities:
Context
. When our team receives an inbound request from one of our sales reps, that request is intercepted by Harvey. Harvey will assess the request and determine if it has enough context (did the sales rep provide us with details on the opportunity size, deadlines, etc). If not, Harvey will proactively reach out to the sales rep to get more information.
First Pass Review
. Once Harvey is satisfied it has the appropriate context, it will take the request and run it through our playbooks and vault of “acceptable contracts” in order to generate a first pass. It flags areas that need attention from our lawyers and generates initial redlines along with comments that explain our position. At this point, it is ready to be assigned to someone on our legal team. But instead of having to start from scratch, the assigned team member gets a great first pass from Harvey. In our experience, the first pass review is usually the part that takes the most lawyer-time to complete; by having Harvey do it for us,
we save about 60%-80% of the overall process
. In other words, if it normally takes five lawyer hours to get a contract over the goal line, and with Contract Intelligence, we are seeing reviews take one to two hours instead.
Portfolio Visibility
. It shows trends across agreements, including shifting negotiated positions, possible outlier provisions, and upcoming obligations.
How We Use Contract Intelligence Today
Getting requests in.
Customer contracts (for everything but our Enterprise deals) land in a defined Harvey Vault that our Contracts Intelligence Agents have access to, and each contract becomes a request.
Status tracking.
Each contract has a phase and a status, from intake through execution. Our reviewers can see where all of their contracts stand without digging through email to find out.
First pass review.
Assignment rules route every request to the right agent and reviewer automatically, as soon as the request comes in. For Mid-Market deals, which usually arrive as a short list of the customer's requested changes, Harvey runs a Commercial Legal Agent that reviews those requests against our playbooks and minimum terms.
For these deals, we capture agreed terms in an Order Form addendum rather than editing the Order Form itself, so the agent drafts the addendum along with a reply to the sales rep explaining our position on each request. If it spots an issue the sales rep didn't raise, it flags it for our reviewer
.
The lawyer still makes the call.
Nothing goes back to a sales rep until a lawyer has reviewed and edited it. To dig deeper, a reviewer can open Harvey in a side panel with the deal documents already loaded, then ask about terms or draft alternative language without leaving the contract.
And this is just the beginning of our journey using Contract Intelligence. Right now, we have all our SMB and Mid-Market deals running through Contract Intelligence. Our Procurement team is migrating to Contract Intelligence as this blog “goes to press,” and by the beginning of the year, we are moving our entire Commercial Legal team onto Contract Intelligence. When combined with our new
Intake
offering, Contract Intelligence is a great start to our goal to reimagine every single day-to-day legal process within our team.
Model Routing: We Don’t Think About it (and That’s the Point)
Our lawyers generally do not want to have to think about which models are being called when Harvey is providing them a response or generating work product. We don’t want to tell Harvey to use Gemini 3.5 Pro for tasks like reformatting a complex document but to use Opus 5 or ChatGPT 5.6 Sol on some deep agentic task. We want Harvey to
just work
and to provide great answers and quality output.
Harvey utilizes a complex harness optimized for legal work that makes decisions on which models to use for different kinds of tasks. If the task is to format an email, a lighter, faster model will absolutely suffice. For mission-critical complex tasks, Harvey routes to the latest frontier models. In building and updating Harvey, this is something our Product, Engineering, and Applied Legal Research teams spend a lot of time figuring out and optimizing. When our Legal team queries Harvey, we appreciate that Harvey is routing different parts of our queries to the appropriate models.
Harvey recently announced
Harvey Tenet
, our first “post-trained” model optimized for certain kinds of legal work. Because Harvey developed this model specifically for certain legal use cases, once live, we can route those kinds of queries to Harvey Tenet knowing that it will deliver high quality output.
For most customers in most cases, Harvey’s auto-route will ensure that the right tasks are being performed by the right models. Fable 5 is a great model; but it isn’t necessarily the right model for every use case, and it may not be needed for routine tasks. And for those times that our lawyers do want to ensure that a specific model is used to provision results, Harvey offers its
model selector
feature that enables the user to have granular control over the models being used.
There’s one more advantage to this approach that I think gets underappreciated. Because Harvey works with all the key frontier model providers, we are always putting the top-generation models into the mix. Consider the alternative: if you buy directly from a single model provider, you have access to that provider’s models, and only that provider's models. That might feel like a perfectly sound decision on the day you sign the contract, when the canonical wisdom is that their flagship model is the overall best available. But this field does not stand still. The model that tops the leaderboards today can be leapfrogged next week by a release from a competing lab, and if history is any guide, it will be. The frontier keeps moving, and it rarely moves in a straight line from a single provider.
To be clear, this isn’t a knock on any of the labs. They are all doing remarkable work, and that is precisely the point: the state of the art is a moving target that no single provider owns for long. Because Harvey sits across all of them, each new generation of models gets evaluated against legal-specific benchmarks and, when it earns its place, folded into Harvey’s routing. Our team doesn’t have to renegotiate a contract, migrate a deployment, or re-platform to benefit from the latest leap forward; the better model simply shows up in our results.
With Harvey, we avoid model FOMO
.
More AI, More Legal Work
One question I’m frequently asked relates to staffing and whether our increased use of AI at Harvey has led to leaner staffing. For us, to date, the answer is no. But the honest answer has two parts: one that is specific to Harvey’s situation, and one that applies to every legal team. The second part starts with something economists call Jevons Paradox.
The basic idea is that cheaper legal work means more legal work. Legal demand is heavily latent and price-elastic in ways people underestimate. There’s an enormous amount of legal work that currently doesn’t happen because it’s too inefficient. When the efficiency in producing a unit of legal work improves, that latent demand activates. That’s the paradox: efficiency gains in a resource’s use expand total consumption of it.
What we’re seeing is a shift in how work gets done, not headcount cuts attributable to AI: fewer legal-hours on first drafts and document review, more tokens, and human time reallocating up the stack to judgment, strategy, and client work.
For Harvey specifically, those economics land in a particular way. We are a business that has been doubling roughly every six months, and every new customer, product, and market brings legal work with it. So rising output per lawyer hasn’t meant a smaller team; it has meant a bigger one, because the volume of work worth doing has grown even faster than each lawyer’s expanding capacity. The token share of each unit of legal work is going up (that part is real and we see it in usage), but for us the number of units has gone up faster still.
I want to be careful not to over-generalize from our situation, though. Not every legal department sits inside a company doubling every six months, and the same increase in output per lawyer creates different opportunities in different organizations. For some teams, it means absorbing growing demand without growing the budget. For others, it means bringing work in-house that used to go to outside counsel, or finally reaching the strategic projects that never made it to the top of the pile. And for some, it will translate into genuine headcount efficiency. All of those are real returns on the same underlying gain. Which one an organization harvests is a business decision, not something the technology dictates.
Looking Ahead
If my 2024 post was about “We actually use this thing and it works,” and my 2025 post was about “We’ve built it into our workflows,” then the 2026 story is: “
We’ve stopped thinking about AI as a tool we use and started thinking about it simply as the way that work gets done
.”
The processes we’ve rebuilt as AI-native aren’t just faster versions of what came before. They’re different in kind. And we’re still early. Every month, our team finds new places where agentic AI can transform how we work— not by replacing lawyers, but by making each of us dramatically more capable. Beside Contract Intelligence, Harvey will be introducing new offerings that build functionality on top of the existing platform. Look for
Intake
,
Horizon Scanning
, and our
Fact Graph
for litigation coming soon, with lots other ideas in the works as well.
We’ll keep sharing what we learn. And I’m confident that what is coming up in the next year is going to be equally impactful (if not more so).
