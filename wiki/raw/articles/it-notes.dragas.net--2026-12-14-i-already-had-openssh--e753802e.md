---
title: "I Already Had OpenSSH"
url: "https://it-notes.dragas.net/2026/12/14/i-already-had-openssh/"
fetched_at: 2026-12-14T10:10:48.509557+00:00
source: "it-notes.dragas.net"
tags: [blog, raw]
---

# I Already Had OpenSSH

Source: https://it-notes.dragas.net/2026/12/14/i-already-had-openssh/

Suppose there's a web interface on one of my servers, and I'm quite happy for it to listen on
127.0.0.1
. I need it from time to time, but that doesn't mean I want to put it behind another public hostname or open a port for it. I used to do that. Nowadays I wouldn't expose an occasional management interface just to save myself a command. I can log in, of course, but from the shell on the server I still can't use my browser on my workstation. In this case I don't even need a shell on the server. I just need SSH to carry the browser's connection.
It's a slightly odd way to start an article about the tool most of us use to log in to things, but it explains why I wanted to write it. I spend a fair amount of my working day in SSH sessions, on machines that have very little else in common. And then, when I need to move data, give someone temporary access or reach a service that deliberately isn't public, I sometimes find myself looking for another tool before checking whether the one I already have will do it.
About those paranoid people
There are periods when it feels as if half the job consists of finding out whether the latest advisory applies to something I run. Usually the answer is more complicated than the name of the software and the version number (which would at least make the job a bit quicker). This is one of the reasons I appreciate the work the OpenBSD team has been doing for years. In the
description of their security process
they explain why they fix things they consider wrong even when they can't demonstrate that anyone can exploit them. If you wait for that demonstration in every case, you don't have to spend quite as much time on code that, as far as anyone can tell, already works. You also leave it there. And these days there are bugs that are already being exploited when the rest of us first hear about them. I've heard that called a "minus-one-day" exploit, which is not an official category, but describes the feeling rather well.
OpenBSD's front page mentions
two remotely exploitable holes in the default install
. The words
default install
are important. It doesn't count everything that has ever been wrong with OpenBSD, let alone all the packages I might install on top of it. I could put that number beside the number of CVEs for Linux and get a very impressive-looking table, but I'd be comparing different things. The
Linux kernel's own documentation
explains why even a CVE assigned to the kernel may not apply to a particular system.
And no, OpenBSD hasn't avoided scrutiny. In
a study presented at ACM CCS
, researchers examined 25 OpenBSD programs that separate privileges and identified 81 issues at the interfaces between compartments. Those aren't 81 remote holes in a default installation; they're what the researchers found when they looked specifically at how programs communicate across a security boundary. The same paper notes that OpenBSD's decision to avoid shared memory between those compartments eliminates some whole classes of issues. Both observations are worth keeping.
There's a particular example I like. In July 2024, Qualys reported
regreSSHion
, a serious bug in Portable OpenSSH. When
OpenSSH 9.8 came out
, the release notes made a distinction that was easy to miss if you were only looking for a version number: OpenBSD was not vulnerable to that bug. Qualys traced this back to work done in 2001 that made the relevant logging path safe to call from a signal handler. Nobody in 2001 knew which regression someone would report in 2024. They did know what that piece of code ought to be allowed to do. For some of my clients, this was one more reason to ask me for OpenBSD setups. I talked about it in
I Solve Problems
, at EuroBSDCon 2024 and again at BSDCan 2025.
People sometimes called the OpenBSD developers paranoid. I never thought that was a good description. They knew what they were talking about and were willing to spend time on consequences that, at that point, the rest of us couldn't see. Anyway, there is another reason to be grateful to those people: they gave us a tool that can do the following.
Ten things I do without an interactive shell
The examples below assume that OpenSSH 10.6 is already installed on both ends, with the latest security fixes applied. It is the release series I would use for a new setup today: it has the hybrid post-quantum key exchange and supports the hybrid authentication key used below without relying on the earlier experimental format. On a Portable OpenSSH installation, that means
10.6p2 at the time of writing
. When I pass a command to
ssh
, the server normally runs it through the account's shell with
-c
; the point is that I don't have to sit at a remote prompt to run it.
That's how sshd executes the command
.
1. Open a web interface without making it public.
Back to the panel on the server. If it listens on port 8080 there, I can put it on 18080 on my own machine:
ssh -N -o ExitOnForwardFailure=yes \
    -L 127.0.0.1:18080:127.0.0.1:8080 ops@web.example.org
