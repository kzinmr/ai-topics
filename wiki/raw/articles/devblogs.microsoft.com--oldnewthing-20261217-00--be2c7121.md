---
title: "What was the native font control in the common controls library?"
url: "https://devblogs.microsoft.com/oldnewthing/20261217-00/?p=112959/"
fetched_at: 2026-12-22T10:01:08.160363+00:00
source: "devblogs.microsoft.com/oldnewthing"
tags: [blog, raw]
---

# What was the native font control in the common controls library?

Source: https://devblogs.microsoft.com/oldnewthing/20261217-00/?p=112959/

One of the controls in the Windows common controls library is something called the “native font control”. What is this guy?
dwICC
: The set of bit flags that indicate which common control classes will be loaded from the DLL. This can be
a combination of the following values
.
Value
Meaning
⋮
⋮
ICC_NATIVEFNTCTL_CLASS
0x0002000
Load a native font control class.
⋮
⋮
The problem the native font control is trying to solve is the case where the system default font is not suitable for the user’s preferred UI language. For example, if the user’s preferred language is Japanese, the program may honor that preference by displaying its dialog boxes in Japanese. However, if the dialog box font is a Latin font without Japanese characters, the user will just see boxes for all of the Japanese characters.
The solution is to have your program call
Init­MUI­Language
at startup when it decides what language it wants to use. And then, in all of the dialog templates, put a native font control somewhere on it. Set the native font control’s control styles to a bitmask describing which types of dialog controls you want it to be responsible for. Mark the native font control as hidden in your dialog template, because it is not meant to be shown to the user.
When it is created from a dialog template, the native font control waits for all the other controls on the dialog to be created, and then checks whether the user is in a situation where the UI font is not usable with the dialog box font. If so, then it walks through all the dialog box controls that match the criteria you specified in the window styles and replaces the
terrible, horrible, no good, very bad
dialog box font with a font carefully chosen to support the characters in the user’s preferred language. And when the dialog box is destroyed, the native font control cleans up all the work it did.
With the introduction of font linking in Windows 2000, the native font control became largely superfluous. The text rendering system now recognizes that some of the characters are not available in the specified font, and it will switch to another font (the “linked font”) that works better with those characters. It’s now all taken care of for you.
In Windows 7, the common controls realized that font linking made the native font control unnecessary, and the code for the native font control was deleted from the version 6 common controls. For backward compatibility, the control still exists, and you can still create it, but it doesn’t do anything.
(On the other hand, the native font control still remains functional in the legacy version 5 common controls, even though it’s doing a lot of work that isn’t needed any more.)
