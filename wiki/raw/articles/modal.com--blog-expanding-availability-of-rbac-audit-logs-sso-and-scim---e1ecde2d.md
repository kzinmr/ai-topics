---
title: "Expanding Availability of RBAC, Audit Logs, SSO, and SCIM for Modal Workspaces"
url: "https://modal.com/blog/expanding-availability-of-rbac-audit-logs-sso-and-scim-for-modal-workspaces"
fetched_at: 2026-12-24T10:01:10.146727+00:00
source: "Modal Blog"
tags: [blog, raw]
---

# Expanding Availability of RBAC, Audit Logs, SSO, and SCIM for Modal Workspaces

Source: https://modal.com/blog/expanding-availability-of-rbac-audit-logs-sso-and-scim-for-modal-workspaces

It's been a hard year for security teams, and
Black October
made it harder.
And not only for security teams. Solo founders hardening their first application and students vibe coding with agents they don't fully trust have felt it too. We want everyone developing on Modal, from the largest enterprises to those solo founders, to feel like they can do so securely.
Today, we're expanding the availability of security controls across Modal Workspaces:
We strongly believe in the importance of giving our customers the controls they need to protect their Modal Workspaces, and we’re committed to making security best practices and controls available to Modal users. In the following sections, we'll walk through each one.
Role-Based Access Control (RBAC)
Role-Based Access Control (RBAC) allows you to configure workspace-level and environment-level roles.
Workspace roles
let you configure who has permission to manage your Modal Workspace, while
environment-level roles
let you dictate who can do what in each environment.
Increasingly, agents are part of our development team, and restricting access is crucial whether you’re operating with humans or teams of agents. RBAC allows you to configure
Restricted Environments
. Restricted Environments give you an isolated environment for resources (e.g., Functions in this environment can only attach to Secrets that are in this environment).
You can also configure a default role for each Restricted Environment, which gives other workspace members or service users either default viewer access or no access.
This allows you to segment workloads and iterate quickly and securely. While many customers segment these into the classic development, QA, and production environments, others spin up Restricted Environments for agentic workloads, then spin them back down. We allow you to have hundreds of environments in a given workspace, and we support spinning them up programmatically using the CLI.
For example, if you want an agent to test out an end-to-end workflow, you can create a Restricted Environment, give a service user contributor access to it, and set the default to no access, segmenting it from everything else. You can even set an
individual budget
for this environment on our Team and Enterprise plans.
Restricted Environments limit the damage when something goes wrong: an agent deleting the wrong thing, a runaway bill, a leaked token.
Audit Logs
After preventing problems, the next best thing is catching them, which is why we're making Audit Logs available on all Modal plans. Using Audit Logs, you'll be able to track how you, your agents, or your team members are interacting with Modal. Audit Logs are available to you through the
UI
,
SDK
, or
CLI
!
Single Sign-On (SSO) and System for Cross-Domain Identity Management (SCIM)
SSO is now available on the Team plan, with support for
Okta
,
Microsoft Entra
,
Google Workspace
, and
custom SAML
. In addition to SSO, SCIM is available on the Team plan to simplify user management through automation. SCIM requires SAML SSO to be configured first.
More to come!
We'll soon be posting two additional blog posts: one on how you can use Audit Logs to monitor your workspace for suspicious activity, and one on general security best practices! Keep an eye out for both.
