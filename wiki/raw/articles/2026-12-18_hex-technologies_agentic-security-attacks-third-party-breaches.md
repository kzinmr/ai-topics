---
title: "Agentic Security Attacks & Third-Party Breaches"
source: "Hex Technologies Blog"
url: "https://hex.tech/blog/agentic-security-attacks-third-party-breaches/"
scraped: "2026-12-18T06:00:06.331654+00:00"
lastmod: "2026-12-17"
type: "sitemap"
---

# Agentic Security Attacks & Third-Party Breaches

**Source**: [https://hex.tech/blog/agentic-security-attacks-third-party-breaches/](https://hex.tech/blog/agentic-security-attacks-third-party-breaches/)

Skip to main content
📈
A new era for Hex and data:
Announcing Hex 4.0 and a $100m fundraise building toward the agent-native future for analytics.
Blog
Agentic security attacks & third-party breaches
Attackers are using agentic security testing tools to automate the discovery and exploitation of vulnerabilities across SaaS providers. Here's what Hex has observed, and the protections we have in place to keep your data safe.
Cory Michal
Security
December 17, 2026
Share:
twitter
linkedin
In this article
Single Tenant High Security Deployment
Agentic Attack IoCs
Behavioral indicators (all waves)
Get started for free
The malicious use of agentic security testing tools is currently driving a wave of breaches across the SaaS industry. Attackers are using frameworks such as ARTEX, Strix, and Cairn to automate the discovery and exploitation of vulnerabilities in target organizations. These tools reduce the manual effort and expertise needed to carry out an attack, often doing the job a skilled team of hackers would do over weeks in just a few hours for a small fraction of the price.
This wave of breaches is prompting organizations to reconsider their assumptions about the security of the third-party services they depend on. These SaaS products run critical business workflows and hold sensitive data, credentials, and access to other systems. Their interconnected nature means a compromise at one provider can reach far beyond it, raising questions about how organizations assess vendor security and how much access they entrust to those vendors.
Here's what we've been seeing at Hex and the protections we have in place to keep your data safe as these threats evolve.
Attacks Experienced by Hex
Over the past several weeks, Hex has observed a steady increase in attacks associated with AI-driven hacking tools, with waves of activity occurring several times a day. Attackers use disposable and compromised email addresses to create Hex product trial accounts and workspaces, then probe multiple parts of the platform simultaneously. They test authentication flows, attempt to reach internal services through data connections, direct integrations toward infrastructure they control, and look for ways to access other customers' resources. During one two-day period, we recorded thousands of requests from dozens of IP addresses identified by threat intelligence as associated with AI-driven vulnerability exploitation.
The speed and persistence of this activity stand out. When we block accounts, workspaces, or IP addresses, similar attempts often return within hours from new accounts and infrastructure, with signature changes designed to evade detection. These campaigns test multiple approaches and adapt quickly based on the responses they receive. These AI-driven hacking tools reduce the cost and effort required to sustain an attack, making persistent attacks practical against a broader range of organizations.
Hex's Response
AI-driven attackers move quickly and adapt as they learn. Responding effectively requires us to understand their methods, strengthen the boundaries they're testing, and contain malicious activity before it can progress. We're using what we observe to guide defensive testing, improve detection, and prioritize engineering work across Hex. Here are the key areas where we've focused our recent efforts:
Adversarial testing with AI offensive tools:
We run the same offensive tools against Hex that attackers do, to understand how they operate and identify where our defenses need to improve. Findings inform both platform protections and detections based on attacker behavior, helping us recognize campaigns even when attacker accounts and infrastructure change.
Infrastructure and container hardening:
Customer code runs inside isolated lightweight virtual machines, creating strong boundaries between customer workspaces that contain the impact of a compromise. To strengthen these protections, we've located, reported, and patched newly discovered 0-day vulnerabilities in targeted components and added controls to block known AI scanning tools before they reach the platform.
24/7 detection and response:
Our detection and response team monitors activity around the clock, connecting signals across accounts and workspaces to identify coordinated campaigns.
Rapid containment:
When we suspect malicious activity on a Hex user account, we investigate immediately. If we confirm the activity is malicious, we disable the workspace, terminate the account, and block the associated infrastructure across our global network within minutes. Fast removal of malicious Hex tenants limits the time attackers have to explore and exploit potential weaknesses.
Agentic defensive systems:
Our own AI agents continuously analyze logs and alerts for behaviors and tooling associated with these campaigns, helping us hunt for threats across accounts, workspaces, and infrastructure. We use those findings to investigate potential attack paths and develop and refine detections. This ongoing exchange between threat hunting, investigation, and detection development helps our defenses adapt as attackers change their methods.
Finding and reporting vulnerabilities:
As part of
Project Glasswing
, we use advanced AI models to identify 0-day vulnerabilities in the software we depend on. We share our findings directly with affected vendors to support investigation and remediation, helping strengthen the systems that Hex and other organizations rely on.
Hex's Security Program
These efforts build on Hex's established security program. Hex maintains a SOC 2 Type II attestation covering Security, Confidentiality, and Availability, undergoes independent application and network penetration testing regularly, and operates a bug bounty program for ongoing testing by security researchers. Customers can request access to our audit reports and penetration testing results through the
Hex Trust Center
. Our assessment and testing commitments are detailed in our
Security Addendum
.
We also give customers direct control over their security and privacy through features such as
single sign-on (SSO)
,
audit log streaming to SIEM platforms
,
bring your own key (BYOK) for AI providers
, and
custom data retention policies
. These controls help customers align Hex with their own security and compliance requirements.
Customers can request access to our audit reports and penetration testing results through the
Hex Trust Center
. Our assessment and testing commitments are detailed in our
Security Addendum
.
Our controls include encryption at rest and in transit, least-privilege access, multi-factor authentication for production access, and logging of customer data access. We also scan code and dependencies for vulnerabilities and require review before production changes are deployed. These controls provide a foundation for the ongoing testing and improvements described above. Our
security overview
and Trust Center provide further detail to help customers evaluate the protections relevant to their use of Hex.
Single Tenant High Security Deployment
For organizations with the highest security requirements, Hex Single Tenant provides a dedicated deployment with the convenience of a managed service. Hex runs in a single-tenant virtual private cloud (VPC), with resources dedicated to your organization and options for private connectivity to your existing infrastructure. Deployments are available in supported AWS regions to accommodate geographic hosting requirements.
Deployment options
·
Security overview
This dedicated environment adds an infrastructure boundary between your deployment and other customers. Private connectivity can reduce the need to expose data services to the public internet, helping limit access to sensitive systems. Together, these capabilities support a more contained deployment with clearer boundaries around where Hex runs, what it can reach, and how far a compromise could spread.
Single Tenant remains a Hex-managed service, supported by ongoing application security, access controls, patching, monitoring, and incident response. Its protections also depend on the services you connect and the permissions you grant. We work with customers to review the deployment architecture, access arrangements, and applicable
subprocessors
, so they can evaluate those boundaries against their security requirements.
Agentic Attack IoCs
Sharing evidence helps security teams turn observations into action. The indicators of compromise (IoCs) accompanying this post are intended to help other organizations investigate similar activity, hunt for threats, and strengthen their detections.
Everything below was observed against Hex's internet-facing surface between November 22 and December 12, 2026. None of it is unique to Hex: the tooling is open source, and the same operators and infrastructure are hitting other SaaS companies. A CSV of every indicator is attached at the end of this section.
How to use this list
Addresses are the weakest indicators.
Every wave after November 29 ran through rotating infrastructure: a several-hundred-exit proxy spray, VPN exits rotated per request, a residential pool of more than 2,000 addresses, a 75-address leased-transit pool, and finally about a thousand residential addresses in a single night. Address blocks bought us minutes. Use the addresses for retrospective hunting and short-lived blocks.
The durable indicators are behavioral:
TLS fingerprints, literal user agents, the tools' own marker strings, and the relay and collector services they depend on. Those survived every address rotation.
Shared infrastructure is flagged, not recommended for blocking.
Cloud front-end egress, enterprise proxy egress, VPN and Tor exits, carrier-grade NAT and consumer lines are marked context-only or monitor.
Confidence and action are our own:
block (hostile activity from a non-shared address), monitor (shared or recycled address; time-bound any block), detect (material for a behavioral rule), context-only (never block on its own).
All times are UTC.
Campaign summary
Behavioral indicators (all waves)
TLS fingerprints (JA4)
A Python or tool JA4 paired with a Chrome user agent on a sign-up, login or GraphQL endpoint was the single best edge signal across waves D and E.
User agents
Request markers
Techniques worth a detection, stated generically
Full GraphQL schema introspection followed within minutes by a sorted replay of every operation in the schema, each once, about 0.75 seconds apart, with no referer and no session.
JavaScript bundle harvest (hundreds of bundles in a few minutes from a tool user agent) followed by replay of the persisted operations found in them.
Anonymous object-storage requests from one source across many bucket names for credential-shaped object keys.
Scripted sign-ups from Python TLS clients (16-20 per address) whose email callbacks never complete; bulk device-code requests that are never approved.
Server-side fetch features (webhook, OAuth token exchange, integration URLs, package fetch) pointed at a public redirector (
httpbin.dev/redirect-to
) or an operator tunnel, with the response body or error text read back.
From inside compute sandboxes: port scans of in-cluster load balancers and brute-forcing of internal APIs.
Collector, relay and tunnel services
webhook.site
,
httpbin.dev/redirect-to
,
cors.lol
(public and self-hosted),
api.allorigins.win
,
*.pinggy.link
and
*.a.pinggy.io
,
tunnelmole.net
,
*.ngrok-free.dev
,
*.app.lhr.life
(
localhost.run
shared namespace),
*.oast.pro
(interactsh),
rbndr.us
,
sslip.io
, Google-hosted Chrome on Google Cloud egress, Mullvad and Tor exits. The address embedded in a pinggy or tunnelmole hostname tracked whichever proxy pool the operator was using that day.
Disposable sign-up mail domains used for throwaway tenants
simplelogin.com
,
dkimvalidator.com
,
upload.pipedream.net
,
zapiermail.com
,
kill-the-newsletter.com
,
cloudmailin.net
,
robot.zapier.com
,
telegramemailbot.com
,
forward.mailtrap.info
; also
abv.bg
and
mailfence.com
, which have many legitimate users. Treat these as sign-up risk signals, not blocks.
Network indicators
The full lists with per-address context are in the
attached CSV.
B. VPN-exit reconnaissance (Dec 1)
45.128.38.239
(Mullvad; the operator's browser),
2a0d:5600:144:30::d001
,
2607:9000:d00:5::d001
,
2a0d:5600:6:106::d001
,
2a0d:5600:24:2b7::d001
,
2001:ac8:9a:75::2d
,
2a02:6ea0:cc1f:1::b61d
,
2a02:6ea0:c61f::b63d
. Shared VPN exits: time-bound any block.
C. Tenant-isolation testing (Dec 1-5)
146.70.144.47
,
42.113.103.27
,
208.167.248.229
(Vultr; a parallel scanning kit that recurs through Dec 10),
118.70.84.76
,
156.217.163.85
,
156.217.192.105
,
34.71.172.41
,
178.171.60.4
(AS213541),
31.105.81.60
,
195.252.220.236
,
67.55.218.236
,
72.71.220.109
,
36.73.32.123
, nine further addresses blocked Dec 3, four residential and mobile addresses from Dec 4, and
2405:3800:813:4cb4::/64
.
130.94.10.238
is a Tor exit (context only).
D. Throwaway-tenant workbench (Dec 2-12)
E. ARTEX residential cluster (Dec 9-10)
103.5.135.75
and
2409:40f4:1028:b01f:ac72:6f23:5544:f3d9
(the one source in this wave that completed a sign-up),
154.27.136.61
(first
Mozilla/5.0 (ARTEX)
sighting),
181.119.70.30
,
187.62.184.149
,
201.77.106.178
, and 35 further addresses in the CSV. The remaining roughly one thousand sightings are residential lines that rotated within the hour; we are not publishing them because a list like that is only useful as a block list, and blocking it would hurt real users.
F. Attempted stolen-token use (Dec 4)
104.219.236.243
(DataWagon LLC, AS27176) attempted to use tokens exposed in the Pipedream breach; use of the stolen tokens was blocked.
104.219.236.100
in the same /24 scanned for
/.git/config
and fuzzed object storage in October.
Autonomous systems seen
Machine-readable indicators
The CSV below carries every indicator above with type, campaign, first and last seen (UTC), confidence, recommended action and a short context.
Download CSV here
Share:
twitter
linkedin
This is something we think a lot about at Hex, where we're creating a platform that makes it easy to build and share interactive data products which can help teams be more impactful.
If this is is interesting, click below to get started, or to check out opportunities to join our team.
✨
Get started for free
👩‍💻
Open roles
Made with
🍩
☕
🥟
🍺
🍰
🔮
🔒
🥖
🍷
🛌
💜
🥨
🛹
🍤
🧄
🍞
🥥
⛳
🤞
✨
🔊
🎧
🌊
🍀
🤠
🎷
on
🌎
.
Platform
AI and agents
Agentic notebooks
Conversational analytics
Context Studio
Data apps
Hex CLI
Business intelligence
Exploratory analysis
Embedded analytics
Integrations
Changelog
Resources
Pricing
Switching to Hex
Enterprise
Docs
Blog
Events
Templates
Compare
Trust Center
Status
Company
About
Careers
Customers
Solutions
Media kit
Newsroom
Connect
Request a demo
Technical support
Contact us
LinkedIn
X (Twitter)
YouTube
©
2026
Hex Technologies Inc.
Privacy policy
Terms & conditions
Modern slavery statement
You have opted out of data tracking
