---
title: "Lawmakers Probe Data Security at ID Verification Firms"
url: "https://krebsonsecurity.com/2026/12/lawmakers-probe-data-security-at-id-verification-firms/"
fetched_at: 2026-12-03T10:00:46.072388+00:00
source: "krebsonsecurity.com"
tags: [blog, raw]
---

# Lawmakers Probe Data Security at ID Verification Firms

Source: https://krebsonsecurity.com/2026/12/lawmakers-probe-data-security-at-id-verification-firms/

Lawmakers in the House and Senate are investigating the data security and privacy practices of leading ID verification companies, following the recent data breach at
IDScan.net
that exposed digital scans of more than 153 million drivers licenses from people in the United States and Canada. Meanwhile, a study examining more than two dozen vendors in the ID verification kiosk market finds many do not publish information about their image handling and retention policies, and that these decisions are often left up to commercial customers and system integrators.
A Nov. 23 letter to top executives at identity verification firms, sent by Sens. Marsha Blackburn (R-Tenn), Katie Boyd Britt (R-Ala) and Andy Kim (D-NJ), and Reps. Kweisi Mfume D-MD), Brian Schatz (D-HI), and Pete Sessions (R-TX).
In
a letter
(PDF) sent last week to IDScan.net,
Clear Secure
,
Intellicheck
,
ID.me
and
Persona Identities
, a bipartisan group of legislators from both houses of Congress quizzed executives on their data security, sharing and retention practices.
“This breach’s scale warrants additional attention to the data-handling practices of companies like yours,” the letter reads, referencing our breaking report on the IDScan.net breach. “Companies like yours should reduce these risks by employing zero-trust architectures, proactively examining vulnerabilities in their systems, and minimizing overall data exposure through limited retention, collection, and sharing of PII where possible.”
On September 1, 2026, KrebsOnSecurity broke the news that a breach at IDscan.net was
powering a new identity theft service
on the darknet dubbed “
Nexus
” that sold digital scans of identity documents on more than 170 million people in North America (Nexus went offline without explanation shortly after that story). Among the records for sale included drivers license scans for high-ranking U.S. government officials such as
Defense Secretary Pete Hegseth
and the assistant director of the FBI.
The proprietor of Nexus used my Virginia drivers license as a freebie in their initial sales thread advertising the service, and the sample included infrared and ultraviolet scans of my license. These are covert security features that document readers check, and experts warned that a stolen set of these images could function as a template for crafting license forgeries calibrated to defeat automated authentication.
A record available at the Nexus identity theft service that included the drivers license for U.S. Secretary of Defense Pete Hegseth.
After interviewing nearly a dozen friends and family members whose license scans were also for sale at Nexus, it was clear the images were being siphoned in real time from IDscan.net, an identity verification company in Louisiana whose technology performs more than 21 million verifications monthly.
That report prompted the FBI to announce it had launched an investigation into the incident, and caused IDscan.net
to admit
several days later that “an unauthorized third party gained access to a portion of our cloud environment between April 4, 2026, and September 2, 2026.”
Many of the questions lawmakers asked IDscan.net can be answered by reading the company’s
published documentation
, which states that “the default setting for new customers is to retain all records in our secure cloud,” and that this setting cannot be changed in the Basic tier.
Image: idscan.net/veriscan-cloud-portal/data-collection-and-retention.
The ability to limit how long scanned images are retained is only available in the company’s more expensive Premium, Enterprise and ID Authentication tiers, which can be set to periodically erase scanned license data and even tokenize the information so that
zero information is stored from each scanned ID
.
IDScan.net did not respond to requests for comment on this story.
Craig Allen Keefner
is an analyst with
The Industry Group
(TIG), which tracks vendors offering ID scanning and identity verification products and services. Keefner said the IDScan.net exposure is not a story about one badly run company.
“It is a story about an architectural default that pervades the ID-capture layer of kiosks, counters, and check-in systems: the scan is treated as a record to be archived rather than a transient input to a yes/no decision,” Keefner said. “Once that default is set, scale does the rest — roughly 4,000 customers and more than 22 million scans a month across about 30,000 North American locations, run by a company of roughly 30 staff in New Orleans and 120 worldwide.”
In September 2026, the TIG website kioskindustry.org examined the data collection and retention policies of 26 vendors whose products capture, read, or verify government-issued identity documents in kiosk, counter, and check-in settings serving North America, Europe, and APAC, finding that ten of those vendors publish no ID-image retention information at all.
“Tokenized and pass-through modes exist across the vendor set but are typically buried in documentation or gated behind higher plan tiers,” the TIG analysis observed. “Expect that positioning to invert, with vendors leading on ‘we keep nothing’ and charging for retention instead — which is the correct direction, because it aligns the pricing incentive with the security outcome.”
TIG’s summary of the image handling and retention practices spelled out in Intellicheck’s privacy policy.
At least 27 states have passed age verification laws for accessing adult content online, but Keefner said those laws currently do little to prevent age verification device vendors and partners from retaining scanned identity images and other personal information indefinitely.
For example, he noted that Illinois compels dispensaries to run every customer’s ID through an electronic scanner but sets no retention period for the resulting image. Texas’s one-year destruction deadline and Washington’s “only as long as reasonably necessary” standard apply to biometric identifiers such as face geometry, not to a photograph of a license. Arizona’s
HB 2112
is one of the few state age check laws that squarely forbids keeping the verification artifact — and it governs adult websites, not the physical counter.
TIG’s summary of the image handling and retention practices specified in Persona’s privacy policy.
“Legislative energy in 2025–2026 has gone into mandating verification, not into limiting what verification leaves behind,” Keefner wrote. “The mandate to scan is the mature part of the law. The duty to delete is not.”
Unless and until states or the federal government step in, Keefner said, consumers will continue to have no way to know which vendor processed their scan or what happened to the image afterwards.
“Neither, in practice, does a franchisee operating a kiosk specified by a corporate parent,” Keefner said. “For the industry, the operational lesson is narrower than the headline. A kiosk that verifies an ID and keeps nothing cannot become the source of a 153-million-record listing.”
