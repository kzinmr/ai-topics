---
title: "I Already Had tmux"
url: "https://it-notes.dragas.net/2026/12/28/i-already-had-tmux/"
fetched_at: 2026-12-28T10:13:04.086361+00:00
source: "it-notes.dragas.net"
tags: [blog, raw]
---

# I Already Had tmux

Source: https://it-notes.dragas.net/2026/12/28/i-already-had-tmux/

When FreeBSD became my daily system, I used to leave KDE compiling at night. The laptop was about a metre from where I slept. I wrote about this in
I Solve Problems
, though I don't think I gave the fan enough credit. It was, in its own way, a notification system.
Nowadays the machine doing the compilation can be in another country, and the laptop on my desk is only how I get to it. I can close the lid, go and do something else, and come back to the same terminal. This is how I tend to use tmux: I give the session a name, detach, and attach again later. For a long time that was about all I needed, or thought I needed. Then there are the occasions when I don't actually want to go back into the terminal. I just want to see what happened while I was away, preferably without finding out by typing into it. And I already had tmux.
A window for the build
Suppose I'm in the source directory on the build machine. I can give the session and its first window names that tell me something when I see them later. Here I've used
build
for the session and
compile
for the window. They're not terribly original names, but they are more useful to me than three sessions called 0, 1 and 2, especially when I was the one who opened them and still can't remember which is which.
tmux new-session -d -s build -n compile -c "$PWD"
tmux set-option -w -t build:compile remain-on-exit on
tmux respawn-pane -k -t build:compile.0 -c "$PWD" make
The first command starts an ordinary shell in a detached session. I set
remain-on-exit
before starting the build, then replace that shell with
make
. The
-k
really does kill whatever was in the pane, which is fine for the empty shell I just made. It is not something I'd run against an old pane just to see what happens. This example also assumes the normal pane numbering, starting at zero; if your configuration says otherwise,
tmux list-panes -t build:compile
will show you the number.
After a while, from another shell on the same machine and as the same user:
tmux capture-pane -p -t build:compile.0 -S -80
tmux display-message -p -t build:compile.0 \
    'exited=#{pane_dead} status=#{pane_dead_status} signal=#{pane_dead_signal}'
The first command prints the pane, starting up to eighty lines back in its history. It doesn't send a keystroke or require me to attach. The second tells me whether the process in the pane has exited and, when there is an exit status, what it was. If
exited=1
but
status
is empty, look at
signal
. A process killed with SIGKILL, for example, has no normal exit status. On my tmux 3.8 the signal is shown as
kill
; elsewhere you may see the number,
9
. It doesn't tell me who or what killed the process, though.
I started
make
directly for a reason: if I run it at a shell prompt instead, a failed build returns me to the shell, and the pane itself is still very much alive. The blank space after the last compiler message is not an exit status, though it can be quite persuasive at half past eleven.
Keep the next bit
Sometimes the process is still going and I realise I should have saved its output. I can copy what is left in the pane history with
capture-pane
, but for the rest I can start a pipe:
tmux pipe-pane -t build:compile.0 'umask 077; cat >> ~/compile.log'
The file is on the build machine, not on the laptop where I happen to be sitting. This records new terminal output from that point, including any escape sequences the program writes; it doesn't go back and fetch the lines that were already on the screen. If the command is still going and I've collected enough,
tmux pipe-pane -t build:compile.0
closes the pipe. I use a fresh filename when I want a separate log for a run, and if I need a complete record I arrange the logging before I start. tmux can't find the beginning of a build I didn't ask it to keep.
What if I open another terminal?
I used to find this rather annoying. If I attach to the same session twice and change windows in one client, the other client changes with it. Sometimes that is exactly what I want. Sometimes I want to leave the compilation on the large screen and look at notes from the smaller one. In that case I can make another session in the same group:
tmux new-window -d -t build -n notes
tmux new-session -d -s build-view -t build
tmux select-window -t build:compile
tmux select-window -t build-view:notes
I can attach to
build
from one terminal and to
build-view
from the other. The windows are shared, so the build is the very same process, and closing a shared window closes it for both. The current window is chosen separately in each session. I can leave the build where I can see it without having to leave both terminals there.
When I've finished,
tmux kill-session -t build
closes the session. If there are no other sessions linked to its windows, that also gets rid of the pane I kept with
remain-on-exit
. If
build-view
still exists, the shared windows remain there and any running build continues. I can close that session with
tmux kill-session -t build-view
when I no longer need it. I only close the last session when the build is done.
There's more in
the OpenBSD tmux manual
, although
man tmux
on your own machine is the one to read for your installed version. These are the bits I'd miss first. A detached session still depends on the remote machine and its tmux server staying up; it isn't a service supervisor, and it won't save the scrollback across a reboot. I still like leaving a machine compiling something overnight because I want to know whether it works. I'm glad the machine no longer has to be a metre from the bed.