I can now point the browser at
http://127.0.0.1:18080/
. The first address is where my SSH client listens, the second is where the SSH server connects, and the two happen to have the same spelling. I specify the local address because I want my browser to get to the panel, not everyone else on my network. The forward lasts as long as that SSH connection.
ssh(1)
2. Do the same with a Unix socket.
Sometimes there isn't a TCP port on the server at all. Suppose an HTTP service listens on
/var/run/example/http.sock
and the SSH account is already allowed to talk to that socket. My browser doesn't need to learn anything about Unix sockets:
ssh -N -o ExitOnForwardFailure=yes \
    -L 127.0.0.1:18081:/var/run/example/http.sock ops@web.example.org
I use port 18081 locally. Nothing needs to listen on a new TCP port on the server, and I don't have to loosen the socket's permissions to make this work.
ssh(1)
3. Reach the jail, keeping the key on the workstation.
If the bastion can reach the jail but my workstation can't, I don't have to copy my private key to the bastion, or forward my agent, or log in twice by hand:
ssh -J ops@bastion.example.org admin@jail.internal.example.org uptime
Here the bastion provides the path, but the client still authenticates to the jail itself and checks its host key. It works just as well for a command as for a session, which is why I tend to put
ProxyJump
in the host's entry in
~/.ssh/config
once I need it more than once.
ssh_config(5)
4. Make several commands pay for one connection.
If I have several independent commands to run on the same host, I don't necessarily want a script of remote shell commands or a separate login for each one. The client can leave a connection around briefly:
Host reports
    HostName reports.example.org
    User ops
    ControlMaster auto
    ControlPath ~/.ssh/cm-%C
    ControlPersist 60s
After
ssh reports uptime
, another
ssh reports
command can reuse the connection. The socket belongs in a directory other users can't write to. If I want to close the master before the minute is up, I use
ssh -O exit reports
.
ssh_config(5)
5. Send ZFS data without putting it in a temporary file.
The part I like about this is that neither program needs to know much about the other. ZFS writes a stream to standard output, SSH carries it, and ZFS on the other end reads it. In Bash or zsh I'd also use
pipefail
so that a failure on the sending side doesn't get hidden by the pipeline:
set -o pipefail
zfs send tank/docs@copy | \
    ssh -T backup@backup.example.org zfs receive -u vault/incoming/docs
