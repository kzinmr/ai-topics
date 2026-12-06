---
title: "This Week in Package Management: 5 December 2026"
url: "https://nesbitt.io/2026/12/05/this-week-in-package-management.html"
fetched_at: 2026-12-06T10:00:59.050367+00:00
source: "nesbitt.io"
tags: [blog, raw]
---

# This Week in Package Management: 5 December 2026

Source: https://nesbitt.io/2026/12/05/this-week-in-package-management.html

This week’s package management news, gathered from the
package manager OPML feed collection
, my posts and boosts on
Mastodon
, and anything people sent me. Version control and forge news is in the Wednesday
This Week in Source Control
roundup.
Security
mise 2026.11.15 to 2026.12.3
removes the
ubi:
backend
, which downloaded and unpacked release binaries outside mise’s own hardened download code. It had been deprecated since 2026.4.0, and configs that use it need to switch to
github:
or
gitlab:
.
OpenTofu 1.13.11
and
1.12.13
fix SSH connections for provisioners, which checked a bastion host against
host_key
when
bastion_host_key
was the setting meant for it. Provider metadata downloads from a network mirror are now bounded by the
Content-Length
header.
pixi 0.86.0
fixes
GHSA-4mwr-4w2g-w948
, where pixi on Windows read a system config file that any user could create.
pixi lock --with-constraint
re-locks with an extra version constraint and minimal other changes, for moving off a dependency version named in an advisory.
Releases
pnpm 12.25.0 to 12.27.0
installs command-line tools from outside the npm registry.
pnpm add gh@aqua:cli/cli
installs a tool from its publisher’s release archives
using its aqua registry entry, and the
gh-release:owner/repo
protocol covers GitHub repositories with no aqua entry. The lockfile records the download and checksum for every platform the tool has a build for.
pnpm add -g crate:ripgrep@14
builds a Rust crate’s executables
with a toolchain kept in the pnpm store.
pnpm also rejects a tarball, git or directory dependency whose
package.json
has an invalid name. A name such as
[email protected]
(
could be read as a registry package entry in the lockfile and in
allowBuilds
. Lifecycle scripts now run with an absolute
/bin/sh
, so a dependency that ships a bin named
sh
cannot replace the shell that runs other packages’ scripts.
NixOS 26.11 “Zokor”
adds 8,486 packages to Nixpkgs, updates 23,965 and removes 3,098, with commits from 3,348 contributors. It gets security updates until 30 June 2027, and 26.05 gets them until 31 December.
The Maven team expects
Maven 4.0.0-rc-7
to be the last release candidate before 4.0.0 GA.
Harbor 2.16.0
replaces Redis with Valkey as the cache backend and ships arm64 builds alongside amd64. Proxy cache projects can pass OCI referrers API requests to the upstream registry and merge the results with local ones.
Conan 2.35.0
adds
self.requires("name/version", git="<org/repo_name>")
, which resolves a dependency directly against a GitHub repository with no Conan server involved.
PDM 2.29.8
reads lock targets, the platforms and Python versions a lockfile covers, from
tool.pdm.lock.targets
in
pyproject.toml
.
uv 0.13.11 to 0.13.13
stops a registry from requesting Sigstore signing credentials during trusted publishing, and redacts CloudFront and Google Cloud Storage signing credentials in logs and error messages. Preview features recorded in
uv.lock
must now be enabled before uv uses its resolution, including with
--frozen
.
Renovate 45.3.3 to 45.15.3
extracts and updates Bun catalogs
and
fetches changelogs
for dependencies whose source is in Azure DevOps repos. The
github-actions
manager
extracts the tools
that
taiki-e/install-action
installs.
cargo-semver-checks 0.52.0
adds 20 lints, seven that check for breaking changes by default and thirteen opt-in checks for API additions that a project wants a minor version bump for. It can also check procedural macro crates.
MacPorts 2.13.0 beta 1
adds BLAKE3 as a checksum type for distfiles and can extract zstd archives.
Also out:
Articles
An introduction to wheel variants for Python package maintainers
(Sara Sklenka, Astral) explains how to publish several builds of one release under PEPs 817, 825 and 850. Each wheel includes a
variant.json
listing properties such as
nvidia :: cuda_version_lower_bound :: 13.0
, and provider plugins report which values the host supports.
The installer keeps the wheels whose every declared feature has a supported value, then ranks them by namespace order. PEP 825 is provisionally accepted and PEP 850 is a draft. uv 0.13.8 and above has the selection logic behind the
wheel-variants
preview feature.
Rust, Post-Quantum Cryptography, and You
(Adam Harvey and Walter Pearce, Rust Foundation) responds to the NSA’s 2 December advisory to move to post-quantum cryptography. crates.io’s Fastly CDN services now use it, and cargo has defaulted to it since 1.89 on every platform except Windows. Trusted Publishing tokens from GitHub do not use it yet. rustls 0.23.48 always prefers post-quantum algorithms, and rustup 1.29.4 is planned to enable them by default.
Stop linking by symbol
(Farid Zakaria) describes storeld, a replacement for
ld.so
on Nix that keeps one base pointer per store path where ELF keeps one GOT slot per symbol, so the relocation work at startup scales with the number of libraries.
Software purpose built for Nix
(Farid Zakaria) argues that most of Nixpkgs runs through wrappers and patches written for a mutable filesystem. The
ansible
wrapper adds 78 site-packages directories to
sys.path
, and
jekyll --version
makes 8,167 failed file lookups, all for paths that were fixed at build time.
glob-parent v7
(gulp blog) is a rewrite on top of minimatch, the matcher Node.js uses internally, for a package downloaded 400 million times a week. The gulp team writes that funding has fallen from $2,000 to $200 a month over five years. They expect to be out of money by April 2027, about $15,000 short of finishing gulp v6.
Limited Maintenance in December
(Jens Oliver Meiert). He is limiting releases of his open source projects for the month to draw attention to underfunded maintainers, a reduced form of the no-maintenance month he proposed last year, and invites other maintainers to join in.
piwheels passed one billion wheel downloads
since 2017, after Ben Nuttall loaded missing records into the download database. It has also served over 75 million metadata files since April, and most downloads come from the Raspberry Pi 4 that hosts the main site.
Papers
Early Adoption, Use, and Maintenance of the Agent Package Manager in Open-Source Software
(Napasorn Lapprakobkit et al., arXiv) studies 126 GitHub repositories that use Microsoft’s Agent Package Manager. Of the 127 manifests that declare an APM dependency, 82 declare three or fewer, and 99 of the repositories did not modify any local agent files.
A Closer Look at the Quality of NPM Dataset for Malicious Code Detection
(Xuetao Li et al., arXiv) finds that in public datasets of malicious npm packages, 65.5% of samples on average are light variants of the same attack behaviour. On a deduplicated dataset built from five public ones, four published detection approaches lose up to 20% recall.
HEP Packaging Coordination: Distributing the HEP software ecosystem on conda-forge
(Matthew Feickert et al., arXiv) describes a community project that packages high energy physics software for conda-forge, including ROOT and the simulation and analysis tools around it. Builds cover Linux, macOS and Windows, with x86-64, ARM64 and ppc64le targets, and the authors present conda packages as a complement to CernVM-FS.
Elsewhere
npm added
Staged Publishing Plans
, which group staged versions of several packages into one batch released under a single 2FA approval. The approval is bound to the exact set of packages and versions shown. Before this, a monorepo release needed one challenge per package, and some packages could be live before the siblings they depend on.
The NixOS Steering Committee
re-established the Nixpkgs core team
with five new members: Grimmauld, Ma27, RaitoBezarius, reckenrode and winter. The committee asked the team to look at other ways of delegating commit access, including vouching, and at refinements to the Nixpkgs automation and AI policy.
Alpine Linux has enabled the apk 3 index format for edge and v3.25, Natanael Copa
says
. The line
v3 https://cdn.alpinelinux.org/v3.25 main community
in
/etc/apk/repositories
selects it.
The vlt.io registry
has an MCP server
at
mcp.vlt.io
. Clients sign in with OAuth and get the permissions of the user’s role, checked on every request. Creating tokens and changing billing are unavailable over MCP, and adding or removing a trusted publisher needs a second-factor confirmation through a one-time link.
Mend-hosted Renovate
will send its Maven Central lookups through a Mend-hosted Nexus proxy
, with enablement for all hosted users planned for 19 January 2027. Jamie Tanna’s announcement says Sonatype’s consumption limits for high-volume consumers were producing HTTP 429 errors for some users. Private dependency resolution and self-hosted Renovate are unaffected.
Copilot code review
can now check the packages a pull request adds or updates
against reviewed advisories in the GitHub Advisory Database, and against a built-in set of commonly allowed licences. Both scans are in public preview and off by default.
Packagist
served 9.21 billion installs in November
, 3.2 times as many as in November 2025. January to November 2026 came to 53.7 billion, 49% more than all of 2025.
Alpha-Omega’s Security Engineers in Residence programme now has a site at
seirs.dev
. It lists 26 engineers across 11 ecosystems, including PHP, Ruby, Rust, Perl/CPAN, Erlang/Elixir and JavaScript. The programme started in May 2026 with six-month engagements and has been renewed for six more. Volker Dusch
says
his PHP Foundation work is listed there.
Sebastian Bergmann
says
funding for his open source work, which includes PHPUnit, fell by roughly 20% in 2026 compared to 2025.
Applications are open for the
2027 Gem Fellowship
, Mike Perham’s $100,000 fund for Ruby open source projects. Last year it funded eight of more than 40 applicants with awards between $2,500 and $20,000.
PyPI Support Specialist Maria Ashna has resolved more than 2,600 account recovery requests, 380 PEP 541 requests and 310 upload limit requests in 2026,
according to the PSF
.
Achim Zeileis
is looking for a new maintainer
for the R package
tis
, which is about to be orphaned on CRAN because its maintainer cannot be contacted.
Josh Bressers
talked to Thomas Strömberg
on the Open Source Security podcast about Atomdrift, an open source malware scanner built on an ensemble of published ML models, one per file type, with LLM analysis as a second check.
git-pkgs
I tagged 15 repos this week:
Send links for next week to
@
[email protected]
.
