---
title: "IP Allowlists and Workload Identity Federation for API keys"
source: "Fireworks AI Blog"
url: "https://fireworks.ai/blog/stronger-protection-for-api-access-ip-allowlist-and-workload-identity-federation"
scraped: "2026-12-17T06:00:09.533979+00:00"
lastmod: "2026-12-15T20:24:00.000Z"
type: "sitemap"
---

# IP Allowlists and Workload Identity Federation for API keys

**Source**: [https://fireworks.ai/blog/stronger-protection-for-api-access-ip-allowlist-and-workload-identity-federation](https://fireworks.ai/blog/stronger-protection-for-api-access-ip-allowlist-and-workload-identity-federation)

Introduction
Leaked keys for AI services are one of the fastest-growing kinds of secrets leaks. Scanning billions of public GitHub commits,
GitGuardian found
1.27 million leaked AI-service secrets last year, up 81% year over year. Leaks can occur in many ways, including CI logs, datasets, agent sandboxes, and MCP configuration files.
A threat actor with an inference key can resell or burn inference, known as LLMJacking. Additionally, depending on the key’s role, it could enable queries to a specialized model on your account.
Today, we’re announcing two additional ways to protect API access:
IP Allowlists
, which limit where your API keys can work from, and
Workload Identity Federation (WIF)
, which lets your workloads call Fireworks without a stored long-lived key altogether.
WIF builds on what your organization already runs. It works with the Fireworks, OpenAI and Anthropic SDKs. Both features are now generally available to all customers, no upsell or enterprise contract required.
Restrict API keys to trusted networks with IP Allowlist
Key expiration only narrows how long a leaked key will work. In the meantime, a threat actor can use your inference from a laptop at a coffee shop, a botnet across distributed endpoints, or a rented server. IP Allowlists close that gap by letting you specify the IPv4 and IPv6 addresses and ranges from which your API keys can make valid requests.
Once enforcement is on, requests using your account’s API keys from outside the allowlist receive a 403 response. This applies to inference and the management API, including
firectl
and SDK requests authenticated with an API key.
Only account administrators can manage the IP Allowlist, and every change is recorded in the audit log. Here’s how to set it up:
In the Fireworks console, go to
Settings
→
Governance
→ and select
Configure an IP Allowlist.
Add the public IP addresses or CIDR ranges from which your applications send traffic, then click
Save
. These are the addresses your traffic leaves from after any NAT gateway, proxy or VPN, which often differ from a machine’s own address (which is likely a private IP address). Saving a list doesn’t block anything yet.
Turn on
Enforce allowlist
and click
Enforce
to confirm. Requests from any other address are now rejected.
Open in lightbox
The IP Allowlist settings in the Fireworks console. Build your list and save it, then turn on Enforce allowlist to reject API key requests from any other address.
You can also manage the list from the command line, for example
firectl policy ip-allowlist enforce on
.
Open in lightbox
A stolen key can't claim an allowed address. The Fireworks platform checks the IP recorded for the connection.
To learn more and set up, visit our
IP Allowlist documentation
.
Eliminate vulnerable static keys with Workload Identity Federation
An IP Allowlist limits access to known infrastructure by network address, but long-lived, static credentials are still less secure. Plus, relying only on IP Allowlist depends on stable, known addresses, which CI pipelines, serverless functions and agent sandboxes may lack. Workload Identity Federation (WIF) offers a superior alternative for those environments by verifying identity instead of location.
Using WIF, access is limited to the specific workloads you designate, such as a GitHub repository, an AWS IAM role, or a Kubernetes service account.
To achieve this without static credentials, WIF relies on an identity your workload already has. Clouds, CI systems and agent platforms give each workload a short-lived, signed identity token using the OpenID Connect (OIDC) standard. The token is a JSON Web Token (JWT); it has a few lines of cryptographically signed JSON stating who issued it, which workload it describes and its intended audience. The workload presents that token to Fireworks and receives a short-lived Fireworks token.
WIF limits both the scope and duration of exposure. Each Fireworks token expires after 5 minutes and can’t be extended. It carries only the permissions of the service account to which the workload is bound.
WIF also stacks with IP Allowlist as complementary building blocks for a zero-trust architecture. When enabled, requests using a short-lived token obtained through federation must also originate from an allowlisted address. Requests from outside the allowlist are rejected, providing additional protection if the short-lived federated token is compromised.
Open in lightbox
Configuring a workload identity binding in the Fireworks console. Pick the identity provider, then name exactly which workload to trust, here an AWS IAM role.
To set it up WIF in the Fireworks console, an account admin can:
Open
Settings
→
Users & Access
→
Service accounts
and select the service account the workload will act as. Its role decides what the workload can do.
Under
Workload identity
, choose
Configure
and select the workload’s identity provider.
Enter which workloads to trust: the issuer, a subject pattern, as well as any required claims, such as one repository’s main branch.
WIF accepts identity tokens from GitHub Actions, GitLab CI, AWS IAM, Google Cloud, and Kubernetes on EKS, GKE and AKS. Azure Managed Identity is coming soon. Once set up, instead of this:
yaml
Copy
1
2
env
:
FIREWORKS_API_KEY
:
$
{
{
secrets.FIREWORKS_API_KEY
}
}
… you will use this:
yaml
Copy
1
2
3
4
5
permissions
:
id-token
:
write
contents
:
read
env
:
FIREWORKS_SERVICE_ACCOUNT
:
accounts/acme/serviceAccounts/ci
-
evals
WIF works with the Fireworks, OpenAI, and Anthropic SDKs you already use. Each SDK handles the token exchange and fetches a new token before the current one expires as your inference code stays the same. Clients that only accept a fixed API key need a small refresh helper.
Request 1: “Good path” shows your eval job on main
Open in lightbox
An eval job on main trades its GitHub identity token for a short-lived Fireworks token. Fireworks checks the token itself, then checks it against your binding before issuing anything.
The job asks GitHub for an identity token. GitHub signs a token that names the repository, the branch and the run, addressed to Fireworks.
The Fireworks, OpenAI or Anthropic SDK sends that token to our token endpoint, which follows the OAuth token exchange standard (RFC 8693).
Fireworks checks that GitHub signed the token, that it’s addressed to Fireworks and that it hasn’t expired. It then compares the token’s claims with your binding, checking the repository ID and the branch.
As everything matches, Fireworks returns a short-lived token for
ci-evals
. The job runs inference with it, and the call is attributed to the workload behind it.
A token from another branch, repository, or GitHub organization can still be genuine. Fireworks rejects the exchange if the token falls outside your binding. As such, choosing that binding is your main security decision. Here are a few principles to keep it narrow:
Trust the smallest workload that does the job.
Pin a branch or deployment environment.
Assign a dedicated service account to each class of workload.
Separation lets each account carry only the role its workload requires and confines revocation to a single workload.
Grant the least role that works.
As most pipelines and agents only need inference, bind them to a service account with the Inference user role.
Consider your access control.
If a binding trusts the main branch, anyone who can push to main can obtain a token.
Shorten lifetimes where you can.
By default, a binding accepts identity tokens issued for up to 1 hour, or 24 hours for Azure Managed Identity. You can lower the limit to as little as 1 minute. The Fireworks token the workload receives still expires after 5 minutes.
Request 2: A leaked token
Open in lightbox
A leaked Fireworks token can't be refreshed and expires on its own within minutes. If a workload is compromised, disabling its access stops new exchanges.
If a short-lived Fireworks token leaks, it can’t be extended and expires within 5 minutes. To cut it off sooner, revoke the service account’s keys in Access Management. If you suspect a workload is compromised, delete its binding, and new exchanges stop within 30 seconds. Deleting the service account removes its binding immediately.
To learn more and set up, visit our
Workload Identity Federation documentation
.
More ways to secure your account
IP Allowlists and Workload Identity Federation build on controls already available to Fireworks accounts:
Single sign-on
. Connect your OIDC or SAML identity provider, and turn on SSO enforcement so members of your domains can sign in only through it.
SCIM provisioning
. Sync users and groups from Okta, Microsoft Entra ID or Google Workspace, so removing someone from your directory removes them from Fireworks. API keys they created stay active, so include them in offboarding reviews.
Roles
. Assign each member one of four roles, from Inference user to Admin. Only admins can create keys for service accounts or manage other users’ keys.
Service accounts
. Give automated systems their own identities, separate from people, and distinguish their activity in audit logs.
API key expiration
. Every key expires within a year, and you can set a shorter expiration when you create it.
Model access policy
. Restrict which models your account can use, separately for serverless inference, dedicated deployments and training.
Account policies
. Enforce zero data retention, restrict serving to a region, and require customer-managed encryption keys.
Audit and access logs
. Trace each action to the user or API key that performed it, including key creation and deletion.
Security is a partnership
No single control eliminates the risk of a leaked credential. IP Allowlists and Workload Identity Federation reduce that risk in complementary ways, and both work best alongside the practices your team already has in place.
We welcome your perspective on the controls you’d like to see next, and we’ll continue this series with more on how we approach security at Fireworks.
Announcement
Security
Inference
