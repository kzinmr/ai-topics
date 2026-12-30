---
title: "Simple VM isolation for agents on macOS"
url: "https://rakhim.exotext.com/simple-vm-isolation-for-agents-on-macos"
fetched_at: 2026-12-30T10:00:30.533774+00:00
source: "rakhim.exotext.com"
tags: [blog, raw]
---

# Simple VM isolation for agents on macOS

Source: https://rakhim.exotext.com/simple-vm-isolation-for-agents-on-macos

I don't want ai agents anywhere near my SSH keys, personal files and everything else on my Mac. Looking around, people suggest various solutions like:
separate dev machine, local or in the cloud
full VM
docker sandboxes
trusting "auto" permissions
I just wanted something lightweight and ephemeral, so I settled on using
OrbStack
VMs.
orb create --isolated --mount ~/code ubuntu agent-box
This gives you a Linux VM that sees only
~/code
. I installed Claude Code, Codex and T3 Code inside, copied my git config, and thought I was done. There are problems though:
The VM could reach my Mac's localhost.
An isolated machine can still connect to servers on the Mac through
host.orb.internal
, including those that listen only on
localhost
. Every dev server, debugger and menu bar app with a local port can be reached. OrbStack documents this, but I didn't expect it from something called "isolated". The fix is one more flag:
--isolate-network
. The internet still works.
The VM could change code that my Mac runs.
For simplicity, I mounted
~/code
directly, so now an agent in the VM could edit something that my Mac host would run on the host (potentially). For example, git hooks, claude code hooks, whatever. No good way around it other than not mounting the directory and instead treating the VM as fully independent file system and clone git repos inside. For now I am mounting and taking this risk. I don't want to think about distributed systems.
I didn't want to do the setup by hand again, so now there is a script:
orbcage
.
git
clone
https://github.com/freetonik/orbcage
cd
orbcage
./orbcage up
It asks a few questions, then creates an isolated VM and installs the tools you picked, from: Claude Code, Codex, Antigravity CLI, Pi, T3 Code,
gh
. It takes about two minutes. There are three more commands:
login
signs you in to each service, now or later (via browser)
doctor
checks that the isolation works, for example by trying to reach a real port on your Mac
teardown
shows unpushed work, then deletes the VM
To get a shell, run
ssh NAME@orb
. Apps that support remote SSH hosts can use the same address, so the interface stays on the Mac while the agents work in the VM.
If you choose to install T3 code inside, the script will create a systemd user service, so the T3 instance will survive VM restarts.
Few caveats:
Network isolation works both ways: Mac can't open the VM's dev servers directly. Use a tunnel:
ssh -N -L 3000:localhost:3000 NAME@orb
.
codex login
expects the browser to come back to
localhost:1455
, so it needs a tunnel too. The script opens one. The device code login doesn't need it, but some ChatGPT workspaces don't allow device codes.
OrbStack's
Include
line in
~/.ssh/config
must stay above all
Host
blocks.
All OrbStack machines share one kernel, and OrbStack itself says they are not a full security boundary. Agents can still read any token you give them, and they can send data to the internet. Give them a GitHub token limited to a few repos, and protect your main branches.
