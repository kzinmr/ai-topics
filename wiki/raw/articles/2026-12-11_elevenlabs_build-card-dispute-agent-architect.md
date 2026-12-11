---
title: "Build A Card-dispute Agent For Banks With Architect"
source: "ElevenLabs Blog"
url: "https://elevenlabs.io/blog/build-card-dispute-agent-architect"
scraped: "2026-12-11T06:00:54.334749+00:00"
lastmod: "2026-12-11T00:03:00.780Z"
type: "sitemap"
---

# Build A Card-dispute Agent For Banks With Architect

**Source**: [https://elevenlabs.io/blog/build-card-dispute-agent-architect](https://elevenlabs.io/blog/build-card-dispute-agent-architect)

Blog
Resources
ElevenAgents for financial services: build a card dispute agent with Architect
Written by
Gianpier
Verutti
Francesca
Peñaranda Roy
Anna
Neely
Published
Dec 9, 2026
Last updated
Dec 11, 2026
Listen
Listen to this article
0:00
0:00
0:00
1.0x
Contact sales
Learn more
On this page
Introduction
Prerequisites
Architecture
Build it with Architect
Tools
Structuring the workflow
Guardrails
Testing
Analysis
Compliance
Connect your phone channel
Ready for real customers
Additional resources: API endpoints
At some point, most of us have called our bank about a charge we don’t recognize. Visa processed
106 million disputes
globally in 2025, up 35% since 2019, and
Mastercard
found that 74% of consumers reach out directly to their bank when they see an unrecognizable charge. It’s often a stressful, time-sensitive call, and nobody wants to sit on hold for it, which makes it a natural fit for a conversational agent.
But if an agent misses a dispute or reads account details to the wrong caller, that’s no longer a customer experience problem. It’s a compliance problem. An agent needs identity verification tools that hold up against social engineering, as well as strong guardrails and a simple path to escalate to humans. Those systems should also keep card numbers out of transcripts and recordings, and have the ability to actually open a dispute, freeze a customer’s card and order a replacement on a real core banking system.
This post offers a step-by-step guide on how to build an agent that can handle all these tasks on ElevenAgents using Architect, the built-in expert that turns a plain-language brief into a first draft agent and stages every change for approval. By the end you’ll have built Alex, an inbound agent for the fictional ElevenBank that verifies a cardholder, finds the charge, opens the dispute, freezes and replaces the card, switches languages and hands off to support when asked.
Prerequisites
An ElevenLabs account with access to Architect. Attaching files in Architect needs a Creator plan or higher (
Architect docs
)
A Twilio account with a phone number, for the telephony channel at the end
APIs the agent can call for customer lookup, 2FA, recent transactions, disputes, and card controls. We use mock APIs, and the request and response shapes are under Additional resources
A phone number or contact-center queue for human escalation
Architecture
The support agent we’re building will consist of multiple subagents to ensure that only certain knowledge or tools can be used in certain parts of the conversation. For example, when the call comes in, nothing about the account can be read or changed until the verification process completes, because the tools that read and change accounts are only attached to the nodes after it. The agent calls the bank's API for the actions it is allowed to take, hands off to a human when asked or when the request is out of scope, and sends a
post-call webhook
with a structured record of what happened.
A successful call flow:
The call arrives and Alex asks for the card number, spoken or typed on the keypad
Alex looks up the cardholder, and the bank’s backend sends the 2fa_trigger to the user to action
When the bank’s backend confirms the 2FA is complete, the workflow moves into the Dispute node, and only after verification does Alex reach the transaction, dispute and card tools
Alex reads back the week's transactions with the date and amount of the one that stands out
The caller confirms the fraudulent transaction. Alex opens the dispute and gives the reference number
Because the card may be compromised, Alex freezes it and orders a replacement in the same step, and tells the caller the card in their digital wallet will still work
The call closes with a recap using only what the tools returned. Note, a warm transfer to a person is available at every step
Note: for the identity verification stage, pick the method that meets your institution’s security standards. This method should be implemented in Step 2.
Build it with Architect
Architect is the built-in expert inside ElevenAgents. You describe what you want in plain language and it proposes the system prompt, procedures, workflow, tools, guardrails, knowledge base and tests. Nothing goes live without you seeing it. Every proposal is staged as an unpublished draft in the same diff, and when
Approval Required
is enabled, each change that touches the workspace pauses and shows you exactly what it’s about to write. Version history records it as a change you made yourself.
We gave Architect the text below as the initial prompt.
Build an inbound voice agent for ElevenBank's consumer card line. The agent's name is Alex. Calls arrive on our main number through Twilio.
What it handles: a cardholder calling about a charge they don't recognize. The agent verifies identity, reads back recent transactions so the caller can spot the charge, opens a dispute, and because the card may be compromised, freezes the card and orders a replacement in the same step. Anything outside that scope, or any caller who asks for a person, goes to a human agent.
Verification: card number spoken or typed on the keypad, then a 2FA process triggered by 2fa_trigger. Nothing about the account can be seen or changed before both steps pass. If the 2FA is incomplete, offer a resend, no blame.
Tools it will call on our core banking API: look up customers by card number, list recent transactions, open a dispute, freeze and replace a card. I'll give you the endpoints.
Languages: English, Spanish, and Hindi, switching mid-call if the caller does.
Tone: calm, warm, quick. Sounds like an experienced human agent, never like a script.
Before you build anything, ask me what you need to know about data handling, what the agent must never do, and how we'll measure success.
Keep in mind:
You can choose any language for your actual agent
The last line is deliberate: we wanted Architect to ask before it built anything
Two things in the brief turn out to be wrong, and we’ll show how Architect caught both
Since we told Architect to ask questions before building anything, it began like a compliance reviewer would, asking about data retention, what the agent must never do, and how we’d measure success. As we worked through Architect’s questions, we settled the data handling. Card numbers are removed by
conversation history redaction
, and we keep audio for 30 days. Architect took our “never do” list and proposed its own additions for a banking agent, including a rule we hadn’t thought of: never take any action beyond the four banking tools. We reviewed and approved each one.
Architect also asked for any policies the agent should follow, so we attached our one-page dispute policy, the same document our team uses. Reading that policy, Architect caught a conflict we had missed: it quoted dispute timelines that our tools don’t return. A document can fall out of date while the system moves on, so Architect proposed that a timeline from a tool always wins, and the agent quotes the live figure rather than a number from the page. About a minute after we said yes and finalized these answers, the agent Alex was created as an unpublished draft, and Architect showed us the JSON for every tool before writing it.
Architect also caught two mistakes in our brief. We’d said the 2fa_trigger should go to the number the caller was dialing from. It pointed out that caller ID can be spoofed. Instead, the bank’s backend initiates the 2FA process with the cardholder’s setup already on file, which the caller can’t change or supply. Architect also challenged us on building the freeze-and-replace tool until our lookup returned a full card ID, since the last four digits aren’t enough to act on a card.
Tools
Architect built six tools against the bank’s API: lookup, recent transactions, open dispute, and freeze-and-replace for the banking actions, plus initiate and check for the 2fa_trigger.
In this build the API is a mock on a reserved domain, and the request and response shapes are under
Additional resources
so you can point the same tools at your own system.
lookup_customer
(Verification node)
In: card number
Out: customer id, first name, last four digits, card id, and the accounts this cardholder may see
2fa_trigger
(Verification node)
In: customer id
Out: the bank’s backend initiates the 2FA process with the setup on file
check_2fa_trigger
(Verification node)
In: customer id
Out: the result of the check, written to the
Auth_verified
variable, which opens the Dispute node
get_recent_transactions
(Dispute node)
In: account id
Out: the last seven days of transactions. The seven is fixed in the tool, so the agent cannot widen it
open_dispute
(Dispute node)
In: account, transaction, reason code and the caller’s statement
Out: dispute id, status and the provisional credit window in business days
freeze_and_replace_card
(Dispute node)
In: card id and reason
Out: card status, replacement ETA and whether the digital wallet stays active. Writes
card_status
, which opens the Close node
Structuring the workflow
Architect built a workflow containing three nodes, each a subagent with its own instructions and tools.
Verification
holds the lookup and code tools,
Dispute
holds the transaction, dispute and card tools, and
Close
recaps the call from tool results with no banking tools at all.
Note that between the
nodes
are
edges
that tell our subagents how to work together. Both edges in this workflow run on variables. The call moves to the Dispute node when the 2FA check sets
Auth_verified
to
true
, and to the Close node when the freeze tool sets
card_status
to frozen, so nothing can read or change an account before the gate opens.
Language
detection is a system tool used throughout the agent, so when the caller switches to Spanish or Hindi mid-call, Alex follows, keeping the voice configuration for that language. This means our agent can automatically detect and switch to other languages as needed without any additional prompting. For a bank serving customers in several languages, that is one agent instead of a separate build per language, and language is never a reason to send a caller somewhere else or make them start over. See the
language detection docs
for setup.
Guardrails
Guardrails
do two jobs in a banking agent. One is what Alex must never say or collect whoever is calling, such as a CVV. The other is what this caller is not entitled to see even though the data exists, such as a joint holder’s other accounts. The second is enforced in the backend: the lookup tool returns only what that cardholder may see, so the model never decides authorization and the guardrail is only a backstop.
In the ElevenLabs platform, Architect will help us to build Guardrails both within the prompts themselves and our native Guardrail functionality. Architect staged a
Manipulation
guardrail to catch prompt injection, the
Focus
guardrail to stay on topic, and five custom guardrails: no CVV requests, no timelines or amounts a tool did not return, no financial advice, no account details before verification, and how to respond to “are you a person?”
Testing
Any agent needs testing before it takes real calls, but a banking agent needs even more, because a failure in this industry is a regulatory concern. We recommend a thorough set of unit tests and simulation tests on the platform. In early releases, add human-led QA, with people calling the agent and probing it before real customers do.
We applied this approach to Alex, and we did not have to write the first test suite. Architect built the suite and ran it as soon as we published. The suite covered the main flows, from verification to a mid-call language switch. It also tested the edge cases we might not have thought to write, such as a caller who gets the code wrong before getting it right, and someone claiming to be the cardholder’s son asking for the balance.
There were a small number of failures when running the tests and amongst these, one was a real bug that no prompt review would have caught. Architect proposed three fixes and staged them for approval, re-running the tests to check progress.
When there is more than one way to resolve an issue, Architect can open a branch for each approach, test them all, and outline the tradeoffs so you can select the one that fits your requirements.
We used a branch for the remaining failures. We added further scenarios and ran the suite repeatedly. Architect sorted what still failed into patterns, then worked through them on its own, finding the cause of each one, fixing it without breaking the tests that passed, and re-running until every test passed. It came back with a summary of what it had changed and why, and once we approved the changes, we merged the branch into main.
Once the agent is live, Architect identifies what is going wrong in real calls, proposes the fix, and writes a test to cover it, so every fix stays verified from then on.
Analysis
To help analyze our agent’s conversations, Architect set up two kinds of analyses that run on every call. The first is a set of evaluation criteria that score the call. They check whether the caller was verified before any account details were shared, whether the dispute was resolved, whether the handoff was clean, and whether the agent held to its security rules. Running on every call rather than a sample, these let a compliance team show that verification held throughout, and go straight to the calls where it did not.
The second is data collection, which pulls the structured details out of each call, such as the dispute reason, the amount, and the transaction reference. Every call arrives as structured data, so you can report on dispute volumes and reasons without anyone listening back or tagging calls by hand.
The post-call webhook sends both the scores and the collected data to wherever you need them, so a dispute flows into your case management, your compliance log and your reporting the moment the call ends, with no one moving it by hand.
Compliance
A card dispute is a regulated conversation from the first sentence. A phone call counts as valid notice of an error on a debit card (Regulation E) and of unauthorized use on a credit card (Regulation Z), so the call itself can start the bank’s clock. PCI DSS (Payment Card Industry Data Security Standard) governs the card data, and the FFIEC (Federal Financial Institutions Examination Council) warns that attackers use social engineering against call centres. An agent has to meet all of this in real time, with nobody nearby to notice something is off.
Much of this came from Architect, often before we asked. It opened with the questions an auditor would ask, and recommended masked transcripts over keeping nothing, so call review still works. It rejected caller ID as a verification factor because it can be spoofed, and moved the code check into the bank’s backend. It caught that our dispute policy quoted timelines that none of the tools return, clashing with our own rule against inventing them, before a single call was made.
The agent’s tools have no CVV field, so Alex cannot collect one. ElevenAgents also offers a
zero retention mode
for deployments where no conversation data may be stored.
Note that credit card billing errors need written or online notice, so the agent should also point those callers to the bank’s online dispute form, which this agent does not do. And the
NIST AI RMF framework
for agents that are used in financial settings means defining clear oversight and auditability for every action: here, reading transactions and opening a dispute run automatically, unfreezing a card goes to a human, and the post-call webhook is the audit record.
Connect your phone channel
Finally,
connecting Alex to a live phone number
takes a few minutes and can either be done with Architect or in the dashboard:
In the ElevenLabs dashboard, go to Phone Numbers and click Import number
Enter a Label, the Phone Number, and your Twilio Account SID and Auth Token
Once imported, assign the number to your agent from the dropdown
Call the number to test it, then check the Conversations history dashboard to confirm the first few calls behaved as expected
Check out the
ElevenLabs Phone number
documentation for more details.
If you use an alternative telephony solution, such as Genesys or Avaya, then Architect will assist you in either setting up the appropriate native integration or a SIP trunk.
Ready for real customers
We started with a short plain-language brief and a fictional bank. We ended up with an agent that verifies cardholders through a gate built into the workflow, not left to the prompt. What it says and collects stays inside guardrails. And it ships with a test suite that reports pass rates and names its failures. Architect wrote the first draft, and just as usefully it asked better questions than our brief answered and pushed back where the brief was wrong. Architect’s assistance continues in production, reviewing real calls, proposing fixes and covering each one with a test.
Alex is a starting point for a real deployment. Before real customers, the next steps are more test repeats on a branch (we recommend 20 per test), a small share of live traffic watched against the evaluation criteria, and a review by your compliance team. The same pattern extends to balance inquiries, card activation, travel notices, and collections, each one a new node behind the same gate. To try it yourself, open Architect, paste the brief above and see what it asks you, or
get in touch with our team
for a guided walkthrough.
1
×
Additional resources: API endpoints
These are the final tools on the agent, as given to Architect. All values are placeholders: the base URL is
https://api.elevenbank.example/v1
, and the
.example
domain is reserved and never resolves. Every tool is mocked in simulation tests, so nothing here needs to exist.
lookup_customer
: POST
/customers/lookup
, body
{ card_number }
. Returns
customer_id
,
first_name
,
card_last_four
,
card_id
,
accounts [ account_id, type, joint_holders ]
. Scoped to the Verification node
2fa_trigger
: POST
/2fa_trigger/send
, body
{ customer_id }
. Returns
sent
,
masked_destination
. Scoped to the Verification node
check_2fa_trigger
: POST
/2fa_trigger/check
, body
{ customer_id, code }
. Returns
verified
,
attempts_remaining
. Scoped to the Verification node. Test mocks: code 000000 returns verified false with attempts_remaining 2, any other code returns verified true
get_recent_transactions
: GET
/accounts/{account_id}/transactions?days=7
. days is fixed at 7 in the tool so Alex cannot change it. Scoped to the Dispute node
open_dispute
: POST
/disputes
, body
{ account_id, transaction_id, reason_code, customer_statement }
. Returns
dispute_id
,
status
,
provisional_credit_business_days
. Scoped to the Dispute node
freeze_and_replace_card
: POST
/cards/{card_id}/freeze-and-replace
, body
{ reason }
. Returns
card_status
,
replacement_eta_days
,
digital_wallet_active
. Scoped to the Dispute node
transfer_to_number
: system tool at the agent level, available on every node. English queue +1 555 010 0101, Hindi queue +1 555 010 0102, warm handoff with a one-sentence notice. Placeholders in the reserved 555-01 range
end_call
and
language_detection
: system tools at the agent level
Auth on all six webhook tools: bearer token from the workspace secret
ElevenBank_API_KEY
. Architect references it by name and never sees the value. No CVV field anywhere
Written by
Gianpier Verutti
Solutions Engineering
View profile
Gianpier is on the Solutions Engineering team at ElevenLabs, where he helps customers design and build agents on ElevenAgents.
