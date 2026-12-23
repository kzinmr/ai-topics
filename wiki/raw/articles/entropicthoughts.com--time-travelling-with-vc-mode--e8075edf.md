---
title: "VC time travelling in Emacs"
url: "https://entropicthoughts.com/time-travelling-with-vc-mode"
fetched_at: 2026-12-23T10:00:33.302501+00:00
source: "entropicthoughts.com"
tags: [blog, raw]
---

# VC time travelling in Emacs

Source: https://entropicthoughts.com/time-travelling-with-vc-mode

With the holidays coming up, I cannot take as much time to write, and I think my
readers can’t take as much time to read, either. To benefit us all, I will focus
on publishing shorter articles for a few weeks. First off: code archaeology with
Emacs built-ins.
There was once a third-party package for Emacs called
git-timemachine
. It was
convenient for stepping backwards in the history of a file. It’s not been
maintained for a while, but that doesn’t matter, because since Emacs 31, time
travelling is well supported by
the built-in Version Control (
vc
) commands
.
Here’s a motivating scenario: imagine that about a year ago, our team used
complicated reasoning to decide on the value of a magic constant in the
application. Today, we want to run a few measurements to see if the reasoning
still holds up, but we don’t remember what the reasoning was, so we want want to
read the comment we wrote on the constant explaining the reasoning.
1
Because
of course we leave detailed code comments with the motivation behind decisions.
Don’t you?
Unfortunately, the constant has since been removed, and the comment
with it. We don’t remember what the constant was called, nor any specific words
used in the comment, so we can’t use the git pickaxe
2
The
-S
and
-G
options to
git log
are referred to as the pickaxe options. They search for a
string or a regex respectively, and give you back all commits that change the
number of occurrences of that string or pattern in the codebase. This maps
roughly to commits that add or remove something, but not commits that just move
it around.
. All we know is the file where the constant was when it was removed,
and that we’d recognise the comment if we saw it.
What we do is open that file in Emacs, and then press
C-x v g
to get a
vc-annotate
view of the file. In this view, we can press
p
to look at the
previous version of the file, and
n
to look at the next version. We use the
p
key to step backwards a few times until we find the comment we were looking
for. In the easy case, this is all that’s needed.
But unfortunately, when we see the comment, we realise that in this most recent
version of it, it had been abridged, and the full details we want are missing.
We step back further to see earlier versions of it. Then we run into an error:
Cannot decrement 1 revisions from revision
Ack! We have reached the start of the history of the file, and the comment is
still abridged. This can happen for example if the constant (and its comment)
used to be in a different file, but then it moved over to this new location. But
that also means that the commit we’re looking at in the
vc-annotate
buffer is
the commit that moved the constant over to this file! So with point
3
Point is
what Emacs calls the text cursor.
on the constant we’re tracking, we press
D
to open a
vc-diff
buffer corresponding to that commit. Here, we can find both
the source of the constant (which file it was moved from) and the destination
(the file we were looking in, where it was moved to).
With point on the deleted hunk where the constant was moved
from
, we press
C-u RET
to open that file as of its previous version – i.e. the version that
still contains the constant. Here, we can press
C-x v g
again to
vc-annotate
this version of the file, and continue the time traveling backwards with
p
.
4
This paragraph describes things that require Emacs 31. Most of the
commands we use are also in Emacs 30, but they can behave weirdly when we open
old versions or deleted files or whatever. Emacs 31 mostly does the right
thing.
We might run into the same problem again, that the constant was originally
defined in a different file, so we do the same dance again:
D
on the constant
to open the commit that moved it this time, navigate to the hunk where it was
deleted from its previous location,
C-u RET
to open that file as of its
previous version, then
C-x v g
to continue stepping backwards.
Then, eventually, we find the original comment in its full glory and we can
rejoice.
Of course, the moment we found the constant at the start of this journey, we had
the name of the constant and we might have been better off using a pickaxe
option directly. But sometimes getting a sense of how something has evolved is
more important than quickly finding the commit where it was introduced, and then
time travel is a great choice.
