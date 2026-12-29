---
title: "OpenSSH 10.7 released"
url: "https://lwn.net/Articles/1116736/"
fetched_at: 2026-12-29T10:01:09.542994+00:00
source: "LWN.net"
tags: [blog, raw]
---

# OpenSSH 10.7 released

Source: https://lwn.net/Articles/1116736/

OpenSSH 10.7 released
[Posted December 28, 2026 by corbet]
OpenSSH
10.7
has been released with "
an unprecedented number of bug
fixes
".
This release also constitutes the OpenSSH project's initial
	response to the growing uncertainty about classical cryptography,
	especially Finite Field cryptography and Elliptic Curve
	cryptography in 256-bit prime fields. Our focus is to facilitate
	the move to post-quantum cryptography as quickly as possible, to
	prefer interim classical algorithms with increased security margin
	for cases where this is not immediately practical and to accelerate
	deprecation of classical algorithms, starting with those with the
	least security margin.
The list of changes is long and includes some new cryptographic algorithms,
along with lots of fixes and general tightening of security.
