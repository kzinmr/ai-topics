---
title: "Happy 17th Birthday to KrebsOnSecurity.com"
url: "https://krebsonsecurity.com/2026/12/happy-17th-birthday-to-krebsonsecurity-com/"
fetched_at: 2026-12-30T10:00:30.765785+00:00
source: "krebsonsecurity.com"
tags: [blog, raw]
---

# Happy 17th Birthday to KrebsOnSecurity.com

Source: https://krebsonsecurity.com/2026/12/happy-17th-birthday-to-krebsonsecurity-com/

Image: Shutterstock.com.
KrebsOnSecurity celebrates its 17th anniversary today! Congratulations on making it through a rather tumultuous year that ceaselessly tested us on nearly everything we’ve learned about security. Despite featuring far fewer stories than ever before, somehow this blog attracted a record number of eyeballs in 2026. So thank you for your readership — long-timers, newcomers and drive-by critics alike.
An early and frequent target for coverage here this year was the
Kimwolf botnet
, which spread to millions of Internet of Things (IoT) systems almost overnight at the tail end of 2025 and launched a withering stream of record-breaking distributed denial-of-service (DDoS) attacks well into 2026. Kimwolf diminished greatly in firepower after researchers revealed the botnet spread primarily by exploiting
a widespread security weakness
in various “residential proxy” services that use malware to secretly rent the victim’s Internet address out to strangers. In February, KrebsOnSecurity
identified
a 23-year-old Ottawa man as likely responsible for Kimwolf, and in May that individual was
arrested on criminal hacking charges
in both Canada and the United States.
Long favored by cybercriminals as a sort of “last mile” conduit for anonymizing one’s Internet traffic, most of these residential proxy services have rebranded themselves as dirt cheap bandwidth providers for entities engaged in mass data-scraping to benefit the growth of artificial intelligence platforms. Researchers found residential proxy nodes were
alarmingly prevalent in government and corporate networks
— including
the White House’s own network
— and strongly correlated with dodgy mobile apps and hundreds of models of unofficial Android TV streaming boxes that come with proxy malware
pre-installed
.
Residential proxy services have largely recast themselves as critical infrastructure for the AI scraping economy. Image: Synthient.com.
Two weeks after multiple security firms
traced
the sprawling
Popa
IoT botnet to a publicly-traded Israeli company, the FBI
seized the proxy platform
and Popa’s control servers. In July, it emerged that fully 42 percent of apps available for download on the web store of the home appliance giant
LG Electronics USA
were bundling software that turned one’s smart TV into a residential proxy node. LG subsequently announced it was
suspending any apps that bundle proxy services
.
This past year was marked by a series of major software supply-chain hacks from the cybercriminal group
TeamPCP
, which vaulted onto the scene in late 2025 by embedding malicious code in hundreds of open source software tools and extorting victims for profit. In July, KrebsOnSecurity identified and interviewed a 21-year-old man from Australia as the likely leader of the group, and the following month Australian authorities
arrested that individual
along with another Australian TeamPCP suspect.
In May, KrebsOnSecurity
revealed
that a contractor with the
Cybersecurity and Infrastructure Security
(CISA) had exposed roughly 844 MB of agency data and credentials — including administrative keys for three AWS GovCloud accounts — on a public GitHub repository called “Private-CISA” for nearly six months. When lawmakers in the House and Senate
demanded
to know why it took CISA more than two days to invalidate the exposed credentials after being notified, CISA
produced a post-mortem
report that blamed the delayed response on the complexities of the agency’s systems and interconnections with federal and industry partners.
In September, we showed how
a breach at the identity verification company IDScan.net
led to the theft of digital scans of more than 153 million drivers licenses from people in the United States and Canada, and to the emergence of a new cybercrime service called
Nexus
that was selling the stolen scans. Happily, Nexus closed up shop and disappeared shortly after that story, which prompted the FBI to announce it was investigating IDScan.net and forced the company to acknowledge that their systems had been hacked for at least six months.
The record totals listed by the Nexus identity theft service.
Also in September, we
broke the news
that authorities in the Netherlands had arrested a convicted and supposedly reformed criminal hacker as the alleged leader of
ShinyHunters
, a prolific data theft and extortion group responsible for some of the most consequential cyber intrusions of the past several years.
At the start of 2026, ShinyHunters went on a voice phishing spree that caused breaches at hundreds of organizations. In April, the educational software company
Instructure
paid an undisclosed ransom amount after the crime group
stole and threatened to publish
275 million records across nearly 9,000 educational institutions. In late May and early June, ShinyHunters stole human resources and payroll data from more than 100 organizations by exploiting a then-unpatched vulnerability in
PeopleSoft
, a software-as-a-service platform from Oracle that is broadly used by companies to manage hiring and HR.
Immediately following the Dutch suspect’s arrest, a ShinyHunters member using the moniker “Rey” announced the group had hacked the FBI’s recruitment portal, stealing highly sensitive records on thousands of FBI employees. Days later, a suspected ShinyHunters member in Amman named
Saif Al-din Khader
was
detained by Jordanian authorities
and was cooperating with the FBI. KrebsOnSecurity identified Rey as Khader in
a November 2025 profile
, in which the young man admitted working with multiple ransomware groups. Last week, the
Department of Justice
unsealed an indictment
against two French nationals wanted for alleged involvement with the group, while the Dutch suspect faced charges in court that he had plotted to murder one of the French suspects, as well as a former researcher at Google.
KrebsOnSecurity spent little time in 2026 documenting the ridiculous number of ransomware attacks and distinct ransomware groups that materialized this year. But we did manage to put a face and name to the leaders of the top ransomware affiliate programs in operation, de-anonymizing the apparent heads of the Russian ransomware groups
The Gentlemen
and
Qilin
(by all accounts the first and second most prolific ransomware gangs of this year, respectively).
In October, the United Kingdom
issued economic sanctions
against
Cryptomus
, a chameleonic cryptocurrency platform that serves as a major conduit for payments related to ransomware, narcotics, darknet markets, fraud and cybercrime services that are helping Russia circumvent financial restrictions. KrebsOnSecurity began
exposing Cryptomus’s operations in 2024
, showing how the exchange’s stated address in Canada was shared on paper by dozens of other money-service businesses that appeared to have no physical presence there.
In response, Canadian regulators last year
levied a record CAD$176 million fine
against the platform for alleged money laundering violations. Earlier this month, we detailed how Cryptomus is once again
transitioning to a new brand
—
Enigmoss
— embracing a botnet model that can rapidly swap in a new customer-facing storefront and brand if the exchange’s domains are seized or sanctioned going forward.
Easily the most bewildering development of 2026 was the rapid clip at which new security threats emerged, as advances in artificial intelligence demonstrated that more or less all of the software we’ve been relying on for years is positively riddled with security holes. The most visible example of this comes from
Microsoft
, which suddenly went from fixing a few dozen Windows flaws monthly to issuing an average of nearly 1,000 patches for each month in the latter half of this year.
The total number of known vulnerabilities reported in 2026 dwarfs any previous year. Image: cve.icu.
The proliferation of easy-to-use AI offensive frameworks like
ARTEX
has unleashed
a torrent of data breaches
and tech outages across corporate America and the U.S. government in recent weeks. Using natural language instructions, attackers can specify what to attack or what they’re after, and these platforms will spin up multiple AI “agents” that try to achieve that goal by aggressively probing the target and any of its suppliers and partners for known security weaknesses and exposed secrets.
Nobody should expect intrusions from these attack frameworks to taper off anytime soon. On the contrary, it is likely that many organizations infiltrated by these tools simply don’t realize it yet, or else they can’t tell what was taken because the incident response industry is currently overwhelmed and largely declining to take on new clients. Moreover, ARTEX and the like make it far easier for even unsophisticated attackers to rapidly mass-exploit newly discovered vulnerabilities.
