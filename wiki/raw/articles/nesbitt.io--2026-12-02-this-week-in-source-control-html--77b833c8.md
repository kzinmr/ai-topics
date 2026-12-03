---
title: "This Week in Source Control: 2 December 2026"
url: "https://nesbitt.io/2026/12/02/this-week-in-source-control.html"
fetched_at: 2026-12-03T10:00:45.332693+00:00
source: "nesbitt.io"
tags: [blog, raw]
---

# This Week in Source Control: 2 December 2026

Source: https://nesbitt.io/2026/12/02/this-week-in-source-control.html

This week’s version control and forge news, gathered from release feeds for source control clients and forges, the
Lobsters vcs tag
, Hacker News, and my boosts on
Mastodon
. Package management news is in the Saturday
This Week in Package Management
roundup.
Security
SAP
told dpa
(article in German) on 26 November that it had identified suspicious activities and taken measures to protect customers. According to an internal notice that dpa saw in part, the activity was found within GitHub, described there as SAP’s platform for developer productivity and software delivery, and employees were told to check whether they need to change credentials.
SAP said it has found no sign of unauthorised access to customers’ business data. Der Spiegel had reported the incident as a hacker attack, which SAP did not confirm.
Clients
Git v2.98.0-rc0
is the first preview of 2.98, described in its
release notes
as the antepenultimate release before Git 3.0. Changes include:
git history squash
combines a range of commits into one and replays any descendants on top.
git history
now signs the commits it rewrites when
commit.gpgSign
is set.
git blame
uses a
.git-blame-ignore-revs
file from the working tree as its default ignore list when one exists.
includeIf
can match on the machine’s hostname.
A
report
hook in
git receive-pack
runs after reference updates and can filter or modify the status report sent back to the client.
extensions.objectStorage
sets the object storage backend, as
extensions.refStorage
does for references.
A new
gitsecurityboundary(7)
page sets out the security boundaries Git enforces and the user’s responsibilities.
Git for Windows v2.56.1.windows.2
adds opt-in hardware-accelerated SHA-1 with collision detection. The default is the original C code. Setting
core.sha1dcBackend
to
accel
selects an accelerated C implementation, and
rust
a Rust one. Checking out repositories with large numbers of symbolic links is faster. In sandboxes that hide
sh.exe
,
git.exe
now prints an error message where it used to crash. The release bundles Git Credential Manager v3.1.0 and Bash v5.3.20.
delta 0.23.0
shows merge conflicts in the TUI and prints the blank lines between hunks. Under difftastic, a changed line appears once when the screen is too narrow for side-by-side view. The release fixes crashes and wrong-file staging and discarding for files with unusual names, and includes a
pull request
that adds publishing to PyPI.
GitHub Desktop 3.7.1
improves protection against revoked certificate authorities and updates Electron to v44.11.2. Commit-range and branch-comparison diffs now use Git’s built-in diff even when a
diff.external
tool is configured.
3.7.0
, whose multiple-account support was
covered last week
, also added an option to push automatically after a commit. Operations on selected files now match those filenames literally when a name contains wildcard or Git pathspec syntax.
Also out:
Mercurial 7.2.5
.
Clove
(
pierre-borckmans
) creates Git worktrees for coding agents with dependencies and dev shell already set up, plus local files such as
.env
. Clove stores a golden image, which is one worktree of the base branch with dependencies installed. Each new worktree is a copy-on-write clone of that image, registered as a regular Git worktree. On macOS each clone is an APFS disk image copied with one
clonefile
call, and on Linux a btrfs snapshot.
The author reports on the site that on a monorepo with about 35,000 files and 4,500 npm packages, setting up a plain
git worktree add
checkout took over a minute and 3.1 GB, against about a second and 6 MB for a clone. After each fetch or pull, a background service reruns the setup steps whose inputs changed and updates the golden image. Clove is MIT licensed and ships a desktop app alongside its CLI and TUI.
jjack
(David Crespo) is a CLI and TypeScript library for managing stacks of GitHub pull requests from jj. It began as a port of the
native-stacks
branch of jj-spr. When a change lower in a stack is edited, jjack adds a commit to that pull request’s branch and merge commits to the branches above it, so every branch is updated with an ordinary push and reviewers see the update as new commits.
Pull requests can be listed in a JSON stack file, where one entry can cover several changes, and jjack registers them as a native GitHub stack. A
comparison document
covers jj-spr, jj-ryu and jj-stack. Crespo writes in the README that the code was written entirely by LLMs and is unread by its author, and recommends one of those three to people looking for a stack tool.
In
Source Control From Hell
, Alex Kotliarskyi describes the process at a first job building a Delphi help desk application. Developers uploaded changes to a shared folder on a Windows server and described them by hand in a ticket, and the tech lead copied them into an integration folder. Anyone about to upload announced it aloud to the room.
Kotliarskyi wrote a FAR Manager plugin that locked the folder, then found Git in 2009 and proposed it to the tech lead, who turned it down.
Forges
From 1 February 2027 GitHub will
reject OAuth authorisation requests
whose redirect URI contains a URL fragment, for OAuth apps and GitHub Apps alike. A fragment can be used to intercept an authorisation code or token during a redirect. Until then, affected apps show a warning in their settings and a caution message to users signing in. GitHub Enterprise Server is unaffected.
GitHub secret scanning’s
slack_incoming_webhook_url
detector
now matches only
URLs in Slack’s incoming-webhook format.
Meet the Gitea Core Team
(bircni, delvh and TheFox0x7, Gitea Blog) gives Gitea’s roles new names: maintainers become collaborators, mergers become maintainers, and the Technical Oversight Committee becomes the Gitea Core Team. The Core Team has the committee’s composition, with three seats elected by the community and three appointed by the Gitea company. Collaborator status lapses after three months without activity, counted from 1 December, and is restored on request.
The three community members, elected in June after a 6:6 tie settled by random draw, have had their terms extended from 31 December 2026 to 31 December 2027 in place of a winter election. A seven-day poll of the other collaborators and maintainers returned 6 votes for extending the terms, 2 for holding the election and 4 with no preference.
BugStage
is a self-hosted Git web server and discussion board for open source projects with a single maintainer, from the author of PocketBase. Contributions go through discussions in place of pull requests: contributors paste code into a thread or upload a patch file made with
git diff
.
Guests and regular users get read-only Git access over HTTPS, and the maintainer alone can write, over SSH. Users can subscribe to project events such as new releases and security fixes. There is no built-in CI, and build and release flows are scripted through PocketBase’s server-side hooks and Web APIs.
Git operations run through
go-git
, and the author reports that a full clone of PocketBase, with more than 2,500 commits and 290 tags, takes around 5 minutes, or about 3 seconds with
--depth=1
. The author runs an instance at
ganigeorgiev.com
and
moved PocketBase’s repository
to it on 26 October, with no GitHub mirror.
In a
Mastodon thread
responding to my post
The Contributor Pledge
, mhoye proposes reversing who starts a contribution. Forks would periodically publish their fixes and additions to upstream in a searchable, browsable form, and upstream would cherry-pick patches and start the discussion. mhoye argues that pull requests make the contributor the one who starts each exchange, and links that to maintainer burnout from AI-generated contributions.
Send links for next week to
@
[email protected]
.
