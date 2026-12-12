---
title: "Accelerating Protection Against Post-quantum Attacks"
source: "ElevenLabs Blog"
url: "https://elevenlabs.io/blog/post-quantum"
scraped: "2026-12-12T06:00:41.895151+00:00"
lastmod: "2026-12-11T15:12:56.647Z"
type: "sitemap"
---

# Accelerating Protection Against Post-quantum Attacks

**Source**: [https://elevenlabs.io/blog/post-quantum](https://elevenlabs.io/blog/post-quantum)

Blog
Company
Accelerating protection against post-quantum attacks
Written by
Marco
Mancini
Published
Dec 11, 2026
Listen
Listen to this article
0:00
0:00
0:00
1.0x
On this page
Introduction
Why we're migrating now
How ElevenLabs is protecting customer data from quantum attacks
Where we are today
What comes next
What you need to do
Hybrid post-quantum key exchange now protects the connections to ElevenAPI, ElevenCreative, and the ElevenAgents phone lines that carry customers' voice data from attackers who plan to decrypt it with quantum computers later, and ElevenLabs is extending that protection to other areas next.
One day, a sufficiently powerful quantum computer may be able to crack the math that keeps most of today's internet private. We're not waiting for that day to get ready.
ElevenLabs has already added post-quantum protection to its connections, keeps a running inventory of its cryptography, and encrypts stored data with a standard quantum computers are not expected to break.
Why we're migrating now
On  December 2, 2026, the US National Security Agency (NSA)
advised operators
of national security systems to accelerate their move to post-quantum cryptography (PQC). The UK's National Cyber Security Centre (NCSC)
backed the advisory
the same day, with a target of completing the highest-priority migration work by January 1, 2031.
The White House, the NSA, and the Cybersecurity and Infrastructure Security Agency (CISA)
said jointly
that there is no immediate, widespread threat to the cryptography in use today. But the direction is clear, and the standards are ready.
NIST finalized
its first post-quantum algorithms in 2024, and several major technology companies have
jointly backed
adopting them as soon as possible.
On  December 5, Anthropic and OpenAI
said
their researchers had found weaknesses in some of the cryptography used to secure the internet today. They said NIST's post-quantum standards are not affected, and that both companies will move their own systems to post-quantum cryptography by the first half of 2027.
The main risk is "harvest now, decrypt later," where attackers can record encrypted traffic today and decrypt it once quantum computers are capable enough to do so. For ElevenLabs users, material like voice recordings, cloned voices, and call transcripts can stay sensitive for years, so we're adding additional protections to them all now. Data at rest in ElevenLabs systems is already encrypted with
AES-256
, which quantum computers don't meaningfully threaten.
How ElevenLabs is protecting customer data from quantum attacks
Protected connections to ElevenLabs.
Our API, web app, data residency deployments, and WebSocket connections that carry real-time agent conversations use Transport Layer Security (TLS)  1.3 with hybrid post-quantum key exchange. Each connection combines a proven classical algorithm with a new post-quantum one, so any attacker would have to break both. Independent
Qualys SSL Labs scans
gives our approach an A grade.
Protected phone calls.
SIP trunks that use TLS get the same protection, and that extends to the encrypted call audio.
Protected our internal network.
Our private network already uses hybrid post-quantum handshakes, and we're accelerating the migration of internal  engineer access to servers.
Checked our providers.
With
Zero Retention Mode
, all of our core subprocessors support post-quantum key exchange.
Mapped our cryptography.
We keep a full, recurring inventory of where we use cryptography, so nothing is missed as new services launch.
Where we are today
Status as of 11 December 2026.
Area
Status
Detail
API, web app and WebSocket
Live
Hybrid post-quantum key exchange across our API, web app and data residency deployments
Phone calls (SIP)
Live
Hybrid post-quantum key exchange on SIP over TLS, covering call audio
Private network
Live
Hybrid post-quantum handshakes confirmed
Provider connections
Live
With Zero Retention Mode, all core subprocessors support post-quantum key exchange
Cryptographic inventory
Live
Full inventory, refreshed on a recurring schedule
Application code
Live
Our cryptography module across our backend is migrated to use PQC.
Engineer access
In progress
Target: February 1, 2027, moving to post-quantum key exchange where feasible to reduce risk
WebRTC voice sessions
Planned
Classical today; WebSocket and SIP over TLS sessions are post-quantum now
What comes next
Post-quantum migration is not a single switch we flip. But governments have set the pace, and we intend to be well ahead of it. Over the coming months, we will:
Move engineer access to post-quantum key exchange where feasible, during Q1.
Bring post-quantum protection to WebRTC voice sessions as support for it matures. Until then, agent conversations over WebSocket or SIP over TLS are already protected.
Retire TLS 1.2 where we can, with notice for any customer whose integration depends on it.
Adopt post-quantum signatures as our cloud, hardware, and identity providers support them.
Keep hybrid post-quantum protection the default for every future endpoint and deployment.
What you need to do
In most cases, you won’t need to do anything. Current browsers and runtimes, including Chrome and Edge 131+, Firefox 132+, Safari 26+, Go 1.24+, and OpenSSL 3.5+, use hybrid key exchange automatically, and older clients keep working. For phone integrations, use SIP over TLS with media encryption set to Required.
Technical teams can confirm it with OpenSSL 3.5 or later:
openssl s_client -connect api.elevenlabs.io:443 -groups X25519MLKEM768
The output shows Negotiated TLS1.3 group: X25519MLKEM768 when the connection is post-quantum protected.
If you're assessing your vendors' post-quantum readiness, our
Trust Center
has all of our security documentation. You can also reach out to your account team at any time for our answers to post-quantum questionnaire questions.
Written by
Marco Mancini
Security & Safety, ElevenLabs
View profile
Marco leads the Security & AI Safety teams at ElevenLabs, working on the AI Safety, Security Engineering, Compliance and Detection and Response of the company's Corporate, Production and AI systems as they scale. Before ElevenLabs, he worked for more than a decade in CyberSecurity roles at fintechs and regulated entities like Thought Machine and Fidelity International.
