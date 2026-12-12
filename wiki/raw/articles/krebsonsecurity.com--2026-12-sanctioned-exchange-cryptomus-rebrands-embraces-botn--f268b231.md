---
title: "Sanctioned Exchange Cryptomus Rebrands, Embraces Botnet Model"
url: "https://krebsonsecurity.com/2026/12/sanctioned-exchange-cryptomus-rebrands-embraces-botnet-model/"
fetched_at: 2026-12-12T10:00:17.333645+00:00
source: "krebsonsecurity.com"
tags: [blog, raw]
---

# Sanctioned Exchange Cryptomus Rebrands, Embraces Botnet Model

Source: https://krebsonsecurity.com/2026/12/sanctioned-exchange-cryptomus-rebrands-embraces-botnet-model/

Cryptomus
, a cybercrime-friendly cryptocurrency exchange recently sanctioned by the United Kingdom for processing billions of dollars in transactions benefiting Russian banks, is now undertaking its fifth reincarnation. In the weeks since the U.K. sanctions, Cryptomus — currently transitioning to a new brand name “
Enigmoss
” — has adopted a botnet-like infrastructure that can rapidly swap in a new customer-facing storefront and brand if the exchange’s domains are seized or sanctioned.
On October 8, the U.K.
issued sanctions
(PDF) against Cryptomus — previously known as
Xeltox Enterprises
and
Certa Payments
— for processing payments that benefit the Russian government and its financial institutions. The sanctions froze Cryptomus assets at U.K. banks, and barred British companies from offering it any business, virtual or otherwise.
As noted in our 2024 investigation
How Cryptocurrency Turns to Cash in Russian Banks
, Cryptomus has long been a key payment processor for dozens of cryptocurrency exchanges and websites hawking services advertised on cybercrime forums. The company has changed its name several times since emerging in 2022, most recently to “
Heleket
” last year after the Canadian government levied
a record CAD $176 million fine
against the platform for anti-money laundering (AML) violations.
Canada’s financial regulators charged that Xeltox/Cryptomus emerged as a frequent conduit for payments originating from Iran in the latter half of 2024, and that it failed to report thousands of transactions linked to sanctions evasion, fraud, ransomware, darknet markets, and child exploitation.
A table taken from a 2,000-page “appeal book” filed in August 2026 by Xeltox Enterprises Ltd., contesting a record CAD $176 million fine from Canadian regulators.
In April 2026, the blockchain analysis firm
TRM Labs
found
Cryptomus had processed more than $7 billion in transactions since its inception in 2022. TRM noted that Cryptomus’s transaction volume cratered after the platform instituted new “know your customer” or KYC rules, and that the cryptocurrency platform responded to the Canadian fines by launching Heleket as a parallel service that continued to offer no-KYC payment processing.
Xeltox has
appealed the record penalty
with Canada’s Federal Court, arguing that regulators erred in concluding that Xeltox and Cryptomus are “functionally the same entity.” Xeltox said it merely licenses the Cryptomus platform from a Panama-based company called Padel West S.A., and maintains that Xeltox shouldn’t be held responsible for transactions conducted by other licensees. Attorneys for Xeltox did not respond to a request for comment.
An analysis of the domains invoked by Heleket’s mobile payment apps and APIs indicates that in the days surrounding the U.K. sanctions, the Heleket organization registered several dozen new payment-related names, including enigmoss[.]com, rootpeek[.]com, cryptomire[.]com, noctapay[.]com, amlkey[.]com, flagaml[.]com, tokenaml[.]com, zlatopay[.]com and zlatocard[.]com.
All of the domains were registered in rapid bursts through
Global Domain Group LLC
, and most are currently pointing to the same Internet address — 70.34.245,42 — which is registered to a Florida internet provider and maps to a server in Poland, according to
DomainTools.com
.
Between November 2 and 3, initial code commits landed in a brand new
Enigmoss account on GitHub
, advertising four “
Enigmoss Project API v4
” software development kits (SDKs) that integrate the exchange’s payment platform into mobile apps and websites. The Enigmoss SDK files are identical in name to the four SDKs on
Heleket’s GitHub page
.
On or around November 9, Heleket began halting withdrawals, with its Telegram account citing a “technical issue” amid
press reports
of unauthorized attempted withdrawals. On November 13, Heleket’s registrar Namecheap placed heleket[.]com on client hold status, which blocked the domain from resolving.
The following day,
heleket[.]hk
was registered at
Eranet International Ltd.
, the same registrar used by cryptomus[.]com. Less than 48 hours after Namecheap suspended Heleket’s .com domain, the
new Enigmoss SDKs
— published across
GitHub
,
Packagist
,
npm
and
PyPI
— all added a fallback domain:
tavrion[.]org
.
The new SDKs make it so that if a payment API or domain is seized or blocked, any merchant servers using the platform to process payments will automatically query tavrion[.]org within a few seconds to pull a signed replacement payment API domain while simultaneously swapping the customer-facing checkout brand. Curiously, this fallback domain is currently parked at the Russian-language domain and virtual private server reseller
HQClouds
, where the rest of Heleket’s new payment-themed domains reside.
The Tavrion fallback domain can be seen in the SDKs for Enigmoss, the new rebranded Cryptomus. Image: github.com/enigmoss
Certificate transparency logs for the newly registered rootpeek[.]com and cryptomire[.]com show several live public API documentation portals for these domains that are verbatim from the documentation pages at heleket[.]hk, with the same five language options for the website and all set to Moscow Time (UTC+3).
Certificate transparency logs from sslmate.com reveal documentation portals with texts taken verbatim from Heleket documentation.
Historical DNS records from DomainTools reveal a number of online merchants which previously relied on Heleket to process cryptocurrency transactions recently shifted to using and publicly referencing Enigmoss instead. For example, the disposable SMS number service
MistSMS
still references Heleket in its DNS records, but recent posts on the site state that payments are now being processed through Enigmoss. Ditto for the mobile number service
eSIMgrove
, which names Enigmoss and Cryptomus while its homepage HTML still carries meta tags for Heleket.
There is a business in the United Kingdom named
Tavrion Ltd
that was incorporated just 12 days after Canada fined Cryptomus for anti-money laundering violations, although it remains unclear if there is any connection. The company’s site — tavrion[.]net — says it is a Northern Ireland-based UX/UI design firm specializing in e-commerce and payment platforms. According to DomainTools, tavrion[.]net was registered in March 2026 by
Art and Impact Ltd.
, a U.K. entity that was created in 2022 and
dissolved
more than two years ago.
Corporate records from the U.K.’s Companies House
find
Tavrion Ltd
was created in October 2025, and list a 20-year-old woman from Ukraine as the sole director. A notice at the top of Tavrion’s listing at Companies House states that steps have been taken to strike off this firm under a U.K. law that prohibits “information or a statement in an application for incorporation that is misleading, false, or deceptive.” Neither Tavrion nor its director responded to requests for comment, but it’s notable that Cryptomus’s former website — certa-pay[.]com — was nominally headed by a 20-something Ukrainian woman.
RISKY RESEARCH
Richard Sanders
is a blockchain analyst and investigator who spent months in 2024 and 2025 mapping Cryptomus’s shifting payment infrastructure and transacting with its customers. He was able to do this by sending small amounts of cryptocurrency to different vendors that used Cryptomus, and then watching where those funds were swept out to in the days and weeks ahead.
Sanders said successful enforcement against sanctioned entities is only possible if it is someone’s job to continuously monitor what those entities do next, and that doing so requires engaging in periodic low-dollar transactions with some of the sketchier exchanges to learn more about where the funds are going and which financial networks are facilitating the payments.
But Sanders said the major companies that analyze and flag suspicious cryptocurrency transactions often are reluctant to conduct test transactions with wallets that might be tied to sanctioned entities, as anyone prosecuted for willfully doing so can face steep fines. The government relies on these companies to inform policy and law enforcement actions, but without that test transaction data, Sanders said, there isn’t an easy way to learn whether a given cryptocurrency vendor is in fact a sanctioned entity operating under a new name.
“Attributing these services costs mere dollars, but the resulting intelligence can disrupt billions in illicit funds,” Sanders said. “The excuse ends up being that these may be sanctioned entities, so the big firms won’t transact. Then they get the data — despite knowing it’s related to the same designated entity — and either sit on it or label the wallets as non-sanctioned.”
Last year, Sanders spent weeks in Dubai and several thousand dollars of his own money at various over-the-counter currency and gold exchanges, as part of an effort to map out transactions flowing to and from Iranian exchanges. That research, he said, helped to flag cryptocurrency exchanges (including Cryptomus) that were violating sanctions by facilitating transactions with entities in Iran.
Sanders told KrebsOnSecurity that after some of his research was picked up in the news media, he received an administrative subpoena from the Treasury Department’s
Office of Foreign Assets Control
(OFAC), the agency charged with enforcing U.S. economic sanctions. The December 2025 notice from OFAC emphasized that it is against the law to transact with known or suspected sanctioned entities without a special dispensation or license from the agency.
In February 2026, Sanders applied for the license with OFAC, but a copy of the reply shared by Sanders shows the agency recently declined to grant that privilege. The letter explained the denial by referencing
a new policy
instituted September 10, 2026, which establishes “a presumption of denial for Iran-related specific license applications except as required by law or in certain circumstances, such as a risk to life, limb, or environmental safety.”
“How about the risk to life of service members that exists as a result of a lack of wallet labeling of Iranian exchanges, which require transacting to do?” Sanders replied to OFAC, which declined to budge on appeal. “It is wild that more meaningful sanctions enforcement work is established as taking place not by multi-billion dollar analytics firms or the government but by a journalist and a volunteer investigator.”