This example assumes a new destination dataset with a parent that already exists, and the permissions to send and receive. I don't add
-F
to make a receive work: if there is already something at the destination, I want to know what it is before I consider rolling it back.
-u
leaves the received filesystem unmounted.
OpenZFS: zfs receive
6. Give the backup key one job.
Putting a key on a server for an unattended backup doesn't mean it needs to be a general-purpose login key. With a dedicated account on the receiver, I start by generating a dedicated key:
ssh-keygen -t mldsa44-ed25519 -f ~/.ssh/backup_docs_mldsa44
A small detour here, because the names are easy to mix up.
ssh-mldsa44-ed25519
is a
hybrid signature
: it combines ordinary Ed25519 with ML-DSA-44, part of
NIST's post-quantum signature standard
. It isn't just a new name for
ssh-ed25519
. The
NSA advisory of 2 December 2026
asks operators of US National Security Systems to move sooner, but it doesn't announce a practical break of Ed25519. I wouldn't claim that one has been demonstrated. I would, however, use a hybrid key for a new example where both sides support it.
OpenSSH 10.6
enabled this form of the hybrid. Earlier experimental keys with
@openssh.com
need to be regenerated; don't just rename the type in the public key. If
ssh -Q key
only lists the experimental spelling, that's not the implementation I'm using below. This is separate from the key exchange, which protects the connection:
mlkem768x25519-sha256
is
OpenSSH's default preference since 10.0
. A hybrid login key doesn't change the key exchange or make an older server's host key post-quantum.
If I'm using a maintained version that doesn't recognise
mldsa44-ed25519
,
-t ed25519
is a classical alternative where the local policy permits it. The public-key line and the file names need to match the key I actually generated. For the certificate example below, an older server must also accept the CA's signature type; changing just the operator's key doesn't fix that. For file signing, the verifier has to trust the matching public key. None of that makes Ed25519 a post-quantum signature.
On the receiver, I take the contents of
backup_docs_mldsa44.pub
and prefix that line in the backup account's
authorized_keys
:
restrict,from="192.0.2.10",command="/usr/local/sbin/receive-docs" ssh-mldsa44-ed25519 <backup-public-key>
192.0.2.10
is a placeholder for the backup sender's address as seen by the receiver. I'd only use
from=
if that address is stable. The interesting bit is that I can use the same pipe as in the previous example: even if the client asks for
zfs receive
, the server runs
receive-docs
instead. The request is available in
SSH_ORIGINAL_COMMAND
, which this helper has no reason to interpret. The helper is installed by the administrator, reads the stream from standard input and receives it into a fixed dataset. The key is still sensitive and the account still needs the right ZFS permissions, but it doesn't give the backup job a general-purpose shell.
sshd(8),
authorized_keys
7. Give someone SFTP without giving them a terminal.
For a dedicated account that only needs to exchange files, I'd start with this in
sshd_config
:
Match User uploads
    ForceCommand internal-sftp
    DisableForwarding yes
    PermitTTY no
This doesn't confine the account to a directory by itself; normal filesystem permissions still apply. If the requirement is confinement, add a properly configured
ChrootDirectory
, with a root-owned chroot and a separate writable upload directory inside. I'd check the effective configuration and test a second session before touching my working admin connection.
sshd_config(5)
8. Lend access for an hour.
If the server already trusts an SSH user CA and accepts the intended principal, the administrator can sign somebody's public key for a maintenance window, instead of adding it to a list and hoping to remember to take it out. Here both the dedicated CA key and the operator key are hybrid keys generated with
-t mldsa44-ed25519
. For a Portable OpenSSH server accepting signatures from that CA, use
10.6p2 or a later release with hybrid CA support
:
ssh-keygen -s /secure/user_ca_mldsa44 -I maintenance-ticket \
    -n maintenance -V -5m:+1h operator_mldsa44.pub
The CA private key stays with the administrator. The server must be configured to accept the
maintenance
principal for the intended account. Expiry stops new logins with that certificate, but doesn't disconnect a session already in progress, which is an important distinction if the hour is supposed to mean exactly an hour.
ssh-keygen(1)
·
sshd_config(5)
9. Sign a file without connecting to anything.
For a release that already has a
SHA256SUMS
file, I can sign that manifest with a dedicated signing key. The reader needs an independently trusted public key in
allowed_signers
, associated here with the name
release@example.org
. The first line below is only for creating the signing key once; both the signer and the verifier need an implementation that recognises the hybrid key:
ssh-keygen -t mldsa44-ed25519 -f ~/.ssh/release_mldsa44
ssh-keygen -Y sign -f ~/.ssh/release_mldsa44 -n release SHA256SUMS
ssh-keygen -Y verify -f allowed_signers -I release@example.org \
    -n release -s SHA256SUMS.sig < SHA256SUMS
