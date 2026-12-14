---
title: "Rebuilding Dallas DS1287 and similar RTC modules"
url: "https://dfarq.homeip.net/rebuilding-dallas-ds1287-and-similar-rtc-modules/?utm_source=rss&utm_medium=rss&utm_campaign=rebuilding-dallas-ds1287-and-similar-rtc-modules"
fetched_at: 2026-12-13T10:00:47.416283+00:00
source: "dfarq.homeip.net"
tags: [blog, raw]
---

# Rebuilding Dallas DS1287 and similar RTC modules

Source: https://dfarq.homeip.net/rebuilding-dallas-ds1287-and-similar-rtc-modules/?utm_source=rss&utm_medium=rss&utm_campaign=rebuilding-dallas-ds1287-and-similar-rtc-modules

Dallas RTC modules like the DS1287 and clones like the Benchmarq BQ3287 don’t get much love these days. They were a single-use module that integrated a real-time clock, CMOS, and a battery in a single unit. They were intended to last around 10 years, making them a liability in a PC older than that. But you can fix them, so I don’t think they deserve the bad rap they get. I’d much rather deal with a Dallas RTC than a leaky Nickel-Cadmium battery.
Which RTC modules you can rebuild
This technique works to rebuild the following RTC modules:
Dallas DS1287, DS12887, DS12B887, DS1387, DS14287
Benchmarq BQ3287, BQ4287
ODIN OEC12C887
VIA VT82887
This should go without saying, but don’t attempt any of these modifications or repairs on the module while it is attached to your motherboard. Remove the module from the board, install a socket if the motherboard didn’t have one, then carry out the modifications and reinstall in the socket.
Rebuild a Dallas or compatible RTC quickly
When you rebuild a Dallas RTC module, pins 2, 3, 16, and 20 are the ones you need to care about. This diagram helps you locate them.
The quick fix is to drill or grind the plastic enclosure of the module above where pins 16 and 18 would be. These pins are easy to find because they are missing from the underside of the module. Don’t drill too far, just drill until you see metal. Then cut the pins to take the old battery out of circuit. A lot of people skip this step, but then you run the risk of your new battery trying to charge the old dead battery. So cut the pins, then solder wires to the metal you exposed, below the cuts you made. Solder those two wires to a coin cell battery holder. Black (ground) goes between pin 16 and the terminal that touches the domed part of the coin cell. Red (+3 volts) goes between pin 20 and the terminal for the flat, labeled part of the coin cell.
Then attach the battery holder to the top of the module. Hot glue works well for this. It gives a good bond, but can be removed with isopropyl alcohol if you ever need to.
A CR2032 is bigger than the original, but it’s the same voltage, so it’s fine to use and will last longer. But if you use a smaller battery like a CR1225, arguably it looks neater. Which battery you use is completely up to you.
Rebuilding a Dallas RTC module more elegantly
You can rebuild them a little bit more elegantly if you wish, completely removing the old Lithium battery to eliminate the possibility of it ever causing any issue. To do this, apply heat from a heat gun to the dead module. Use a temperature of 70-80 degrees Celsius, or 160-175 degrees Fahrenheit. The heat loosens the cover, making it possible to pry it off with a flat bladed screwdriver.
Additional heat makes it possible to chip or scrape away the remaining epoxy. Snip out the old battery, and solder a new coin cell battery holder in its place. A CR2032 is bigger than the original, but it’s the same voltage, so it’s fine to use. It will also last longer. But if you use a smaller battery like a CR1225, arguably it looks neater. Which battery you use is completely up to you. Just as before, wire up the coin cell holder. Black (ground) goes between pin 16 and the terminal that touches the domed part of the coin cell. Red (+3 volts) goes between pin 20 and the terminal for the flat, labeled part of the coin cell.
If the 32 KHz crystal oscillator comes unsoldered due to the heat, you can solder the oscillator back to pins 2 and 3. The polarity on a 2-pin oscillator doesn’t matter.
David Farquhar is a computer security professional, entrepreneur, and author. He has written professionally about computers since 1991, so he was writing about retro computers when they were still new. He has been working in IT professionally since 1994 and has specialized in vulnerability management since 2013. He holds Security+ and CISSP certifications. Today he blogs five times a week, mostly about retro computers and retro gaming covering the time period from 1975 to 2000.
Related stories by Dave Farquhar
