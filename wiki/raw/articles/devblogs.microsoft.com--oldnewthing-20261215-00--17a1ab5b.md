---
title: "The case of the bug that caused network cards to catch fire, literally"
url: "https://devblogs.microsoft.com/oldnewthing/20261215-00/?p=112952/"
fetched_at: 2026-12-17T10:00:45.338436+00:00
source: "devblogs.microsoft.com/oldnewthing"
tags: [blog, raw]
---

# The case of the bug that caused network cards to catch fire, literally

Source: https://devblogs.microsoft.com/oldnewthing/20261215-00/?p=112952/

In a discussion of favorite bugs, someone brought up the case of the network card that caught fire.
A developer came into the administrative assistant’s office in the late 1990s.
Developer: “I need you to get me ten of this laptop, this specific model, as well as ten of this specific PCMCIA network card. And I kind of need them, like, yesterday.”
Admin: 😧
Developer: “I got a bug assigned to me. On this specific laptop, with this specific network card installed, and someone tries to change the settings on the card
while
it is sending/receiving packets, it, um…”
Admin: “It what?”
Developer: “It bursts into flame.”
Admin: 😲
Developer: “No really. A non-socketed chip on the motherboard burns out, and there’s smoke, and then the machine is dead, and I can’t test the fix. So I need, um, like ten of them to ensure that I can code up the right fix.”
Somehow, the administrative assistant manages to obtain ten of this specific model of laptop, and ten matching PCMCIA cards.
And on top of the pressure of “You get at most nine chances to investigate and fix this bug”, what made this bug even more frustrating to fix is that this specific model of laptop had a physical interlock: It would not power on unless
every single screw
was securely in place.
How many screws were there?
Over a dozen.
There were so many of them, and scattered over so many places, that when you were sure you had gotten them all, you’d find that you missed one. Maybe two.
You could hear swearing from the developer’s office when it was time to unscrew all of the screws in order to access the motherboard. And then more swearing when it was time to put the screws back in. And still more swearing when it turns out that some screws were overlooked.
During this debugging ordeal, the developer took
a coffee break
, and in the kitchen, another developer came in and complained about a nasty bug they were working on.
Developer: “Oh really?”
Dramatic pause to take a sip of coffee.
Developer: “Does your bug, oh, I don’t know, cause the computer to
catch fire
?”
Fortunately, the developer came through and was able to come up with a fix and validate it before literally “burning through” the last laptop. Disaster averted. Fire averted.
