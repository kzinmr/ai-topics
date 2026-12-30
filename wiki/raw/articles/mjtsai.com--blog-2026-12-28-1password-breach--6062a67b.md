---
title: "1Password Breach"
url: "https://mjtsai.com/blog/2026/12/28/1password-breach/"
fetched_at: 2026-12-30T10:00:31.592085+00:00
source: "daringfireball.net"
tags: [blog, raw]
---

# 1Password Breach

Source: https://mjtsai.com/blog/2026/12/28/1password-breach/

1Password
(
Hacker News
,
MacRumors
,
Mac Power Users Talk
):
On November 19, 2026, 1Password began investigating indications that an attacker gained access to an employee’s corporate GitHub account. The actor used the account to access source code and push malicious code to backend services, which downloaded administrative data pertaining to our customers. This data included customer names and email addresses, in addition to non-secret internal metadata about the account. At no time were customer vault contents accessed by, or available to, the attacker.
[…]
The attacker also copied source code from private repositories and gained access to our CI/CD system. Our source code is not customer data, and contains no user secrets. CI/CD contains infrastructure related secrets in order for our product to work.
Jamieson O’Reilly
:
One GitHub account, and attacker code ends up running in backend services that touch customer data. Where was the branch protection? The second reviewer? The deploy gate?
[…]
Now an attacker knows you’re a customer, which email you use, and when you last logged in. “Hi Pieter, we noticed a new sign-in on your 1Password account…” is going to look perfect. It’s the same game we’re watching play out with stolen PNR data and travel agencies when they get hit and scammers target travellers knowing their travel plans.
Adam Engst
:
It’s sobering that even a security company can be breached through a single compromised employee account.
[…]
The news is worrying, but weirdly, 1Password waits until its second-to-last paragraph to explain why vault contents are safe even when its servers are compromised:
1Password is designed so that a breach of our systems can’t expose your vault contents. Your vault secrets are encrypted with keys that only you hold, so we can’t access them, and neither can an attacker who gets into our servers.
I don’t find this very comforting because if the attacker can push code they could potentially alter the Web site or apps, which have access to both your master password and your vault data. I’ve long preferred the old 1Password architecture where the app itself didn’t need network access because syncing was delegated to Dropbox. That way, even a compromised app couldn’t send your data anywhere.
1Password
(via
Graham Helton
):
1Password took immediate action, disabling the compromised GitHub account, revoking the stolen token, and removing the access the threat actor had created, which prevented any further attempts to make unauthorized changes to our infrastructure and data. We also engaged CrowdStrike for a full independent investigation and advise on our containment efforts.
[…]
In early November 2026, a “recruiter” approached a 1Password developer on LinkedIn about a backend development role for a large European fintech company. The developer agreed to participate in the application process and a “live coding challenge.” On November 14, they downloaded a repository onto their personal computer and completed the coding challenge. That download also included the threat actor’s malicious code.
While exploitation occurred on a personal device, our investigation indicates that the threat actor leveraged an established SSH connection to pivot to the developer’s 1Password Linux device which only had partial security tooling deployed. This compromise enabled the threat actor to steal the developer’s 1Password GitHub CLI OAuth token for our internal GitHub organization.
[…]
Three gaps contributed to the threat actor gaining access to the [GitHub CLI] token and using it.
Carly Page
(
Hacker News
,
Slashdot
):
While 1Password required code changes to be reviewed before they could be merged, its release process allowed code to be tagged for deployment without going through those same checks.
[…]
Until its corporate Linux machines are retired, 1Password says they must run the full mandatory security tooling stack to access sensitive company resources.
Inbound remote connections to corporate devices, previously prohibited by company policy, are now technically blocked. 1Password has also tightened its release controls and restricted access to publishing credentials.
Previously:
1Password
Breach
GitHub
iOS
iOS 27
iOS App
Mac
Mac App
macOS 27 Golden Gate
Passwords
Phishing
Privacy
Web
7 Comments
