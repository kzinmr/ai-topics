---
title: "The NetBSD Underneath: Xen, NVMM and ZFS"
url: "https://it-notes.dragas.net/2026/12/21/the-netbsd-underneath/"
fetched_at: 2026-12-21T10:04:09.664605+00:00
source: "it-notes.dragas.net"
tags: [blog, raw]
---

# The NetBSD Underneath: Xen, NVMM and ZFS

Source: https://it-notes.dragas.net/2026/12/21/the-netbsd-underneath/

In February 2021 a client called me. They'd changed their firewall and needed me to change something on a server I'd left there in 2010. By then I'd retired the VPN hub I'd used to reach the machine and hadn't heard anything about it for years. Well, a firewall change was one way of finding out it was alive.
The file shares worked, over NFS as well as SMB. The same machine was still answering the office's DNS queries, and the office's mail went out through it. The last restart had been in 2012, after the earthquake in Emilia-Romagna. They had a generator, which had quite a bit to do with that number. And no, I didn't think to save the output of
uptime
. I
wrote about the server later
, and I still wish I had.
I had used Xen on NetBSD in 2003, when I was working on
my thesis on open-source virtualization
. By 2010, when I had less than two days to get that client's machine ready, it was something I knew well enough to reach for. I put the services in separate Xen domains and gave each domain its own RAID on partitions across the two disks. It was an arrangement I could put together with the hardware I had and, more importantly, one I knew how to look after.
If I had a spare amd64 machine in front of me today, I'd start with a normal NetBSD installation. For a VM or two, the first thing I'd try is the accelerator that's already there.
When I want to keep running NetBSD
With NVMM I keep the normal NetBSD kernel and run QEMU as a process. I can make room for a VM in the middle of the afternoon without giving the whole machine a new job or arranging a reboot.
nvmmctl list
will tell me that QEMU is using the accelerator. It won't remember how I started the guest six months ago. If I expect to use it again after a reboot, I keep the command somewhere I can find it, including whatever I did to give it a network. When it's time to copy the disk, I still need to go and shut the guest down myself if I want a clean copy.
On NetBSD 11.1/amd64, with AMD-V or VT-x enabled on the machine, I'd start by checking the accelerator itself. QEMU is a separate package,
emulators/qemu
in pkgsrc.
modload nvmm
nvmmctl identify
If it lists the kernel API version and the limits instead of an error, QEMU can use it. This is more or less how I'd boot an installer onto a raw disk, with the serial console in my terminal and QEMU's user-mode networking, which is enough to fetch packages:
qemu-img create -f raw alpine.img 4G
qemu-system-x86_64 -accel nvmm -m 1024 -smp 2 \
    -drive file=alpine.img,format=raw,if=virtio \
    -cdrom alpine-virt-3.25.1-x86_64.iso -boot d \
    -nic user,model=virtio-net-pci \
    -nographic
