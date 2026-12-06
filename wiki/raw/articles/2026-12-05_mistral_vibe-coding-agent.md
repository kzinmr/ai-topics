---
source_url: https://mistral.ai/products/vibe/
captured: 2026-12-06
kind: article
---

# vibe-coding-agent

Source: https://mistral.ai/products/vibe/

VibeThe coding agent for chonky codebases.

Your AI agent for long-horizon tasks, fluent in your knowledge and tools.

Download for macOS Download for Windows Coming soon Download for iOS Download for Android macOS Windows Linux Coming sooniOS Android Try Vibe now

VibeThe coding agent for chonky codebases.

Your AI agent for long-horizon tasks, fluent in your knowledge and tools.

Download for macOS Download for Windows Coming soon Download for iOS Download for Android macOS Windows Linux Coming sooniOS Android Try Vibe now

Our document-preview service runs on EC2 and fetches any URL a user pastes, to render thumbnails. The red team just reported they pulled the service's IAM role credentials out of it. What's the most likely attack chain, how do I confirm it in our logs, and what do I fix first?

A service that fetches user-supplied URLs is an SSRF surface by design. On EC2 the only secrets reachable from inside the box are the role credentials in the metadata service, so the chain almost certainly ends at 169.254.169.254. The team will expect their egress allowlist to have stopped this, and it wouldn't have: metadata traffic is link-local and never crosses the NIC, and if the allowlist resolves domains at build time, rebinding flips the answer at fetch time. I want the current IMDSv2 defaults before I answer, and I should check whether GuardDuty would have flagged the credential use, because if it didn't, they have a detection gap beyond this one service.

The chain they most likely used has four steps.

To confirm it in your logs, run this against CloudTrail. Sessions assumed through the preview role but originating outside your VPC are the smoking gun:

SELECT eventtime, eventsource, eventname, sourceipaddress, useragent FROM cloudtrail_logs WHERE eventtime BETWEEN '2026-11-02T00:00:00Z' AND '2026-11-15T23:59:59Z' AND useridentity.sessionissuer.arn LIKE '%preview-service%' AND sourceipaddress NOT LIKE '10.%' AND sourceipaddress != 'AWS Internal' ORDER BY eventtime;Also check the preview service's own logs for any fetch whose connected IP landed in 169.254.0.0/16. If the fetcher doesn't log the resolved IP, that's a finding by itself.

Sources: AWS: instance metadata and user data, OWASP SSRF prevention cheat sheet, MITRE ATT&CK T1552.005

The service-side patch is about 40 lines. Open a code session on the repo and I'll write it, test it and file the PR.

Fix it. The preview service lives in this repo under services/preview. Make the fetcher unable to reach cloud metadata or internal networks, including through redirects. Add regression tests, run the suite, and open a PR referencing SEC-1042.

PR #481 is open on fix/ssrf-metadata-protection: 3 files changed, 104 insertions, 12 deletions.

// services/preview/src/fetcher.ts (before) export async function fetchPreview(rawUrl: string): Promise<Preview> { const res = await fetch(rawUrl, { redirect: 'follow' }); // follows anywhere if (!res.ok) throw new UpstreamError(res.status); return renderPreview(res); }Any URL goes in, the fetch follows every redirect, and nothing ever checks which IP the hostname resolved to.

// services/preview/src/net.ts (new) import ipaddr from 'ipaddr.js'; import dns from 'node:dns/promises'; const BLOCKED_RANGES = [ '0.0.0.0/8', '10.0.0.0/8', '127.0.0.0/8', '169.254.0.0/16', '172.16.0.0/12', '192.168.0.0/16', '::/128', '::1/128', 'fc00::/7', 'fe80::/10', ].map((cidr) => ipaddr.parseCIDR(cidr)); export async function assertSafeTarget(hostname: string): Promise<string> { const { address } = await dns.lookup(hostname); const parsed = ipaddr.parse(address); if (BLOCKED_RANGES.some((range) => parsed.match(range))) { throw new UnsafeTargetError(hostname, address); } return address; }TypeScript// services/preview/src/fetcher.ts (after) import { assertSafeTarget, parseHttpUrl, fetchPinned } from './net'; const MAX_REDIRECTS = 3; export async function fetchPreview(rawUrl: string): Promise<Preview> { let target = parseHttpUrl(rawUrl); // http(s) only, no embedded credentials for (let hop = 0; hop <= MAX_REDIRECTS; hop++) { const ip = await assertSafeTarget(target.hostname); // revalidated every hop // connects to the IP we just validated, so a rebinding DNS can't swap it const res = await fetchPinned(target, ip, { redirect: 'manual' }); if (res.status < 300 || res.status >= 400) return renderPreview(res); target = parseHttpUrl(res.headers.get('location'), target.origin); } throw new TooManyRedirectsError(); }Regression tests TypeScript// services/preview/test/fetcher.test.ts (excerpt) it('refuses the EC2 metadata endpoint', async () => { await expect(fetchPreview('http://169.254.169.254/latest/meta-data/')) .rejects.toThrow(UnsafeTargetError); }); it('refuses localhost and private ranges', async () => { await expect(fetchPreview('http://localhost:8080/debug')).rejects.toThrow(UnsafeTargetError); await expect(fetchPreview('http://10.0.4.12/')).rejects.toThrow(UnsafeTargetError); }); it('follows no redirect into an internal network', async () => { server.enqueueRedirect('http://10.0.4.12/'); await expect(fetchPreview('https://cdn.example/banner.png')) .rejects.toThrow(UnsafeTargetError); }); it('pins the validated IP so rebinding DNS cannot redirect the connection', async () => { dnsMock.lookupReturnsOnce('203.0.113.7').thenReturns('10.0.9.9'); server.enqueuePng(); await fetchPreview('https://rebind.example/banner.png'); expect(server.lastConnectedIp()).toBe('203.0.113.7'); }); it('still renders allowed public URLs', async () => { server.enqueuePng(); const preview = await fetchPreview('https://cdn.example/banner.png'); expect(preview.mimeType).toBe('image/png'); });Pull request fix(preview): block SSRF to cloud metadata and internal networks

