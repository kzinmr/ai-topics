---
title: "How can my top-level window intercept all keyboard messages destinated for child windows?"
url: "https://devblogs.microsoft.com/oldnewthing/20261216-00/?p=112957/"
fetched_at: 2026-12-22T10:01:08.234023+00:00
source: "devblogs.microsoft.com/oldnewthing"
tags: [blog, raw]
---

# How can my top-level window intercept all keyboard messages destinated for child windows?

Source: https://devblogs.microsoft.com/oldnewthing/20261216-00/?p=112957/

A customer wanted to create a top-level window with a bunch of child windows, and they were frustrated by the “stupid design” that keyboard messages are dispatched directly to the focus window because they wanted certain keyboard shortcuts to be active regardless of which child window has focus. They could do this by subclassing every child window, but certainly there is a better way.
Yes, there is a better way.
If you think about it, dialog boxes do this. When you hit the
Tab
key or hit
Alt
+something, the dialog box manager takes the key and does dialog box navigation, even though the dialog box frame is not the focus window.
You can you do that, too. In fact,
you can even use the
Is­Dialog­Message
function to incorporate the dialog box style keyboard navigation behavior into your own window
. Your message loop can check for the special keys and trigger your shortcuts when they are pressed.
Also, if you think about it, you’ve already been doing this in your main message loop: When you added keyboard shortcuts to menu items, you also added them to an accelerator table that gets processed in your main message loop. While it’s true that these accelerator-triggered shortcuts are reported via
WM_COMMAND
similar to menu items, that doesn’t mean that they are reserved
exclusively
for menu items. You can use them for any app-wide hotkey. Just make up a new command code for them. (An advantage of
Translate­Accelerator
is that you can put accelerator tables in resources, which makes them translatable.)
I think this is a case of getting too distracted by the problem that you forgot that the traditional message loop already includes the solution.
Related reading
:
How do I make my accelerators apply only when used in the main window and not when the user is using a modeless dialog
?
