---
title: "Evolving Pinecone: The AI Agent Sierra runs on"
url: "https://sierra.ai/blog/evolving-pinecone-the-ai-agent-sierra-runs-on"
fetched_at: 2026-12-04T10:00:18.298654+00:00
source: "Sierra Blog"
tags: [blog, raw]
---

# Evolving Pinecone: The AI Agent Sierra runs on

Source: https://sierra.ai/blog/evolving-pinecone-the-ai-agent-sierra-runs-on

This is part of a series on how we’re
AI-pilling our company
.
When we first wrote about
Pinecone
, we had just gone from carrying half-open laptops around the office to giving everyone at Sierra an agent that runs in the cloud. Eight months in, over 95% of Sierra employees use Pinecone every week. It has effectively become our company operating system.
However, adoption is just the first step. Here we share what has held up since building Pinecone, and what we are still figuring out.
One general agent all the way down
We started with separate agents for coding, data analysis, and support, then bet early on merging them into one agent for the whole company.
We did this for two key reasons:
Pinecone should learn from the work happening across the company
. Every improvement benefits the entire business, so everyone gets better, faster.
Real work ignores department lines.
Debugging a customer issue in Slack can require a warehouse query, a Salesforce lookup, a product spec, and a pull request in the same session. With one agent carrying context across the whole thread, there are no department handoffs, and anyone can follow a problem end to end.
Pinecone reviews code, acts as a personal chief of staff, and handles incident response. It even attends team meetings now and can make PRs on the spot (among other things) because it’s just one agent under the hood.
Make a single agent available everywhere
A big unlock came from decoupling Pinecone’s interface from its runtime. Employees interact with Pinecone in a variety of ways (Slack, mobile, Google Docs, pull requests, meetings), while sessions run in isolated
Agency
sandboxes and reach internal systems through our
MCP Gateway
.
Decoupling the runtime also lets us treat the whole company as an event stream instead of stopping at Slack mentions. Events like CI failures, PR reviews, and meeting transcripts pass through fast filters and small classifiers that drop noise early and wake the right session. When Pinecone opens a pull request, for example, its session automatically subscribes to events on that PR. It can retry a failed CI check, resolve a merge conflict, or address review feedback when it’s confident about the change.
The same architecture powers proactive agents we call Teammates. A Teammate on a project uses shared context to follow the team’s channels and calls. For instance, when someone makes a commitment on a sales call, the Teammate can track it and update the account wiki within the project’s permissions.
Chat sessions are an implementation detail
Most AI tools today put chat sessions and prompts, automations, and skills front and center, but we believe they are really just implementation details. Increasingly, people are using Pinecone for building shareable and collaborative products. So we built “Artifacts” into Pinecone that live on as a shared doc, a digital whiteboard, live apps, etc.
“Campsites” (we love a nature theme) surprised us the most. They’re interactive websites built with Pinecone that anyone at Sierra can share internally. In one month, 520 people across 23 departments shipped a Campsite. They’ve replaced our dashboarding and reporting tools, and this year we even ran Open Enrollment through one. Everyone got their own personalized page with every plan and price, what Sierra pays, and a button to submit. Zero interaction with an HRIS!
But letting anyone ship software in ten minutes invites broken permissions and rough edges, while a central review queue would kill the speed that makes it worthwhile. Instead, we bake guardrails into each artifact: Campsites respect each viewer’s permissions, use shared UI components, pull from reviewed metric definitions, and run security checks before writing data or sharing storage.
When a sales rep opens their command center or an employee picks a health plan, they aren’t thinking about a session. The products of the future will use chats, sessions, and agents underneath to directly serve the end user’s use case.
Permissions need to account for all context
Permissions for agents is one of the hardest problems we have hit, and we still don’t know its final shape. Some designs center on an RBAC filesystem, assuming shared folders solve access. Living with Pinecone showed us that files are only a sliver of what matters, because company context lives everywhere: Slack threads, calls, docs, pull requests, tickets, CRM records, and warehouse tables. Access control has to follow context wherever it lives.
We’ve found we need three layers working together:
Role-based capability access:
Roles gate broad capabilities, like keeping compensation tools in HR, but roles alone are too coarse when peers in the same job should only see their own deals or hiring loops.
Fine-grained resource and record scoping:
Fine-grained scoping narrows what an agent can read across both unstructured spaces (membership in specific channels, meetings, and docs) and structured systems (record permissions in CRMs and hiring tools, enforced down to row- and column-level filters in shared tables).
Audience checks on output:
Finally, read and write permissions alone do not stop cross-context leaks: before posting to Slack or updating a doc, an agent has to check whether everyone in that destination is allowed to see what it read, not just whether the requester can post there.
Today we stitch together these practical guardrails across 100+ integrations that each model shares differently. Personal sessions inherit your permissions, channel agents use scoped project identities that check membership before posting, and sensitive data stays in clean-room sessions that can’t be written out.
What else is still hard: Changing how people work
The rollout is still pretty manual:
The tools are nascent, so we sit with teams like sales and finance to learn how they work and turn one person’s experiment into something the whole team can use. We’ve also seen Skills and Campsites sprawl, and prototypes in Pinecone constantly blur with hardened features. So we regularly consolidate what worked into clean primitives while keeping reliability and costs in check.
Change takes trust
: People need to feel comfortable sharing rough experiments and trust that we’ll fix what breaks. What we’re finding is that being “AI-native” has less to do with when a company was founded than whether it wants to ride and steer that steep ramp.
The bottleneck has shifted:
Even with 95% adoption, we’ve barely scratched the surface. Pinecone has made it faster to go from an idea to a working prototype, but that’s shifted the bottlenecks elsewhere. As Sierra’s engineers began merging 4x as many pull requests, human blockers like code reviews now feel far more frustrating because everything else is so fast. Now we’re spending more time talking through what to build, with Pinecone to help prototype and flesh out ideas. This is where the real leverage is now.
Most of what we’ve built over the past eight months still runs human-shaped rituals like decks, tickets, status updates, and handoffs. It’s certainly made them faster. But now we’re rethinking what work could look like knowing what people and agents can do together. Some of the most interesting changes may come from the steps we can finally take out.
Up next in the series: Building for our go-to-market teams, Open Enrollment reimagined with Pinecone.
