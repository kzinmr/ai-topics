---
title: "This Week in Package Management: 26 December 2026"
url: "https://nesbitt.io/2026/12/26/this-week-in-package-management.html"
fetched_at: 2026-12-27T10:00:38.958569+00:00
source: "nesbitt.io"
tags: [blog, raw]
---

# This Week in Package Management: 26 December 2026

Source: https://nesbitt.io/2026/12/26/this-week-in-package-management.html

This week’s package management news, gathered from the
package manager OPML feed collection
, my posts and boosts on
Mastodon
, and anything people sent me. Version control and forge news is in the Wednesday
This Week in Source Control
roundup.
Security
Google’s security team
found a backdoor in Debian’s anacron package
during an audit of Debian packages. Versions 2.3-46 to 2.3-53 run a 4KB file from
/tmp
as root when its SHA-256 matches a hash hidden in an error message string. The code was added in a December 2025 commit that introduced hash checking for anacron files, as the fix for a bug the commit’s author had reported.
The backdoor, tracked as
CVE-2026-159651
, was in Debian testing and unstable and in Ubuntu 26.10. Debian stable and oldstable have versions older than 2.3-46, the first with the code. The Debian Security Team
uploaded 2.3-53.1
on 24 December, which reverts the commit.
A Node.js release signing key
was revoked on 9 December
after malware ran on the machine where its encrypted private key was stored.
mise 2026.12.17
pins the
SHASUMS256.txt
hashes of the 21 Node.js releases that key signed, and accepts its signatures on those releases only.
pnpm 12.31.0
updates its embedded copy of the Node.js release keys.
Bundler 4.1.4
and
4.0.26
fix
GHSA-f5cg-m332-p2w3
, rated low. A compromised gem source could list the same version twice in its index, first with the checksum recorded in
Gemfile.lock
and then with another. Bundler from 2.5.1 onwards replaced the locked checksum with the second one and installed the gem that matched it. The fixed releases compare the second checksum with the locked one and abort the install when they differ.
OpenTofu 1.13.13
and
1.12.15
fix
GHSA-3mc8-9hxh-qf8w
, a bypass of the fix in last week’s releases. Symlinks and specific filesystem paths in a module source got around the new limits on file-reading functions during
tofu init
. OpenTofu now resolves all symlinks while parsing module sources.
The Go checksum database’s transparency log
is now signed with ML-DSA-44
as well as Ed25519, write Filippo Valsorda and Neal Patel on the Go Blog. From Go 1.26.12 and 1.27.5,
cmd/go
verifies both signatures when it downloads modules. They recommend upgrading local toolchains and any CI system that fetches
go.sum
lines for new or updated dependencies.
Redis replaced the signing keys for its APT and RPM repositories after an attacker used stolen GitHub tokens to run malicious workflows in its internal repositories. The details are in
Wednesday’s source control roundup
.
Releases
Homebrew 7.0.22
verifies a bottle’s Sigstore attestation
from a bundle published beside the bottle on GitHub Packages. Verification runs in Ruby and needs no GitHub token or
gh
install, and a bottle is extracted only after it passes. The release also
removes the lookup through GitHub’s attestation API
. Setting
HOMEBREW_VERIFY_ATTESTATIONS
turns verification on.
pnpm 12.31.0
resolves
pnpm fetch --filter
selectors from
pnpm-lock.yaml
, so a Docker build can fetch a project’s dependencies after copying only the lockfile.
minimumReleaseAge
now applies to every version the registry gives a publish time for. Previously one undated version in a package’s metadata turned the check off for the whole package.
pnpr 0.1.0-alpha.25
, pnpm’s registry server, requires a grant before it allows any access to a new hosted registry. It can also mirror GitHub releases and download servers such as the Node.js release server.
mise 2026.12.13 to 2026.12.17
adds an experimental
nix:
backend that installs Nix packages from binary caches into a private store, with signature and NAR-hash checks, on machines with no Nix install or daemon. mise
now accepts
a git commit or pull request ref for an
npm:
,
pypi:
or
pipx:
tool from trusted project configs only. Before, running an installed tool’s shim in an untrusted project installed and ran the commit its config named.
Rust 1.101.0
ships Cargo 0.102.0 and stabilises the
trim-paths
profile setting, which strips absolute paths such as the home directory from build outputs. Cargo now fetches git dependencies with the
git
CLI when it is installed, so fetches use the user’s SSH configuration and authentication.
asdf 0.20.3
accepts a version only as a single path segment
. A version such as
../../x
was previously joined onto the install and download paths, so asdf could read, create or delete directories outside its data directory. The release also
fixes shims
for a relative
path:
version in
.tool-versions
, which made a shim run an executable from the project in place of the tool’s.
Deno 2.9.10
runs the jsr CLI
for
deno publish
and
deno pack
, so JSR can change how packages are published between Deno releases. Deno downloads the CLI from its GitHub release, checks it against the release’s SHA-256 file and caches it.
Conan 2.36.0
adds a
conancenter
compatibility plugin, which lets a build with a newer
apple-clang
or
msvc
use ConanCenter binaries built with older versions of those compilers. The
conan audit
HTML report lists vulnerable packages first and can be filtered to show only those.
PDM 2.30.0
adds
pdm lock --check --strict
, which fails when the lock file was generated by a different version of PDM.
pipx 1.22.0
masks tokens and passwords in URL fragments, such as
#access_token=...
, in its logs and verbose output.
Also out:
Conda 26.11.1
,
RubyGems 4.1.3
,
sbt 2.1.4
,
NuGet Client 8.3.0.22
,
Gradle 9.10.0-M3
Articles
In
Semantic Versioning is Dead
, Mike Dalessio writes that Nokogiri will move to a date-based version number such as
v2026.12.31
after its next 1.19 security release. Fixes, features and dependency updates will be released from main as they merge, with no backports or maintained branches.
Dalessio’s examples are a rewritten CSS query parser held back as a breaking change, and libxml2 security fixes that Nokogiri is holding back because libxml2 2.14 and 2.15 also change parser behaviour. Dalessio plans the same change for Sqlite3, Loofah and Mechanize.
SBOMs for conda
(Daniel Bast and Jannis Leidel, conda blog) follows one conda-forge build of NumPy 1.26.4 from recipe to SBOM. The exported CycloneDX document includes the archive’s SHA-256 and its dependency on a specific BLAS build. The link to the upstream PyPI release is lost on the way. A recipe annotation that names it is stored in
info/about.json
, and exporters read the installed package records in
conda-meta
.
CEP 49, accepted in September, defines
pkg:conda
PURLs for conda builds, and two draft CEPs propose a recipe field for upstream PURLs and a way to carry it into package records. The post’s example uses the conda-sboms plugin through
conda export --format cyclonedx-json
.
In
Minifying Nix builds with partial evaluation
, Farid Zakaria records a package’s build and works back from its outputs to find the steps whose results are fixed by the platform and toolchain. Building
which
compiles the
./configure
probe file
conftest.c
fifty times for five C source files. With the probe results computed ahead of time,
which
and
ninja
built five to seven times faster with bit-identical outputs. Zakaria suggests shipping the precomputed results with a release’s source tarball.
Papers
Systematic Discovery and Exploitation of Implicit Execution Paths in Real-Time 3D Engines
(Argha Dhar et al., arXiv) studies what runs when Unity, Unreal Engine and Godot import or build a third-party package. The authors identify callbacks that a package can override and that the engine invokes automatically in the privileged editor context. They generate malicious packages from them that pass four classes of detection tools. Their IMPGuard tool reports security-sensitive capabilities reachable through these callbacks in 60 of 2,906 open source packages.
Software Supply Chain Cyberattacks: A Socio-Technical Instrument and a Pilot Dataset
(Michel Benaroch, Journal of Cybersecurity and Privacy) codes 273 attacks from 2003 to 2025 by where each entered, which trust relationship it subverted and how far it propagated. In the pilot data, attacks concentrate at informally governed stages of the supply chain. Severity tracks structural position and propagation depth more than how formally a stage is governed. Benaroch presents both patterns as hypotheses for testing on better data.
Watch this Space: Benchmarking Security Tools for AI Model Integration
(Xiang Guo et al., arXiv) tests 11 security tools on Hugging Face spaces covering 96 CVEs, 40 model-loading libraries and 13 model formats. Each vulnerable space is paired with one that has the same vulnerable dependency in a non-exploitable configuration. Tools with high recall frequently flag the non-exploitable spaces, and tools with high precision miss many of the exploitable ones.
Security Challenges and Malicious Skills in AI Agent Ecosystems
(Mahesh Kumar et al., arXiv) argues that signing, content hashing and provenance attestation bind trust to a fixed artifact, while an agent skill’s behaviour also depends on dependencies resolved later, instructions fetched remotely and state the skill writes itself. The OWASP Agentic Skills Top 10 skill format addresses two of the four attack mechanisms the authors describe, one with its integrity fields and one with its default-deny network allowlist.
S3C2 Summit 2026-02: Industry Secure Supply Chain Summit
(Ranindya Paramitha et al., arXiv) reports on a February meeting of industry practitioners organised by the NSF-backed Secure Software Supply Chain Center. The six topics were malicious commits, LLMs, end-of-life and abandoned components, vulnerable dependencies, build infrastructure and culture.
git-pkgs
I tagged 23 repos this week:
Send links for next week to
@
[email protected]
.