QEMU prints
NetBSD Virtual Machine Monitor accelerator is operational
when it starts, and from another terminal
nvmmctl list
shows the guest. If it has to be reachable from the LAN, I'd use a tap interface and a bridge instead; the
NetBSD Guide
has an example.
I run a few setups like this in production, and they've been as steady as I've come to expect from NetBSD. Over the years I wrote a few scripts and wrappers and adapted my own JailIT! to manage VMs this way. I ended up with something like Proxmox or Sylve, except I can run it on Alpine Linux, Debian and its derivatives, or any of the BSDs, and still use the same commands and the same web interface. NetBSD makes a good virtualization host, and having ZFS there is part of the reason I'd choose it.
And if I still wanted to use Xen?
I wanted to know whether I could still set up a machine the way I did in 2010.
Xen is still maintained
, and I can still run it with NetBSD as dom0. That's something I've come to expect from NetBSD. It follows one simple idea: evolution, not revolution.
I start with a working amd64 NetBSD installation and the matching pair of Xen packages. Xen boots first; NetBSD is then the privileged domain, or dom0. It's where I keep the guest configurations and where I go to look at their disks. I tested with NetBSD 11.1 and the
xenkernel420
/
xentools420
pair from pkgsrc, which gave me Xen 4.20.5.
The
NetBSD Xen HOWTO
goes into more boot and console combinations than I could reasonably test. On a NetBSD machine with a supported disk controller, the release kernel to start with for a PV dom0 is
netbsd-XEN3_DOM0.gz
from the matching amd64 release. I copied the hypervisor from
/usr/pkg/xen420-kernel/
to
/xen.gz
, put the package's example
xencommons
script in
/etc/rc.d/
and added
xencommons=YES
to
/etc/rc.conf
, so that Xen's management services start in dom0. They won't start if you go back to GENERIC to work on the machine, which is fine, as long as you remember why
xl
has stopped working.
I added a separate menu item to
/boot.cfg
. My FFS root was on
dk0
, and the console was on the first serial port at 115200. Use the root device and console you actually use on your machine, and leave the working entry for GENERIC in the menu.
menu=Xen:load /netbsd-XEN3_DOM0.gz rndseed=/var/db/entropy-file bootdev=dk0;multiboot /xen.gz dom0_mem=2048M console=com1 com1=115200,8n1
After booting I checked
xl info
and
xl list
. The latter showed Domain-0 with 2 GiB. To see whether it could actually run anything, I used NetBSD's amd64
netbsd-INSTALL_XEN3_DOMU.gz
installer kernel. I made a disposable 1 GiB disk image and left networking out for this first boot. The installer will get you to its menu in this setup; you'll need installation media or a network source to go further.
cd /root/itnotes-xen
dd if=/dev/zero of=guest.img bs=1m count=0 seek=1024
I kept the installer kernel and this configuration in the same directory:
name = "itnotes-pv"
type = "pv"
kernel = "/root/itnotes-xen/netbsd-INSTALL_XEN3_DOMU.gz"
memory = 512
vcpus = 1
disk = [ 'file:/root/itnotes-xen/guest.img,xvda,w' ]
vif = []
xl create /root/itnotes-xen/guest.cfg
xl list
xl console itnotes-pv
The NetBSD 11.1 installer came up and showed me
xbd0
. I stopped there rather than installing NetBSD on that disk. I was interested in how much I'd have to change to replace the disk with a ZFS volume, which I'll get to in a moment. One thing I still like about Xen is being able to open a guest's configuration and see what it has been running on, even if I haven't been near that particular guest in a year. On the other hand, when I update the machine I have Xen to think about as well as NetBSD. I'd rather find out whether the new dom0 kernel can see the disks while I'm still near the machine.
Giving the VM a ZFS disk
The 2010 machine had several partitions and a RAID for each domain. Today I'd want to be able to take a copy of one guest's disk without inventing a new partition layout every time I added a guest.
In 2011 I
asked the NetBSD mailing list about HAMMER
. I wanted checksums on my backup machine, and ZFS didn't seem like a particularly good bet to me. OpenSolaris was on its way out and I wasn't sure who would keep ZFS going. Fifteen years later, I'm still waiting for that prediction to come true. In the meantime, ZFS has become the thing I rely on most when I have to get somebody's data back.
I use newer ZFS implementations elsewhere, on FreeBSD and Linux as well as illumos, so I wouldn't take it for granted that a stream from one of those machines could be received by NetBSD. I'd check the pool features before counting on it. Here I wanted to take a snapshot of the disk the VM was using and send it to a second pool. Then I wanted to see what the guest could actually read from that copy.
Leave the NetBSD system disk alone. The following commands use two
empty
disks,
ld1
and
ld2
. Check the device names before running
zpool create
. The two pools make the source and destination easy to see; two disks in one machine are not where I'd leave the only backup.
modload zfs
zpool create -m /labvms labvms /dev/ld1d
zpool create -m /labbackup labbackup /dev/ld2d
zfs create -V 1G labvms/guest0
QEMU doesn't need a volume. The raw image can live on a dataset, and
-drive file=
points there instead:
zfs create labvms/guests
qemu-img create -f raw /labvms/guests/alpine.img 4G
Snapshots and replication work the same way for a dataset, including the part about stopping the guest first. The restore is different: from a dataset I get the image file back, while with a volume I attach a block device to the guest.
For the Xen PV guest I used the volume directly. In the Xen configuration above, change the name to
itnotes-zfs
and replace the
disk
line:
disk = [ 'format=raw,vdev=xvda,access=rw,target=/dev/zvol/dsk/labvms/guest0' ]
That's the block device under
dsk
, not the raw device under
rdsk
. Inside the NetBSD guest it appeared as
xbd0
. I used a small FFS filesystem on it and wrote a file from the guest. The contents were unremarkable:
written-by-xen
. The thing I cared about was whether I'd find those words on a completely different volume.
I stopped the guest and sent the first snapshot. I spooled the stream to a file so I could see which copy I was receiving. When I'm keeping a backup for hosting, I'd put the receiving pool on another machine.
xl shutdown -w itnotes-zfs
zfs snapshot labvms/guest0@first
zfs send labvms/guest0@first > first.zfs
zfs receive labbackup/guest0 < first.zfs

mkdir -p /mnt/restore
mount -r -t ffs /dev/zvol/dsk/labbackup/guest0 /mnt/restore
grep -x 'written-by-xen' /mnt/restore/guest.txt
umount /mnt/restore
For the incremental test I mounted the original volume in dom0, with the guest still stopped, wrote
second version
to a second file and unmounted it again. The receiving pool still had
@first
, the common snapshot the next stream needed.
zfs snapshot labvms/guest0@second
zfs send -i labvms/guest0@first labvms/guest0@second > next.zfs
zfs receive labbackup/guest0 < next.zfs
Then I gave a second, network-disconnected Xen guest the receiving volume instead of the original. I made the device read-only for the check:
disk = [ 'format=raw,vdev=xvda,access=ro,target=/dev/zvol/dsk/labbackup/guest0' ]
The second guest got to the installer with the kernel supplied by dom0. I dropped to a shell there and mounted the replica read-only. The second file said
second version
. The first one still said
written-by-xen
, exactly as I'd left it from the first guest. I didn't have to touch the original volume to read either of them. Of course, the installer didn't boot from the restored disk, and I'd still want to try that with a disk that actually had a system on it.
I stopped the original VM for this example. If I take a snapshot of a running VM, I generally expect the guest to see the equivalent of a power cut on restore. If it's running a database, I work out how to get a consistent copy before I need it. That old NetBSD server had a generator. If someone had taken the machine away altogether, the generator wouldn't have brought back a single file.
