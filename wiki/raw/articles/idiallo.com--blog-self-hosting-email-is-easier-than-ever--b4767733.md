---
title: "Self-hosting email is easier than ever"
url: "https://idiallo.com/blog/self-hosting-email-is-easier-than-ever"
fetched_at: 2026-12-09T10:00:49.378045+00:00
source: "idiallo.com"
tags: [blog, raw]
---

# Self-hosting email is easier than ever

Source: https://idiallo.com/blog/self-hosting-email-is-easier-than-ever

The biggest lie in tech is the
S
in SMTP. It stands for Simple Mail Transfer Protocol, and there is
nothing simple about it
. For the past 20 years, I've had this recurring thought of managing my own email. In fact, I did so when this domain was still new.
It was a complicated process of installing software I didn't understand. Whenever something worked, I had copied and pasted several things from the internet until it did, without ever knowing which one made it work. Then Gmail would suddenly start blocking my server.
Well, now we live in the golden age of automation. With AI you can write a single prompt and build a React app, write a Kubernetes manifest, or debug a rare race condition in Rust. The barrier to entry for many technical fields has collapsed.
So, naturally, I thought, "Hey, what if I self-host my own email again?"
No, no, I'm not touching this domain name. Those emails will continue to be served by corporations, unfortunately. But I recently bought ibrahimadiallo.com, which is the actual spelling of my name, (
there is a story there
). It would be the perfect domain to try hosting a new email and not care too much if it doesn't work out.
So I have the domain, a $6-a-month DigitalOcean droplet, and Qwen as my AI assistant. Let's do it!
PSST...
Hey, future me here. He learned the hard way that email is not just the tools. It is a fragile, decades-old consensus protocol built on paranoia, reputation, and strict configurations. AI didn't somehow solve that. But keep on reading.
Elephants everywhere
Before I started spinning up a new server, I used Qwen to do some research. Right off the bat, it told me that it was a bad idea and dropped the first reality check. DigitalOcean (and most providers) blocks outbound port 25 (SMTP) by default for new accounts
to prevent spam
. That's the port used to send email! DO said:
Even if SMTP were available, we strongly recommend against running your own mail server, as self-hosted mail servers are difficult to secure and maintain, frequently get flagged as spam, and require constant monitoring to protect your IP address. Dedicated email platforms manage these challenges for you.
Because of spam, they block everyone new by default. But I'm not new. I've had this account for 13 years. I'm gonna do it anyway.
We have collectively outsourced all our communication to Google, Microsoft, and Apple. If any of them bans your account, your entire life is uprooted. But I understand that we do this not because they are perfect, but because email is a reputation game.
When you send an email from
@gmail.com
, the receiving server trusts it by default. When you send an email from a fresh $6 VPS IP address, the receiving server assumes you are a spammer until you prove otherwise. By self-hosting email, we are voluntarily stepping out of the trusted circle and experiencing reality for what it really is: spam filters, blacklists, and silent rejections. When your server connects to Gmail to deliver a new email, you stand on your own, with only your reputation. Like a fresh college graduate presenting a résumé to an employer right out of school.
Installing software
But anyway, I decided to leave reputation behind for now and focus on what I could use AI for right at that moment. Qwen recommended Ubuntu 24.04, Postfix, Dovecot, and Rspamd.
Postfix is a mail transfer agent that routes and delivers email over SMTP. Dovecot is an IMAP and POP3 email server. Rspamd is the spam filtering system. It would have been nice if that was all I needed. But I had to tack on Certbot for SSL certificates, UFW to manage the firewall, and Fail2ban to block brute-force attacks.
Installing was the easy part. Back in the day, I had to spend time figuring out how to install each of these tools on my device, some even forcing me to build them first. But this time it was a simple
sudo apt install <app>
command for each.
In less than an hour, everything was installed and ready to test. But what is there to test when you haven't set up the DNS yet?
DNS
DNS configuration is supposed to be simple. Set it up once, then forget it. I entered A records, MX records, SPF records, DKIM, DMARC, and BIMI. I just let Qwen guide me through it, even if I didn't understand why I was entering some of the information. There was a lot of back and forth because it's never clear which value goes in which field of a TXT record. I would enter a value, then test it on mxtoolbox.com to confirm that it worked. It often came back with a big red X.
Many times, Qwen would just use "MailGun" or "SMTP2GO" as a placeholder, to subtly trick me into moving to these managed tools instead.
In fact, when I called it out, it replied:
I know you are attempting to learn the hard way, but the hybrid model is the only sane choice for production self-hosting today.
I'm the boss of you, ok?
Configurations
Imagine downloading a very popular application, something like Microsoft Word. You install it and open it. It looks all nice and shiny. But now I tell you that before you can type anything with it, you have to configure it. And "configure" is a generous word here. In reality, it's more like you have to beat it into shape.
/etc/postfix/main.cf
/etc/dovecot/dovecot.conf
These two files have been created by satan himself. Reading through each, it seems like all the configurations you'll ever need are included. You can uncomment whichever line you need to activate it. But I spent hours fiddling with those files, going back and forth with Qwen, trying to understand why I couldn't send email. After many attempts, Qwen would suddenly say it had found the smoking gun. Then it would provide 20 lines of configuration to copy and paste into the file.
This is where the AI's perfect boilerplate meets reality. Unlike, say, an HTTP request, email doesn't fail with a loud, helpful error message. It fails silently. Anyway, I sent my very first email. I sent it to my Gmail, and it went straight to spam. It was exciting, but it would have been better if it hadn't gone to spam. Here are some of the things I had to debug with Qwen.
1. The DKIM Milter
I generated my DKIM keys, updated my DNS, and sent a test email. Gmail put it in spam. Why? The "Show Original" tab showed DKIM: Missing. What I learned was that generating the key isn't enough. Postfix doesn't automatically know it should hand the email to Rspamd to be signed. We had to explicitly define
smtpd_milters
and
non_smtpd_milters
in
main.cf
to point to Rspamd's localhost port. A single missing line, and your cryptographic signature vanishes.
2. The SASL Authentication
I installed Roundcube webmail for the interface. IMAP login was successful, but clicking "Send" resulted in a silent
SMTP 535: Authentication Failed
. The Postfix logs showed nothing. I learned that Postfix and Dovecot are separate programs. By default, Postfix has no idea how to verify the password Roundcube is handing it. So I had to build a "bridge" between them. I configured Dovecot to expose an authentication socket (
/var/spool/postfix/private/auth
) and configured Postfix to use
dovecot
as its
smtpd_sasl_type
.
3. Where are my emails?
In the logs, I could see Gmail reaching my server. The logs clearly said
status=sent
, but my Roundcube inbox was completely empty. I learned that Postfix's default behavior for "local" delivery is the ancient
mbox
format (
/var/mail/user
). But Dovecot and Roundcube were configured to look for the modern
Maildir
format (
~/Maildir/
). They were looking in two completely different rooms. Adding
home_mailbox = Maildir/
to Postfix made the emails suddenly appear.
4. Who uses IPv6?
At one point, inbound mail stopped working entirely. No bounce messages, no logs. I wasn't sure if it was an extra configuration I had added by mistake. But I learned that Gmail prefers IPv6. My droplet had an IPv6 address assigned, but I had not created an
AAAA
DNS record. Gmail tried to connect via IPv6, timed out, and silently queued the message. So I properly configured the
AAAA
record and updated the SPF record to include
ip6:
. And emails appeared again.
Several more things were fixed this way, and my config files are so much bigger than when I started. Do I have some redundant or contradictory configurations in there? Most likely, but I am making peace with it.
Despite all these fixes, my emails end up in spam, but they are slowly building a reputation. That part cannot be accelerated. Other email providers won't just accept a brand-new email from a brand-new IP with zero reputation.
When you get a new IP, you are advised not to send bulk email right away. Instead, for the first 4 weeks, you are to limit yourself to 10 to 20 emails a day. No more. Email providers look for engagement first. They expect recipients to open your mail and reply in order for your score to increase.
Was It Worth It?
This entire process was done in the span of a single day. Maybe 4 or 5 hours at most. Compared to my past attempts that spanned several weekends, I believe it was worth it. Even if it is just to learn.
Setting up a self-hosted email server is a rite of passage. It teaches you more about DNS, cryptography, and network protocols than any certification ever could. You experience firsthand the joy of a successfully sent email and the silent failures of a misconfigured network.
With AI working as a sounding board and handling boilerplate, the barrier to entry is lower than ever. But AI cannot give you IP reputation. It cannot convince Gmail's algorithms to trust a brand-new IP address. It cannot buy you a Verified Mark Certificate (yes, that costs hundreds a month) to make your BIMI logo show up in inboxes.
Those require time, patience, and a willingness to operate outside the walled gardens of Big Tech. I'm only celebrating the first step here. It will take a while to determine whether this whole effort is a success. After all, if it works, I will probably need a bigger server, and I will have to somehow keep the same IP address. I'll let future me deal with those problems. For now, if you get an email from ibrahimadiallo.com, please make sure to click "Not Spam!"
It has become second nature to just share our data with big corporations. Our only currency was trust. But now, you don't have to trust anyone. You can host it on your own.
PSST...
Future me again. So all ISPs block port 25 as well. So you can't really send email from your own jerry-rigged home network.
We will deal with that later.
