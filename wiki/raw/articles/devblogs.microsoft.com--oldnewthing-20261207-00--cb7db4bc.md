---
title: "API design note: Avoiding the mutex trap"
url: "https://devblogs.microsoft.com/oldnewthing/20261207-00/?p=112931/"
fetched_at: 2026-12-08T10:00:22.342628+00:00
source: "devblogs.microsoft.com/oldnewthing"
tags: [blog, raw]
---

# API design note: Avoiding the mutex trap

Source: https://devblogs.microsoft.com/oldnewthing/20261207-00/?p=112931/

While reviewing some new proposed APIs, I noted that one of them fell into what I’m going to call
the mutex trap
.
The design was that when you called
GetOrCreateItem(name)
, it returned the item with that name, creating one if necessary. But there is a catch: If the item is corrupted, then the system recovers as much as it can from the corrupted item but notes that it may have lost some data.
The return value from
GetOrCreateItem
is the item that was obtained, and a value that tells you whether it was freshly created, pre-existing, or recovered from corruption. And only the call that performed the recovery from corruption returned the “recovered from corruption” enum. Because once it has been recovered from corruption, it isn’t corrupted any more, so the next time you obtain the item, it will be reported as fine and uncorrupted.
The intention was that if you get “recovered from corruption”, then you go into a recovery mode where you rebuild the item. These items were intended to be a reflection of other data your program already had, so you can just rebuild the items from your program’s own data store.
I noted that the code that receives the “recovered from corruption” code may not be the code that has the power to do anything about it.
For example, you have one part of the program that performs searches, and it queries the database and is given an item that was recovered from corruption, the search component doesn’t know how to fix the corrupted item. All it can do is search.
It’s like delivering a legal notice by knocking on the business’s front door and giving the note to whoever answers. Even if the person who answers the door is just the custodian. The important message is being delivered to somebody who can’t do anything about it.
I call this “the mutex problem” because Win32 kernel mutexes suffer from the same issue. If a mutex is abandoned, then the next person to acquire it receives a special code,
WAIT_
ABANDONED
, to mean that the previous owner of the mutex crashed, so the data that the mutex protects might be corrupted. But you receive that code only once, because your successful acquisition of the mutex means that you are the new “previous owner” of the mutex. Unfortunately, it’s possible that the function that receives this special code doesn’t know how to repair the possibly-corrupted data, nor does it know how to inform the function that
does
know how to repair the data that it needs to do it.
I suggested that the “recovered from corruption” state be a property of the item and remain sticky until explicitly reset. That way, if the search code encounters an item with the “recovered from corruption” flag set, it knows that the results may be incomplete. And the code that knows how to repair the item can observe the flag, and it can reset it when the repair is complete.
