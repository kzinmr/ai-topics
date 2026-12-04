---
title: "What does Windows \"posix-style delete\" mean, and how do I get it?"
url: "https://devblogs.microsoft.com/oldnewthing/20261203-00/?p=112918/"
fetched_at: 2026-12-04T10:00:18.416860+00:00
source: "devblogs.microsoft.com/oldnewthing"
tags: [blog, raw]
---

# What does Windows "posix-style delete" mean, and how do I get it?

Source: https://devblogs.microsoft.com/oldnewthing/20261203-00/?p=112918/

Windows added a new way of deleting files, known as “posix-style delete”. You do it by opening the file with
DELETE
access and then calling
Set­File­Information­By­Handle
with
File­Disposition­Info­Ex
and a
FILE_
DISPOSITION_
INFO_
EX
structure that specifies
FILE_
DISPOSITION_
FLAG_
POSIX_
SEMANTICS
in addition to
FILE_
DISPOSITION_
FLAG_
DELETE
.
#include <wil/result_macros.h>
#include <wil/resource.h>

HRESULT DeleteWithPosixSemantics(PCWSTR path)
{
    wil::unique_file h(CreateFileW(path,
        DELETE, FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE,
        nullptr, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, nullptr));
    RETURN_LAST_ERROR_IF(!h);
    FILE_DISPOSITION_INFO_EX info{};
    info.Flags = FILE_DISPOSITION_FLAG_DELETE | FILE_DISPOSITION_FLAG_POSIX_SEMANTICS;
    RETURN_IF_WIN32_BOOL_FALSE(SetFileInformationByHandle(h.get(), FileDispositionInfoEx,
        &info, sizeof(info)));
    return S_OK;
}
Okay, that’s great, but what does Posix semantics mean?
Deleting a file consists of multiple steps. The most visible part is removing the directory entry. The less visible part is freeing up the disk space. And the invisible part is the various other internal bookkeeping that has to happen.
In a normal deletion, all three of the those steps happen when the last open handle is closed. This results in the situation where a file has been deleted, but there are still open handles to it, so the file remains visible in the directory
even after you deleted it
.
A file in this “I’ve already been deleted but am waiting for the last handle to be closed so I can start doing the deletion stuff” state will return
STATUS_
DELETE_
PENDING
if you try to open it. “Don’t open me. I’m a dead file walking.”
Deletion with Posix semantics separates out one of the steps: Removing the directory entry.
When you specify Posix semantics on deletion, closing the handle
on which the deletion was issued
causes the directory entry to be removed immediately. The rest of the work is then deferred until the last open handle to the file is closed.
What this means in the case where there is still an open handle to the file is that the directory entry disappears immediately, but the disk space is not scheduled for reclamation until the last handle is closed.
Note that I wrote “scheduled for reclamation”. When the last handle is closed, the system doesn’t reclaim the disk space as part of the handle-close operation. Rather, it puts “reclaim the disk space and clean up the metadata” on a work queue that it processes in the background.
This means that if you delete a file with Posix semantics, then the disk space will definitely not be reclaimed until the last handle is closed, and even after you close it, it may take a little while longer. How much longer depends on how busy the system is.
This delayed reclamation is an annoyance if the purpose of deleting the file was to free up disk space.
Deletion with Posix semantics does not change any of the other rules about file deletion, such as requiring
DELETE
access, and that all other open handles be opened with
FILE_
SHARE_
DELETE
sharing mode. All it affects is when the work of deletion happens.
Normal delete
Delete with
Posix semantics
Requires
DELETE
access
Yes
Yes
Requires all other handles
to be
FILE_
SHARE_
DELETE
Yes
Yes
Filename disappears when…
All handles are closed
Deleting handle is closed
Disk space reclaimed…
When all handles are closed
After all handles are closed
Bonus chatter
: If you try to unmount a volume before the system can work through all of the deferred deletions, the unmount still occurs immediately, because we don’t want to slow down volume unmount. The deferred deletions will resume processing when the volume is remounted.
Bonus bonus chatter
: If you ask for the final path name for a handle to a file that has been posix-style deleted, it returns you something like
\\?\C:\$Extend\
$Deleted\
005200000007D9D9412284ED
. This probably gives you a clue as to how posix-style delete works: The file is moved to a secret directory with a unique name. So the file still has a name; it’s just not the same that it was opened with.
