---
title: "Three bugs in Anthropic's verified Rattle parser"
url: "https://modulovalue.com/blog/bugs-in-a-verified-parser/"
source: "modulovalue.com"
author: "Modestas Valauskas"
date: "2026-12-19"
fetched_at: "2026-12-19T11:05:00Z"
hn_discussion: "https://news.ycombinator.com/item?id=50958822"
hn_points: 479
tags: [formal-verification, programming-language, rust, compiler]
source_type: "official_blog"
confidence: high
---

# Three bugs in Anthropic's verified Rattle parser

Author: Modestas Valauskas (modulovalue.com), technical / parsing / theory. Published Dec 19, 2026.
HN: https://news.ycombinator.com/item?id=50958822 (479 points, ~116 comments as of fetch).

## Context

The author found three bugs in the syntax of **Rattle**, a new Rust-like language from Anthropic
whose parser is **formally verified**. Anthropic released Rattle as a research preview together with
**AnTT**, the proof assistant its contracts and proofs are written in.

> "How can a verified parser have bugs?" — the author invokes the old mathematicians-hunting-lions
> joke ("build a small cage, step inside it, and define the rest of the world to be the inside of the
> cage; now the lion is in the cage, and you're outside").

Rattle's correctness proof works the same way: its parser is proved to **agree with its
specification**, where the specification is a grammar written as an executable program. The proof
checks, and the parser does exactly what the specification says — but the specification says
something slightly different from what its authors probably meant.

The author's framing: are these "bugs"? By definition the parser is correct, and programs it rejects
are, formally, not Rattle. But nobody intended a hint before a char literal to break a `match`, or a
supertrait named `spec` to break a trait declaration. The programs are rejected by **accident of how
the specification is written, not by design** — that is what the author calls a bug. All three come
with a "control": a program that differs in a few tokens and *is* accepted.

## The three bugs

### 1. A hint (attribute) before a char/string/byte literal
```rattle
match c {
  #[allow(unreachable_patterns)]
  'a' => 1,   // falsely REJECTED
  _ => 0,
}
```
Replacing `'a'` with `1` makes it accept. A "hint" is an attribute like `#[allow(...)]` that says
nothing about program meaning. Rattle allows hints before match arms, parameters and statements and
drops them. It checks every token of a hint for strays, and that check *also looks at the token right
after the closing `]`*. When that following token is a string, char, or byte literal, the hint is
refused and the whole file fails to parse.

### 2. A trait (supertrait bound) named like a contract keyword
```rattle
trait Shown: spec {}              // falsely REJECTED
trait Shown: spec + Sized {}      // rightly ACCEPTED
```
The words `always`, `canceled`, `panics_only_if`, `spec`, `total_if` start **contract clauses** but
are ordinary identifiers elsewhere. After a list of bounds, the parser stops at such a word followed
by `{`, so that `-> impl Tr always {..}` works. It does this *even after a trait's bounds*, where no
contract clause can grammatically stand — so a supertrait literally named `spec` (as the last bound)
is misread as the start of a contract clause and the declaration fails.

### 3. A `for`-target clause after a bounds list
```rattle
fn f() -> impl Copy for "x86-64-v3" { .. } { 1 }   // falsely REJECTED
fn f() -> impl Copy ensures   { .. } { 1 }          // rightly ACCEPTED
fn f() -> u8      for "x86-64-v3" { .. } { 1 }      // rightly ACCEPTED
```
Two different things start with `for` in Rattle: a **higher-ranked bound** (`for<'a> Fn(&'a u8)`) and
a **contract clause that targets one thing** (`for "x86-64-v3" { .. }`). After a list of bounds, the
parser greedily takes any `for` as the start of another bound, so the target clause is read as a
bound and the file fails. The author notes checking for the `<` that follows a bound's `for` would
have been enough to disambiguate.

## Conclusion / significance

**Formal verification proves a parser does what its specification says. It cannot prove the
specification says what its authors meant.** Rattle's proofs hold, and still a hint before a char
literal breaks a `match`, and a supertrait named `spec` breaks a trait declaration. This is a
"specification gap," not an implementation-vs-spec gap.

The author works on **specification-derived compiler development** and reports finding similar bugs
in **Dart's parser** and the **SQLite parser of `drift`**. The post ends with a consulting pitch for
grammar/parser/spec review.

## Notes
- Primary source fetched server-rendered (no JS block). Confidence: high.
- "Rattle" / "AnTT" as Anthropic languages/proof-assistant come entirely from this single post;
  no Anthropic primary page was available at fetch time — treat naming/features as author-reported.
