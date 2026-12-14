---
title: "Bullying works"
url: "https://xeiaso.net/blog/2026/bullying-works/"
fetched_at: 2026-12-14T10:15:30.852208+00:00
source: "xeiaso.net"
tags: [blog, raw]
---

# Bullying works

Source: https://xeiaso.net/blog/2026/bullying-works/

Bullying works
Published on
2026-12-13
, 944 words, 4 minutes to read
Turns out you can in fact limit Google Chrome to 16Gi of ram with systemd slices
I'm running into a problem fairly constantly when I'm doing raiding: my tower keeps running out of memory, causing it to swap thrash, which makes every process on the system hang for no reason, which makes me have to hard shutdown the machine, which makes me get kicked from the party for being AFK because my motherboard is terrible and doesn't save all the memory training settings on reboot.
Cadey
Has this ever happened to you? Has this
ever
happened to you?
I realize this is fairly self-inflicted but it's made me wonder if there's an easy way to bully Chrome and VS Code into not drinking up all the ram like 128Gi of it isn't CA$5000. Out of desperation, I tried to summon summon the
XKCD 386 effect
by posting to Bluesky/Mastodon:
why is KDE so shit that you can't set a hard ram limit on chrome
— Xe (
@xeiaso.net
)
December 7, 2026 at 2:26 PM
That cry to the void didn't work. Turns out there is an answer, and it is
systemd slices
. They let you use the power of kernel control groups to bully processes into playing fair by force.
Numa
Shove that nerd into its corner like you're shoving it into a locker so it
can't break free and summon Bahamut or something ridiculous like that.
What are systemd slices?
Slices are parent objects for services (eg: sshd/httpd) or scopes (manually started programs managed by systemd). A slice can set a few useful things that helps you constrain ram usage:
The amount of memory a process group can use (
MemoryMax
)
The amount of swap a process group can use (
MemorySwapMax
)
The amount of CPU a process group can use (
CPUQuota
)
Which CPU cores a process group can use (
AllowedCPUs
)
If you're using KDE or Gnome, every app you launch has already been constrained to its own slice without you even knowing:
$ cat /proc/self/cgroup
0::/user.slice/user-1000.slice/user@1000.service/app.slice/app-ghostty-surface-transient-135679.scope
So if you want to limit VS Code to only using 16Gi of ram at most, pin it to up to 12 CPU cores, and don't allow it to swap so you can't infinitely swap thrash:
# ~/.config/systemd/user/app-vscodelimit.slice
[
Slice
]
MemoryHigh
=
14G
MemoryMax
=
16G
MemorySwapMax
=
0
CPUQuota
=
1200%
AllowedCPUs
=
1,2,3,4,5,6,7,8,9,10,11,12
To install it: drop that
.slice
file into
~/.config/systemd/user/app-vscodelimit.slice
and run:
systemctl --user daemon-reload
Then to use them in KDE, you need to make a wrapper script that starts the app process in the right slice using
systemd-run
:
#!/bin/sh
# ~/.local/bin/launch-memory-limited
set
-euo
pipefail
case
"
$1
"
in
/usr/bin/google-chrome-stable
)
slice
=
chromelimit
;
id
=
com.google.Chrome
;
;
/usr/share/code/code
)
slice
=
vscodelimit
;
id
=
com.microsoft.VSCode
;
;
*
)
exit
2
;
;
esac
exec
/usr/bin/systemd-run
--user
--scope
--quiet
--collect
--slice
=
"app-
$slice
.slice"
--unit
=
"app-
$id
-
$$
.scope"
--
"
$@
"
And then create
.desktop
launchers that the wrapper script:
long code block
# ~/.local/share/applications/com.microsoft.VSCode.desktop
[
Desktop Entry
]
Name
=
Visual Studio Code
Comment
=
Code Editing. Redefined.
GenericName
=
Text Editor
Exec
=
/home/xe/.local/bin/launch-memory-limited /usr/share/code/code %F
Icon
=
vscode
Type
=
Application
StartupNotify
=
false
StartupWMClass
=
com.microsoft.VSCode
Categories
=
TextEditor;Development;IDE;
MimeType
=
application/x-code-workspace;
Actions
=
new-empty-window;
Keywords
=
vscode;
[
Desktop Action new-empty-window
]
Name
=
New Empty Window
Name[cs]
=
Nové prázdné okno
Name[de]
=
Neues leeres Fenster
Name[es]
=
Nueva ventana vacía
Name[fr]
=
Nouvelle fenêtre vide
Name[it]
=
Nuova finestra vuota
Name[ja]
=
新しい空のウィンドウ
Name[ko]
=
새 빈 창
Name[ru]
=
Новое пустое окно
Name[zh_CN]
=
新建空窗口
Name[zh_TW]
=
開新空視窗
Exec
=
/home/xe/.local/bin/launch-memory-limited /usr/share/code/code --new-window %F
Icon
=
vscode
And then drag that
.desktop
launcher to your superbar. Once that is done, voila! You have successfully bullied Chrome or VS Code into only using as much ram as you have allocated.
If processes end up using more than they're allowed to, the kernel notices it's over the limit and invokes the oom killer. This means that your Chrome / VS Code instances suddenly deciding to drink oodles of ram for no reason don't result in you getting swap thrashing while you are fighting raid bosses. They just get killed so you can become a legend.
[image or embed]
— Xe (
@xeiaso.net
)
December 7, 2026 at 10:12 PM
Share
Facts and circumstances may have changed since publication. Please contact me before jumping to conclusions if something seems wrong or unclear.
Tags:
