# Claude Desktop fraud-prevention test — vendor statement + device-check checkers

Primary: https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude
Captured: 2026-12-29 (direct urllib, server-rendered). Updated: 2026-12-29.
HN: https://news.ycombinator.com/item?id=51097445 (766 pts / 563 comments)

Companion primaries:
- Umber-Finch-check: https://github.com/LayoutXML/Umber-Finch-check — HN 51093851 (998 pts / 338 c)
- The Verge (2026-12-29): "Anthropic removes Claude feature that silently scanned your devices"
  https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner

## Vendor text (official Help Center, quoted)

"We've updated Claude Desktop to remove a recent fraud prevention test we ran across fewer than 10% of
Free, Pro, Max, and Ultra accounts. We did not run this test on Team or Enterprise accounts. The test
did not read your chats, documents, or anything you typed. Additionally, we are deleting the information
collected as part of this test. This test has been turned off for all users. Additionally, to remove the
inactive code, update Claude Desktop to the latest version."

"In recent months we observed a spike in account abuse, including concerted efforts to create fake
accounts in bulk and resell them to people who've been banned or live in regions we don't support. In
December 2026, we ran a test designed to help us better identify the accounts behind this activity and
help keep your account secure. We've ended the test for everyone, are deleting the data we collected as
part of it, and are removing the code."

Update notes: Claude Desktop auto-updates unless the user is on Linux or the organization manages
updates; Linux apt users run `sudo apt update && sudo apt upgrade`; managed deployments need IT to
install; manual downloads at claude.ai/download.

## HN discussion highlights (item 51093851, 998 pts)

- [spyspy] "We installed software and gave it access to our entire machines. We even gave it the ability
  to click for us. How could this not end poorly?"
- [skeaker] (on how this differs from ordinary call-home telemetry) "I'd say the keylogger, encrypted
  binary, and silent, no-opt-out rollout with an automatic update. Not even Google has pushed anything
  this malicious."
- [GaryBluto] "It was quite a bold move for them to defend their trojan with 'Don't worry, it doesn't spy
  on your Claude conversations (which could be barely excused as telemetry), just other info about your
  computer.'"
- [FabCH] "Keylogger and actively scanning for open RDP and SSH are first steps in active [exploitation]"
- [puttycat] (deflection) "Not to defend this in any way but how is this different from any other
  call-home telemetry?"
- [stronglikedan] "it's like all companies converge on shadiness after a certain point"
- [pier25] "It has been proven again and again including in court they're liars and cheaters. And this is
  only the stuff we know about."

## Assessment

The vendor statement is the first official acknowledgment in this episode and it narrows several claims:
fewer than 10% of consumer-tier accounts, no Team/Enterprise coverage, no reading of chats/documents at
the chat layer, collected data being deleted, code removed. It does not address the reverse-engineering
reports of an encrypted, auto-updating, no-opt-out module that probed the host itself (open RDP/SSH
enumeration, keystroke-adjacent collection) — that gap is the substance of the HN objection. The
third-party checker (Umber-Finch-check) exists precisely because users cannot verify the vendor's
"turned off for all users" claim from the client alone.
