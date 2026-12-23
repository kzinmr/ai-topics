---
title: "The shared component system for software factories"
source: "Warp Blog"
url: "https://www.warp.dev/blog/shared-factory-components"
scraped: "2026-12-23T06:01:01.323359+00:00"
lastmod: "2026-12-21T20:39:34.000Z"
type: "sitemap"
---

# The shared component system for software factories

**Source**: [https://www.warp.dev/blog/shared-factory-components](https://www.warp.dev/blog/shared-factory-components)

Company
The shared component system for software factories
December 22, 2026
Today, we’re extending the
Open Factory Spec
with
Shared Factory Components
. Building on our initial release of Warp-maintained blueprints and workers, individuals and organizations can now publish and maintain their own reusable, versioned factory infrastructure.
A software factory encodes an organization’s engineering knowledge: how work is planned, how agents operate, how software is reviewed, and how quality is measured.
As more teams adopt factories, improvements to that knowledge should benefit the broader organization. A better review worker, a more effective model routing strategy, or a refined development blueprint becomes more valuable with every factory that uses it.
A shared foundation for your factories
Our
initial Factory Components release
introduced Warp-hosted blueprints and workers, allowing teams to inherit improvements from Warp.
Shared Factory Components brings that same approach to components you maintain. You can publish blueprints, settings, workers, runners, routers, automations, scorers, and skills in your GitHub, GitLab, or Azure DevOps repositories.
Blueprints
extends
blueprints/
<name>/
blueprint.yaml
Full workflows or reusable sub-stages, with slots, staffing, gates, and
warp/...
bases.
Settings
extends
settings/
<name>.yaml
Shared
factory.yaml
defaults: MCP servers, hooks, cloud providers, and network policy.
Workers
direct / extends
workers/
<name>/
worker.md
Shared personas with an inherited prompt and defaults, plus local overrides.
Runners
direct / extends
runners/
<name>.yaml
Docker images, OS shapes, and compute profiles.
Routers
direct / extends
routers/
<name>.yaml
Custom model routers, referenced as
router:<label>/<slug>
.
Automations
direct / extends
automations/
<name>/
automation.md
Scheduled or event-driven workflows. Local extensions replace them in place.
Scorers
direct / extends
scorers/
<name>.yaml
Evaluation rubrics and passing thresholds.
Skills
direct
skills/
<name>/
SKILL.md
Shared skills, checked out at the import’s pinned commit.
Direct:
imported workers, runners, routers, automations, and scorers appear automatically as
@<label>/<name>
.
Extends:
blueprints and settings apply only when a factory opts in with
extends
.
A platform team might maintain a development blueprint, security review worker, and evaluation criteria used across the organization. When that team improves a component, factories referencing it can inherit the update.
Rather than replicating changes across independent configurations, teams can invest in a shared foundation whose benefits grow with adoption.
Shared components
Review worker · updated
Review worker
Triage worker
Foreman
Platform factory
Backend factory
iOS factory
Payments factory
Shared components
Review worker · updated
Review worker
Triage worker
Foreman
Platform factory
Backend factory
iOS factory
Payments factory
One improvement → every factory using it
Reuse without giving up control
Teams can also extend and customize shared factory components for their own work. Today, we support extending
the factory blueprint
to define new stages of work, and
factory workers
to configure the agents themselves (e.g. model selections,
runners
, and available tools).
For example, a mobile development team might reuse a shared engineering pipeline with their backend team, extending it to use a macOS runner for testing and add new factory stages for end-to-end iOS verification.
Teams can
import individual components or group related definitions into bundles
, giving new factories a maintained starting point.
Each factory also controls how it receives updates:
Track a branch
to inherit changes as that branch is updated.
Pin to a tag or commit
to adopt updates on its own schedule.
A platform team can evaluate changes in a few factories before promoting them to a release branch used across the organization.
Backend factory
iOS factory
Shared worker
Linux runner
Shared worker
Mac runner
iOS testing instructions
Shared worker · updated
Backend factory
Shared worker
Linux runner
iOS factory
Shared worker
Mac runner
iOS testing instructions
Shared worker · updated
Shared improvements, local customizations
Make every improvement compound
Shared Factory Components gives engineering teams a way to turn local discoveries into organizational improvements.
A lesson captured as a skill can help other teams. A better routing strategy can improve model selection across factories. A refined blueprint can improve existing workflows and give new teams a stronger starting point.
Every new factory can build on what your organization has learned. Every shared improvement should benefit more of the organization.
Start building your shared component library
and make every factory improvement go further.
Start your software factory
Book a demo and we’ll walk you through the workflows that map to your stack.
Get Started
Related articles
Dec 10, 2026
|
Company
7
min
Introducing the Open Factory Spec: An open specification for software factories
7
min
Dec 2, 2026
|
Company
15
min
The next hard problems in software engineering
15
min
Nov 19, 2026
|
Company
2
min
Introducing Warp Learn: Build your first software factory
2
min
Nov 4, 2026
|
Company
1
min
Updated GPG Signing key for Warp Linux Releases
1
min
Oct 3, 2026
|
Company
1
min
Build the factory. Let it run. Go kayaking.
1
min
View all articles
