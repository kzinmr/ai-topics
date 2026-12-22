---
title: "How do I parse the XML from an MMC snap-in to get the icon?"
url: "https://devblogs.microsoft.com/oldnewthing/20261218-00/?p=112961/"
fetched_at: 2026-12-22T10:01:08.146778+00:00
source: "devblogs.microsoft.com/oldnewthing"
tags: [blog, raw]
---

# How do I parse the XML from an MMC snap-in to get the icon?

Source: https://devblogs.microsoft.com/oldnewthing/20261218-00/?p=112961/

A customer wanted to get the icon for an MMC snap-in. They looked at the file in a hex editor and realized that it’s just XML. And there’s a section that seems to talk about icons. For example,
perfmon.msc
has a node that says
<Icon Index="0" File="%systemroot%\system32\wdc.dll">
But one of them is weird:
virtmgmt.msc
says
<Icon Index="0" File="VMHost.ico">
This is weird because
VMHost.ico
is given without a path, and there is no
VMHost.ico
file anywhere! So how does Explorer manage to show an icon for it, and how can I get in on that action?
Explorer doesn’t parse the XML. Explorer asks the registered icon handler for
.msc
to get the icon. How the handler gets the icon is the handler’s problem. (In particular, the handler also knows how to parse and obtain the icons from the older non-XML
.msc
file format. I bet you didn’t even know about those.)
The answer to “How do I get the icon the same way Explorer does?” is to use the shell namespace, which is the underlying data model that powers Explorer. In this case, you can use the all-in-one function
SHGet­File­Info
function and ask for the icon.
SHFILEINFO info;
if (SHGetFileInfoW(LR"(C:\windows\system32\virtmgmt.msc)", 0, &info, sizeof(info), SHGFI_ICON)) {
    DoSomethingWith(info.hIcon);

    // Don't forget to destroy the icon when you're done
    DestroyIcon(info.hIcon);
}