The signature authenticates the manifest. Checking the hashes in it is a separate step. This is probably my favourite example here, because there's no SSH server involved at all.
ssh-keygen(1)
10. Ask SSH what it is going to do, before it does it.
As soon as there are includes, jumps, a few aliases and more than one key, reading the config file from top to bottom is not always the fastest way to work out why one host behaves differently:
ssh -G reports | grep -E '^(hostname|user|port|proxyjump|identityfile|controlpath) '
This prints the effective client configuration without opening the SSH connection. If I'm on the server instead, I can ask the daemon which configuration it would use for a particular connection, including the
Match
rules from the SFTP example:
sudo sshd -T -C user=uploads,host=workstation.example.org,addr=192.0.2.10 \
    | grep -E '^(forcecommand|disableforwarding|permittty|chrootdirectory) '
Here
host
and
addr
describe the client. If the rules also use the server's listening address or port, provide
laddr
and
lport
as well. This tells me what the daemon configuration says, without trying a login. It doesn't tell me whether a particular key will be accepted or what restrictions are attached to it in
authorized_keys
.
ssh(1)
·
sshd(8)
One more thing: a small VPN
The first example forwards one TCP port.
ssh -w
does something rather different: it connects two tunnel interfaces and carries IP packets between them. I wouldn't replace a permanent
WireGuard setup
with it, but for a temporary link between two machines I administer it can be quite handy. It uses the SSH connection I already have rather than adding another service.
Here's a Linux-to-Linux example that connects just the two hosts. It doesn't change either default route. On the server I would allow a point-to-point tunnel for a dedicated
vpn
account with its own public key, and leave the account without an interactive session:
Match User vpn
    AuthenticationMethods publickey
    PermitTunnel point-to-point
    MaxSessions 0
    AllowTcpForwarding no
    AllowStreamLocalForwarding no
    AllowAgentForwarding no
    X11Forwarding no
This is why I haven't used
DisableForwarding yes
as I did for SFTP:
that would refuse the TUN request too
.
MaxSessions 0
prevents opening sessions for a shell, a command or a subsystem such as SFTP. Forwarding is separate, so the point-to-point tunnel can still open.
As usual with
sshd_config
, check it with
sshd -t
before reloading and keep an existing admin session open. An administrator on each Linux machine can create an unused TUN device for the unprivileged user that will open it. On the server, where the account is
vpn
:
sudo ip tuntap add dev tun1 mode tun user vpn
sudo ip addr add local 10.77.0.2 peer 10.77.0.1/32 dev tun1
sudo ip link set tun1 up
On the client, logged in as the user that will run SSH, with
10.77.0.0
addresses that don't overlap an existing network:
sudo ip tuntap add dev tun0 mode tun user "$(id -un)"
sudo ip addr add local 10.77.0.1 peer 10.77.0.2/32 dev tun0
sudo ip link set tun0 up
ssh -NT -o Tunnel=point-to-point -w 0:1 vpn@gateway.example.org
I would leave that command in the foreground and try
ping 10.77.0.2
from another terminal on the client (provided the firewall on the peer allows it). The local end is
tun0
, the remote end is
tun1
; those numbers don't need to match. Terminating SSH stops the link, but the devices created by
ip tuntap
remain until they are removed. To join networks rather than just the hosts, you'd also have to deal with forwarding, firewall rules and return routes. The
OpenBSD manual
has an example of that; its interface commands are for OpenBSD, not Linux.
There is one more reason I wouldn't use this as a permanent VPN. If the underlying TCP connection stalls, the packets carried inside it wait for it too. For a quick point-to-point link it's useful. If I find myself trying to make it reconnect and stay up for months, I'd rather set up WireGuard.
I'll still type
ssh hostname
tomorrow and spend most of the time in a shell, because most of the time that's what I need. What I want to remember is the next time I decide to publish a port for ten minutes, install something on both ends just to move a stream, or give a scheduled job a key with more access than it needs. It might be worth reading the manual for the program I've already got open.
