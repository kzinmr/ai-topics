---
title: "Introducing Claude Explore + Profiles"
type: article
source: https://x.com/claudeai/status/2130738235211129256
author: Anthropic (Claude AI)
published: 2026-12-10
retrieved: 2026-12-11
captured_by: x-accounts-scan
related_raw: raw/articles/2026-12-10_anthropic_explore-artifact-app-store.md
---

# Introducing Claude Explore + Profiles

**Capture note**: this file preserves the *announcement tweet text* as posted from
@claudeai. The full product write-up is already archived verbatim at
`raw/articles/2026-12-10_anthropic_explore-artifact-app-store.md` (scraped by the
HN/trending pipeline on 2026-12-11 from claude.com/resources/articles/explore-artifacts,
HN item 50829443). This file exists so the announcement's own framing — the official
account's words, not the marketing article's — is on file alongside the deep write-up.

## Announcement (root tweet, @claudeai, 2026-12-10)

> Introducing Explore, a new page in Claude for finding artifacts people share and
> making your own version.
>
> Companies on Team and Enterprise plans get their own Explore page, and anyone can
> browse a public one.
>
> In beta on web and desktop.

Tweet: https://x.com/claudeai/status/2130738235211129256 (video attachment).

## Amplification (@addyosmani, 2026-12-10, quoted the root)

> Today we released Claude Explore + Profiles! You can now browse community
> artifacts, remix them into your own versions and feature your favorite builds on
> your profile. Here's mine: https://claude.ai/u/addy

Osmani's framing adds the **"Profiles"** half of the launch — public `claude.ai/u/<username>`
pages where creators feature builds. His own profile showed **6 artifacts** at scan time.

## Key facts (from the full write-up, see related_raw)

- **Explore** = a discovery page for artifacts people share. `claude.ai/explore`; on Team/Enterprise it's a sidebar entry scoped to your org.
- Two tiers of page: **org-scoped** Explore (Team/Enterprise) and a hand-curated **public** Explore.
- **"Make your own"** = private copy you then customize with Claude (no coding required, Claude account needed).
- **Admin controls**: on by default for Team; **off by default on Enterprise** until an owner enables it; not available to HIPAA-ready orgs; **public page and public profiles unavailable in the EU/UK**.
- **Profiles**: Ultra users can claim a **permanent username** (`claude.ai/u/<name>`) and make a public profile. Team/Enterprise profiles cannot be made public.
- **Sharing caveat**: remixing an artifact can inherit the original's files and any saved data the remixer can already see. Unverified third-party artifacts — check what an artifact can access before connecting accounts.
- Featured public artifacts at launch: a team signable card (Felix Rieseberg, Anthropic) and **Kudos Garden** (creator Kevin Ngo).
- Enterprise proof point: **Klaviyo** teams made **7,000+ artifacts** in 2026 (Black Friday/Cyber Monday dashboards, internal calculators, escalation playbooks).

## Why it matters

Explore + Profiles turns artifacts from private one-offs into a **shared, remixable
layer** — the same discovery-then-fork dynamic that defines component registries and
app marketplaces, applied to prompt-authored software. It extends Anthropic's
November "artifacts installable as Mac/Windows desktop apps" step (see
`entities/anthropic` → Artifacts installable as desktop apps / Claude Apps anatomy)
toward a pseudo-App-Store distribution model, and it is the product surface where
the wiki's "artifact as the unit of shareable software" thesis becomes a social feed.
