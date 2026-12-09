---
title: "Microsoft Patches 1,300+ Flaws, Warns of Exchange Zero-Day"
url: "https://krebsonsecurity.com/2026/12/microsoft-patches-1300-flaws-warns-of-exchange-zero-day/"
fetched_at: 2026-12-09T10:00:48.628095+00:00
source: "krebsonsecurity.com"
tags: [blog, raw]
---

# Microsoft Patches 1,300+ Flaws, Warns of Exchange Zero-Day

Source: https://krebsonsecurity.com/2026/12/microsoft-patches-1300-flaws-warns-of-exchange-zero-day/

Microsoft
today released updates to plug more than 1,300 security holes in
Windows
and related software, the second-largest Patch Tuesday ever for Redmond. The software giant also warned that attackers are exploiting a critical, as-yet unpatched bug in
Outlook Web Access
to read or send email from vulnerable
Exchange Server
mailboxes.
Shutterstock.com: @awstoys.
The closing Patch Tuesday for 2026 addressed at least 1,326 vulnerabilities, including 105 Microsoft rated “critical,” meaning attackers can exploit them to seize remote control over a vulnerable system with little or no help from users.
Microsoft disclosed on Sunday, December 6 that attackers are exploiting a cross-site scripting bug in Outlook Web Access (
CVE-2026-145693
).
Adam Barnett
at
Rapid7
said an attacker could exploit the flaw by sending an email with a malicious script to an Exchange Server, hoping that a user will then view the email using Outlook on the Web (OWA). Once the malicious email is viewed, the attacker can read or send mail as the victim.
Chris Goettl
, vice president of product management at
Ivanti
, said Microsoft has re-enabled the temporary mitigation it used for a previous Exchange zero-day in July (
CVE-2026-42897
) and has given no date for a permanent fix. He noted that Microsoft’s mitigation has known side effects: printing calendars from Outlook Web Access stops working, inline images may not display, published calendars may return an HTTP 500 error, and the OWACalendar.Proxy health check may show as unhealthy.
“The catch [is] admins were told to remove that mitigation after July’s update, and a mitigation that was blocked won’t come back on its own,” Goettl said. “The first job is checking each server’s mitigation status. Exchange Server 2016 and 2019 won’t get a fix at all, and Microsoft’s advice is to consider them permanently vulnerable.”
Another catch this month is
CVE-2026-139934
, an
Azure API Management
vulnerability that earned a 9.8 CVSS (severity) scale and was being actively exploited. Microsoft has issued a fix for the flaw, but attackers have used it to steal API credentials, and those will require rotating for affected organizations.
Microsoft credits advancements in artificial intelligence for a recent spate of massive Patch Tuesdays, with what used to be a yearly record becoming the average monthly patch count.
“If the rate of the last few months of this year continues (~1,269 CVEs per month), 2027 is likely to see anywhere between 12,000 to 15,000 CVEs patched,” wrote
Satnam Narang
, senior staff researcher engineer at
Tenable,
noting that the total number of known exploited vulnerabilities is comparatively low. “While we are certainly floored by the sheer number of CVEs patched each month, the actual number of CVEs that impact most organizations remains smaller by comparison.”
The
SANS Internet Storm Center
calls attention to
CVE-2026-145705
, a patch for the so-called “
iisbleed
” vulnerability that makes it simple to obtain secrets like web.config from Microsoft IIS servers. For anyone interested, SANS has
a clickable list
of all Microsoft updates released today, indexed by severity.
As always, please don’t neglect to back up your system and or data (ideally,
before
installing 1,300+ patches), and please leave a note in the comments about any difficulties applying updates from December’s Patch Tuesday.
