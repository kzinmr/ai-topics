---
title: "GPT-6.2 Astra autonomously identifies the artist of an anonymous 1808 sketchbook"
source: "https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical"
hn: "https://news.ycombinator.com/item?id=50643158"
collected: 2026-11-28
type: article
sha256: 2c44cdfc142b6b4f426f66ec75ce1a3fe2dce8644611bb8c7f2491713bf2d5ef
---

# GPT-6.2 Astra autonomously identifies the artist of an anonymous 1808 sketchbook

Source: https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical
Author: Mark Humphries (Generative History), published Nov 24 2026
HN: https://news.ycombinator.com/item?id=50643158 (459 pts, 289 comments — original thread;
the Nov 27 re-post 50667744 at 167 pts had 1 comment, dang moved discussion to the earlier item)

## Summary

A historian who had worked on the problem for years gave **GPT-6.2 Astra** a "throwaway" prompt in
goal mode (Ultra effort) and it identified, **in 22 minutes and 1 second**, the creator of an
anonymous 1808 travel sketchbook held at Yale's Beinecke Library — a document that had stayed
anonymous for over 200 years.

## Setup

The sketchbook: mottled leather cover, 84 pages, 34 with pencil/ink/watercolour drawings, recording
a March–August 1808 journey from Montreal to Fort William and back. Yale bought it from an
antiquarian bookseller in 2020. It is important because it uniquely depicts Great Lakes locations
destroyed only a few years later. Three of the drawings are dated; captions are short but the
handwriting is highly distinctive (capitals extending forward under the line, long-tailed d's that
curl back to embrace the whole word).

Why it was considered unsolvable: the route was **routine** — hundreds of canoes and bateaux made the
same journey every year, so the artist could be any of several thousand people. Only a tiny fraction
of the written sources survive, they are handwritten, largely un-indexed and un-transcribed, and
scattered across dozens of archives. Without a name, there is no place to start.

The author's own "help" (mentioning two candidate names, Kendall and Berczy) sent the model on a
brief wild-goose chase.

## The result

Astra returned: **"Louis-Guy-Charles-Guillaume de Rohan-Chabot, vicomte de Chabot (1780–1875),
probably made the travel drawings."** It additionally proposed a falsification test: order copies of
a **microfilmed diary of Chabot's trip**, found in an archival inventory held in the Special
Collections of **Cleveland State University**.

The author had never heard of Chabot. Follow-up research: a minor French aristocrat and Irish
landowner whose family was displaced by the French Revolution; in exile he became a British Army
officer and spent most of 1808 in Canada as Deputy Adjutant General. His daughter later married the
Marquis de Lafayette's grandson; the family papers were lost until a descendant rediscovered them in
1984. The only scholarly reference to his 1808 Canadian trip is a paragraph in George Nelson's
journals, edited by Harry Duckworth (*Friends, Foes, and Furs*, 2019): "A Great Personage is said to
have come to Fort William by the name of Count de Chabot." Duckworth, described as having
encyclopedic knowledge of fur-trade sources, had given Chabot no thought.

## Verification

The author ordered the journal anyway. It has two parts: Lower Canada travels (private family
archive in France) and the Upper Country journey (microfilmed by the Library of Congress as part of
the Lafayette papers, orderable from Cleveland State).

- The handwriting matched the sketchbook's distinctive letter forms.
- The Upper Country diary's itinerary **placed the diarist in the same places on the same days** as
  the dated drawings.
- **The clinching evidence**: on 18 June 1808, after Chabot's canoe reached Fort St. Joseph, he wrote
  **"I took a sketch"** and then described exactly the view of the fort depicted in the matching
  drawing ("X never marks the spot").

How the model learned of the diary remains unclear; it traced the finding to a **single footnote in a
2014 PhD thesis** on aristocratic refugee families fleeing the French Revolution, by historian
Juliette Reboul — nowhere a fur-trade historian would look.

## Bonus find

The journal itself is ~162 notebook pages and is a major discovery in its own right: extended study
of Niagara Falls (no images of it survive in the sketchbook, so other drawings may exist elsewhere),
plus attached excerpts from long-destroyed North West Company papers, journals and letters shedding
new light on fur-trade business and social structure, Indigenous ethnography, and the origins of the
Masson Collection, "one of the most historic and important document collections in Canada."

## Other Astra observations in the post

- Astra is "especially well suited to long-running, open-ended tasks"; results were "remarkably
  reliable and consistent". The author had it examine and correct an **8,002-row CSV transcription**
  of the *Shipboy & Henry* daybook, verifying handwritten arithmetic against 353 images in a few
  hours — a task GPT-6 Astra and Fable 5 both completed less thoroughly.
- **Prose quirk**: Astra "sometimes communicates in a weird way, writing backwards-speak, riddle-like
  answers that seem wrong at first glance but turn out to be technically correct", like "a formal
  legal disclaimer [...] written in a friendly, colloquial way" — while the underlying work product is
  always sound. The author's hypothesis: a post-training regime optimised toward deterministic tasks
  like mathematical proofs makes the prose weird precisely when it must communicate a conclusion from
  **incomplete evidence** — normal in non-deterministic domains, a warning sign in maths.
- Framing: the author situates this in the Nov 2026 AI-math wave (Navier–Stokes solved in September;
  Levent Alpöge's Riemann Hypothesis proof verifiable in Lean but not yet understood by human experts;
  Anthropic's unheralded VP-vs-VNP solution) and asks whether the same research-and-discovery process
  generalises **outside deterministic domains**. His answer: it is starting to.

## Notes on evidence quality

- Single author, self-published (Substack), and he is the beneficiary of the discovery. Independent
  archival confirmation (the "I took a sketch" entry) is described in detail and is checkable.
- "How GPT-6.2 Astra actually learned about it remains a bit unclear" — the provenance of the key
  lead is not established, which matters for reproducing the method.