## Summary The preview fetcher followed redirects without checking where they pointed, so a user-supplied URL could reach the EC2 metadata endpoint and return the instance role's temporary credentials. Confirmed by the red team as SEC-1042. - Resolve each hostname and reject loopback, RFC 1918, link-local and the IPv6 equivalents before connecting. - Follow redirects manually and revalidate every hop. - Pin the connection to the validated IP so DNS rebinding cannot swap it between check and connect. Fixes SEC-1042. ## Risk Validation only touches the fetch path. Allowed public previews behave the same as before. If a legitimate target gets blocked, it fails loudly with UnsafeTargetError instead of silently changing behavior. ## Testing - 8 new regression tests in services/preview/test/fetcher.test.ts - npm test: 61 passed, typecheck clean - Verified by hand: metadata endpoint, localhost, 10/8 direct, redirect into 169.254.169.254, double-resolution rebinding attempt ## Rollback Revert and redeploy. No schema or config change. ## Out of scope - IMDSv2 enforcement fleet-wide, tracked as SEC-1043 - Scoping down the preview IAM role, tracked as SEC-1044 Available on

Think through, draft, and deliver finished work you can trust from a single conversation. Describe the outcome you need and Vibe gets you there.

Vibe writes, tests, and deploys across your codebase, while your developers stay on architecture and business logic.

Build and deploy AI agents that route, resolve, and complete work across your systems. Grounded in the knowledge and tools your teams already use.

Customize every layer: models fine-tuned on your data, agents that sharpen with use, and full data residency in any cloud or datacenter. Your intelligence stays yours.

Start free. Scale from personal projects to enterprise-grade deployments with full data residency.

Your personal AI agent for everyday tasks.

Full access to Vibe for all-day coding and long-running tasks.

Subject to fair usage limits and Mistral's Terms of Service.

Secure, collaborative workspace for teams building with AI.

Subject to fair usage limits and Mistral's Terms of Service.

Private deployments powered by custom models, UI, and tools.

Get briefed on what you missed across email, chat, calendar, and internal knowledge in a single run.

Upload spreadsheets or connect databases to spot patterns, flag anomalies, and extract the signals you need.

Search across the web, internal docs, and connected tools to compile sourced analysis on focused topics.

Generate PDFs, board decks, strategic briefs, RFP responses, PRDs, reports, and more from your research and data.

Build one-page briefs with attendee context, recent news, and talking points pulled from your knowledge sources.

Draft emails, updates, and announcements from internal context.

Route data across tools, trigger actions, and complete multi-step processes.

Handle document processing, contract reviews, candidate screening, and more, with human checkpoints where needed.

Package workflows into reusable agents, or set tasks to run on a trigger.

Scaffold multi-file features with tests, types, and documentation from single prompts.

Produce unit and integration tests matched to your existing patterns and frameworks.

Async agents write, test, and open PRs while your team is offline.

Reason across services, APIs, and modules so every change is fully informed.

Write code that matches your team's patterns, libraries, and standards from day one.

Use context from GitHub, GitLab, Jira, project boards, and your business context to inform every coding decision.

Move legacy codebases to new languages and architectures while preserving functionality and domain knowledge.

Execute codebase upgrades, monolith-to-services shifts, and database migrations with staged cutovers and verification.

Bulk-update libraries, resolve breaking changes, and validate compatibility across your repo.

Vibe is Mistral's AI chat assistant and agent for work and code. It combines an AI chat assistant (Vibe for work, formerly Le Chat) and an AI coding agent (Vibe for code) in a single product for individuals, teams, and enterprises.

Le Chat is now Vibe. All your conversations, settings, and plans carry over.

Get quick answers, search the web, and handle simple tasks. Upgrade to Pro for agents, long-horizon tasks, and all-day coding.

Yes. Vibe supports voice input powered by Voxtral.

Yes, Vibe integrates with 100+ tools including email, calendar, Slack, GitHub, Jira, and more through connectors and full MCP compatibility.

Install the CLI from your terminal, launch in VS Code, JetBrains or Zed via ACP, or launch coding tasks directly in Vibe with remote agents and teleport back to the CLI to continue.

Can I deploy Vibe on my own infrastructure?

Enterprise customers can deploy Vibe on-premises, in a private cloud, or on Mistral Cloud with full data residency.

Fine-tuning is available for enterprise deployments through Mistral Forge.
