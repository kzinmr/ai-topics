---
title: "Dec '26 Notes - Susam Pal"
url: "https://susam.net/26l.html"
fetched_at: 2026-12-23T10:00:33.139202+00:00
source: "susam.net"
tags: [blog, raw]
---

# Dec '26 Notes - Susam Pal

Source: https://susam.net/26l.html

Dec '26 Notes
By
Susam Pal
on 28 Dec 2026
Hello!  After six months of no blogging, I am back with
  my
monthly notes
.  My last notes
  were posted in
April
this year.  Then I got
very busy with my academic studies
and
  had no time for blogging.  After completing the academic work, I
  decided to improve on my Common Lisp program that renders this
  website.  That, unfortunately, took much longer than I expected.  I
  eventually completed that activity earlier this month, so now I am
  back with this monthly update.  Here are the updates.
TODO
I often write technical and academic notes using LaTeX.  I typically
  typset them using the LaTeX
report
class with
  the
a5paper
option.  I find the A5 size quite
  convenient while reading the rendered documents on laptops as mobile
  phones.  Being able to read the documents conveniently on mobile
  phones is quite important to me because I often review these
  documents while I am travelling.
The
report
class leaves a lot of vertical space around
  the chapter titles.  While this looks really good in A4 documents,
  it feels like a waste of precious vertical space in A5 documents.
  To make good use of this vertical space, I have recently begun using
  following snippet to make the chapter headings more compact.
\makeatletter
\patchcmd{\@makechapterhead}{50\p@}{-50pt}{}{}
\patchcmd{\@makechapterhead}{20\p@}{10pt}{}{}
\patchcmd{\@makechapterhead}{40\p@}{20pt}{}{}
\patchcmd{\@makeschapterhead}{50\p@}{-40pt}{}{}
\patchcmd{\@makeschapterhead}{40\p@}{20pt}{}{}
\makeatother
The first three patches to
\@makechapterhead
reduce the
  space before the chapter number, between the chapter number and
  title and after the chapter title, respectively.  Similarly, the
  last two patches to
\@makeschapterhead
reduce the space
  before and after the title of an unnumbered chapter.  This takes
  care of unnumbered chapters created explicitly with
\chapter*
as well as the automatically generated
  headings such as those for the table of contents, list of figures
  and list of tables.  Here is a minimal and complete document if you
  want to experiment with this.
