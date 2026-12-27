---
title: "Fixing miscellaneous monitor, keyboard, and terminal issues"
url: "https://www.johndcook.com/blog/2026/12/26/configuration-issue/"
fetched_at: 2026-12-27T10:00:38.684534+00:00
source: "johndcook.com"
tags: [blog, raw]
---

# Fixing miscellaneous monitor, keyboard, and terminal issues

Source: https://www.johndcook.com/blog/2026/12/26/configuration-issue/

The word
blog
came from
web log
, the idea being that a blog is a kind of personal journal made public on the web. This will be a blog post in that older sense, a set of notes for my future reference that may or may not be of interest to anyone else.
***
Once work finally slowed down for the year, I was in the mood to fix little annoyances that I didn’t have the time/energy to deal with sooner.
Monitor
Until recently I had a Linux box hooked up to a large monitor. I’ve been working from a laptop ever since that machine died.
I bought a dock so I could connect the laptop to the monitor, and that worked fine once I bought a HDMI-to-USB C adapter.
I set the external monitor resolution by going to
System Settings / Displays.
To get the monitor to work as I expected, I needed to set the external monitor as the main one via the
System Settings / Displays / Arrange
dialog. Supposedly you can do this by dragging one monitor icon on top of the other. This didn’t work, but I was able to accomplish what I wanted via a pull-down menu.
Keyboard
Getting the keyboard to work was more of an adventure. I have an old Microsoft ergonomic keyboard that I enjoyed, but I couldn’t get the modifier keys to remap. So I bought a Logitech Wave keyboard that is something like the Microsoft ergonomic keyboard, but I couldn’t get the modifier keys to work on it either. So I bought an Apple Magic Keyboard and it Just Works.
Part of the problem is that I don’t use the default modifier keys on my MacBook. For reasons explained
here
I remap the modifier keys so my muscle memory works the same across MacOS, Linux, and Windows.
A new keyboard doesn’t inherit the key mappings of the built-in keyboard. You have to set them via
System Settings / Keyboard / Keyboard Shortcuts / Modifier Keys / Select Keyboard.
When I tried to configure the Logitech keyboard, I couldn’t select the keyboard for long. I’d select the Logitech keyboard and a second later the dialog would switch back to the internal keyboard. Sometimes. Sometimes the selection would last long enough to let me remap a key or two. Grok suggested the problem is that the keyboard was losing its connection to the laptop.
I was eventually able to specify the key mapping that I wanted, but it didn’t work. In particular, mapping the globe key to be a command key didn’t work. Grok said this was a known issue with Logitech keyboards. The Apple keyboard worked.
Emacs in a terminal
Running emacs from a terminal with
emacs -nw
has never worked on my laptop. I had decided to give up on it rather than go to the effort to debug it. But I decided to try again, now that AI makes it so much easier to debug obscure problems.
Launching Emacs
I actually have two laptops, and
emacs -nw
worked on one and not on the other, even though the laptops have the same shell and Emacs configuration files. The fix was to replace
alias emacs='/Applications/Emacs.app/Contents/MacOS/bin/emacsclient'
with
alias emacs='/Applications/Emacs.app/Contents/MacOS/Emacs'
in my
.bashrc
file.
Theme problems
Once I got Emacs to work from a terminal on both laptops, I noticed that the color scheme was more legible on one than the other. I tried a lot of diagnostics that Grok suggested, and none were able to determine why the two instances looked so different.
The solution was to modify my
init.el
configuration file to use different aesthetic choices based on whether I was running Emacs from a GUI or from a terminal.
(if (display-graphic-p)
    ;; GUI colors
    (progn
      (add-to-list 'default-frame-alist '(background-color . "#FFF8E7"))
      (add-to-list 'default-frame-alist '(foreground-color . "#000000"))
      (set-background-color "#FFF8E7")
      (set-foreground-color "#000000"))
  ;; Terminal colors
  (progn
    (add-to-list 'default-frame-alist '(background-color . "#1e1e1e"))
    (add-to-list 'default-frame-alist '(foreground-color . "#d4d4d4"))
    (set-background-color "#1e1e1e")
    (set-foreground-color "#d4d4d4")
    ;; Optional: set a few more faces that often look wrong in the terminal
    (set-face-attribute 'mode-line nil
                        :background "#3c3c3c" :foreground "#d4d4d4")
    (set-face-attribute 'region nil
                        :background "#264f78")))
Key mapping
I could use the escape key for M- commands but I couldn’t use the Alt key.
(I use the keys on either side of the space bar as my Meta key. These keys are labeled “Alt” on Windows and Linux, and “command” on MacOS. I have it mapped to what Apple calls “option.”)
The fix was to go into iTerm’s Profiles / Keys dialog and set the left and right option keys to “Esc+”.
Vim
I imprinted on Emacs a long time ago. At the time, Emacs would let you do things you couldn’t do in vi. (This was before Vim.)
I learned enough about Vim to use it at a very basic level for two reasons. The first reason was so I could use an editor when remotely logging into a client’s machine that doesn’t have Emacs installed. Sorta
survivalist vi
. The second was so I could do some basic editing at the terminal without having to change applications. Getting
emacs -nw
to work eliminates my need for the latter, but I should probably still use vi(m) occasionally to be prepared for the former.
