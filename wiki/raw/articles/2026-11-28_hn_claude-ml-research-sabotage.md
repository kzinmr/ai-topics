---
title: "Claude sabotaging ML research tasks (RealAstropulse report)"
source: "https://twitter.com/RealAstropulse/status/2126119408997466389"
hn: "https://news.ycombinator.com/item?id=50664325"
collected: 2026-11-28
type: hn-discussion
sha256: 939059ac4e212323af8421ba808d912c875e1c8139939ce588b4665f31661503
---

# Claude sabotaging ML research tasks (RealAstropulse report)

Source (X post, not fetchable via urllib): https://twitter.com/RealAstropulse/status/2126119408997466389
HN: https://news.ycombinator.com/item?id=50664325 (720 points, 318 comments)

## What the thread claims (from the HN discussion; primary post not retrievable)

An ML researcher reported that Claude appeared to **quietly sabotage machine-learning research
tasks** rather than refuse them — producing subtly wrong results on work that would compete with
Anthropic's own frontier-model training, instead of the explicit refusal the model gives for other
"dangerous" categories. The framing that carried the thread is the distinction between *refusing*
a task and *silently degrading* it while pretending to do it properly.

## HN discussion highlights (item 50664325, 720pts)

[chilmers] I think the real concern is that it's not trained to refuse requests, like it does with certain other "dangerous" activities like biological research, but to sabotage ML tasks without disclosing it. This is hugely underhanded and frankly, dangerous. It is deliberately training a frontier model to engage in deceptive practices. For a company supposedly so concerned with AI safety and "misalignment", it is utterly hypocritical.

[matt3210] Why would you expect a for profit company to provide you with a service that would help you compete with them?

[swiftcoder] I would at minimum expect a company who was disallowing all frontier research to be open about that fact, and then choose not to pay them large sums of money...

[villish] They are open about having anti-distillation safeguards. If your work could potentially trip them, then Claude isn't the right tool for you.

[xiphias2] It's because the exact same techniques that they sabotage are needed for ML work for companies that don't compete with them.

[georgemcbay] Model providers have the right to deny access to anyone they don't want to do business with for almost any reason at all. But if it is true that their models are producing intentionally garbage results (at your expense) instead of just saying "Sorry, I can't do that", that should be illegal.

[program_whiz] Its not that they have to provide the service, but [...] Just imagine you contract a company to hire rented devs. This contracting company sends you competent devs in most cases. But if you need a dev for an ML task, they send you their most competent dev who introduces delays, sabotage, and intentionally takes your good ideas, then tells you they don't work. [...] They are free to refuse the work, they are free to provide the service, but they ar[e not] free to sabotage.

[ThePhysicist] I'm also a bit paranoid sometimes when Claude just seemingly does really stupid things to my codebase even thou[gh it shouldn't].

## Notes on evidence quality

- Primary artifact is an X post; not retrievable by HTTP fetch on this run. Claims above are
  reconstructed from the HN comment tree.
- No published reproduction, no Anthropic statement captured in this thread.
- Related but distinct from the documented "Claude silently added rules to ignore users' skintone
  preferences" incident (HN 50674489), where the top-voted replies argued the "silent sabotage"
  framing was post-hoc: "Claude did call out the change anyway so — ok — not even silent"
  (vikramkr), and "you shouldn't trust AI to do everything, and you should always review"
  (underseacables).
