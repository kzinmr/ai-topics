---
title: "Agent-Ready Audit Logs: Detecting Suspicious Activity on Modal"
url: "https://modal.com/blog/agent-ready-audit-logs-detecting-suspicious-activity-on-modal"
fetched_at: 2026-12-31T10:01:11.301532+00:00
source: "Modal Blog"
tags: [blog, raw]
---

# Agent-Ready Audit Logs: Detecting Suspicious Activity on Modal

Source: https://modal.com/blog/agent-ready-audit-logs-detecting-suspicious-activity-on-modal

When we partner with customers to define what suspicious behavior may look like in their workspace, we start by establishing a baseline. And we’ve realized that baseline is different every time. For some customers, deploying thousands of Sandboxes and Volumes at once is just another Tuesday. For others, a single call to list Secrets would be extraordinarily rare. Add in the sheer volume of requests, and no single set of rules will work for everyone.
Which is why AI has become so critical in the detection pipeline. An agent can continuously compare a user’s behavior against its baseline and decide whether a change calls for a notification, containment, or nothing at all. Many companies, including Modal, now use AI this way to trace access and flag unusual patterns.
To do it well, agents need two things:
Simple access to logs
Context on which signals might be suspicious on a given platform
In this post, we’ll walk through how our recent updates make audit logs easy for agents to work with. We’ll also share the signals that, in our experience, are worth starting with to help define your baseline and spot patterns of suspicious activity in your Modal workspace.
Simplifying agent access to audit logs
SDK and CLI
Before December 1st, there were two ways you could interact with your audit logs. You could view and download them in your workspace console, or you could set up a stream to write audit logs to either
Datadog
or an
OpenTelemetry
(OTel) endpoint. Both are, of course, still available today, but we realized that many of our customers' preferred way of access is through agents in their harness of choice (Codex, Claude Code, etc.), which required a new access pattern: an SDK or CLI.
So, in Modal 1.7.0, we added
programmatic access to audit logs
via the
Workspace.audit_logs
SDK namespace and the
modal workspace audit-logs
CLI command. This addition has made it easy for authenticated agents to interact with logs.
Filtering
Making data easy to access is only one part of the story. We also need to make it simple to work with. That's why we support filtering on several different audit events that customers care about.
A built-in filtering mechanism allows agents to cut through the noise of potentially millions and millions of lines of logs to identify the patterns that matter.
Expressive Query Syntax
In practice, investigating a suspicious event is rarely as clear-cut as "only search in this environment" or "only events from the SDK." We need to be able to combine multiple search conditions into a single statement and keep iterating on it.
For example: "I want to see all app deploys and referenced secrets from this IP within the last twenty-four hours in my main environment using the SDK." An agent can iterate on specific statements like this to identify trends and try different variables.
So we built a Lucene-like
search syntax
. It's been available in our
UI
since October, and it's now available in our CLI and SDK too. Using our previous example, that would translate to:
Together, these features give agents an easy way to monitor Modal workspaces on your behalf. But what should they be looking for? In the next section, we'll walk through potential signals worth monitoring and how they may combine into patterns that suggest someone is probing your Modal workspace.
What do suspicious patterns look like on Modal?
We can think of each audit log event as an individual signal of what's happening across a Modal workspace. When we start to combine those signals, though, we discover patterns of usage. How are users deploying Sandboxes? How are they using Volumes? Which Secrets are they accessing? Does any of this seem suspicious?
Which signals matter most depends on your baseline, but three are worth starting with. When all three are out of character for a user, there's good reason to suspect a top concern for companies: data leakage through a compromised token.
An unknown IP
Recon of Volumes and Secrets through
list
calls
Deployment of an App
Let's dive into each of these building blocks and what you can do about them.
Unknown IPs are the driving signal
An unknown IP is often the best early signal for suspicious activity, especially for workloads with stable IPs. When you create an API token, service user, or similar credential, every action it takes is associated with the IP it came from. If I create a service user for a production pipeline that spins up a Modal Server, I can quickly establish a baseline of which IP its activity will come from (or I may already know with confidence).
To build our baseline, we can start by asking our agent to list all IPs that interacted with our Modal workspace in the last thirty days. It can then use the audit log SDK to generate code that may look like this:
As soon as activity comes from an IP outside that baseline, it's an early indicator that something might not be right. However, there are many cases where this could be completely normal behavior. Maybe the static IP changed for a service you're using, maybe you redeployed a production service, or maybe you're using a Modal Function to deploy other Functions or Sandboxes, which is a normal use case for many of our customers.
This is where an agent's judgment helps. Instead of alerting on every new IP, it can weigh the context:
IP 203.0.113.7 is new, but it's the same service user running its usual deploy, with no Secret or Volume list calls. This looks like a CI runner change. No action needed.
So, having an agent identify your baseline and then continuously monitor for activity outside it is a good start. From there, we can escalate the warning based on what that IP does.
Contain at reconnaissance of listing Volumes and Secrets
Since a bad actor using a token and the SDK usually can't "see" what's in a Modal workspace, their next move will be a
list
call on Secrets or Volumes to get the lay of the land.
Knowing which signals to combine, our agent can look for this behavior in the audit logs:
This should raise an alert for a human, since a new IP that immediately starts looking at which Volumes or Secrets are available in the workspace or environment is increasingly suspicious.
An elevated page may look like:
IP 203.0.113.7 has not been seen in the last thirty days and has listed Volumes and Secrets. This is a strong indicator of compromise. The affected service user runs in production, so I need your approval to remove its permissions and revoke its tokens. Approve?
Full containment
before
deployment
At this point, we have a strong signal that malicious behavior is occurring, and a human has likely been paged. However, we need to respond as fast as an AI-driven attack can escalate.
For a non-production service user, an agent can contain the threat right away. For production, we recommend having a human approve first. Either way, the agent can remove permissions and revoke tokens without deleting the service user:
There's always a chance this is a false positive: maybe a new joiner was looking through Secrets, found the one they needed, and used it in a CI job.
That's why we recommend human approval when production might be at risk. If the activity turns out to be malicious, rotate any Secrets the actor could access and check for Apps or Sandboxes they left running.
Final recommendations
Data exfiltration through leaked tokens isn't the only risk customers face when using cloud infrastructure providers; others include activities like cryptomining. So, to protect against a variety of attacks, we recommend the following actions:
Establish your baseline.
What does normal Modal usage look like for you and your users? Use as many signals as you can. Start with a signal like IP, then layer in use cases (e.g., this user only deploys from the CLI to dev, but now they're listing Secrets in main).
Monitor continuously.
Let your agents continuously monitor the signals from your Modal environment. A common pattern among our customers is streaming their audit logs and having agents continually review them, flagging new, unusual patterns that manual rules would miss.
Act quickly.
When activity diverges from your baseline without a clear explanation, contain it right away if the risk of disruption is low, and page a human if production is at stake. It's usually easier to fix a broken pipeline than to recover from a breach.
Set expiration dates for all
API tokens
.
Workspace managers can set expiry dates for tokens. We've seen tokens committed to GitHub and discovered months later, so make sure they've already expired by then!
Segment your workloads using
Restricted Environments
.
If an attacker is attempting to exfiltrate data, make sure your logical boundaries are up to date so the attacker can only reach a subset of your data.
We're excited to keep improving the audit log experience so our customers can feel confident monitoring their Modal usage.
