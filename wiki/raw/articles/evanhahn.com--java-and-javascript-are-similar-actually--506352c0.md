---
title: "Java and JavaScript are similar, actually"
url: "https://evanhahn.com/java-and-javascript-are-similar-actually/"
fetched_at: 2026-12-03T10:00:45.291162+00:00
source: "evanhahn.com"
tags: [blog, raw]
---

# Java and JavaScript are similar, actually

Source: https://evanhahn.com/java-and-javascript-are-similar-actually/

Java and JavaScript are similar, actually
I am here to perform the forbidden comparison.
Everyone says that JavaScript has nothing to do with Java, even though their names are similar:
This long-held belief is, in my opinion, inaccurate. Java and JavaScript have a lot in common.
Wake up to the truth!!!
They have similar syntax
According to JavaScript’s creator
, “the
diktat
from upper engineering management was that the language must ’look like Java’.” This happened! JavaScript looks like Java!
A lot of code works
identically
in the two languages.
Comments are identical:
// Single-line comments are the same.
/** Block comments are also the same. */
Many expressions work the
exact same way
:
"Hello world"
12 + 34
true
&&
false
myObject.myMethod(1, 2, 3);
Conditionals are also
identical
:
if
(coinflip()) {
return
"heads"
;
}
else
{
return
"tails"
;
}
Variable declaration
can
be the same. This line works in both languages:
Many code snippets aren’t identical, but they’re similar. And they’re even more similar if you put TypeScript in the mix:
Java
TypeScript
for (var age : ages) {
System.out.println(age);
}
for (const age of ages) {
console.log(age);
}
class Person {
private String name;
public Person(String name) {
this.name = name;
}
public String getName() {
return name;
}
}
class Person {
private name: string;
constructor(name: string) {
this.name = name;
}
public getName(): string {
return this.name;
}
}
list.stream()
.filter(x -> x > 5)
.map(x -> x * 2)
.collect(Collectors.toList());
list
.filter(x => x > 5)
.map(x => x * 2);
Many programming languages share C’s syntax—you’ll see these similarities with other languages, too—but the connections run deeper.
Their type systems are similar
I know what you’re thinking: Java has a static type system, and JavaScript does not.
But! TypeScript augments JavaScript with static types, and is the
de facto
way to write modern JS. So yes—JavaScript doesn’t technically have static types, but it does in practice.
Even without static typing, their type systems have many other similarities.
They use primitive and reference types
According to
the Java spec
, “There are two kinds of types in the Java programming language: primitive types and reference types.” This is exactly the same as JavaScript.
Both languages also have wrappers around primitive types. Though the specific types are different, the behavior is similar.
They have (auto)boxing
In Java, you can have a primitive type or an object wrapper around one. Converting a primitive type to a wrapper type is called “boxing”.
// Java
var
primitive = 123;
var
reference = Integer.valueOf(123);
JavaScript also has primitive values and explicit wrapper objects:
// JavaScript
const
primitive =
123
;
const
reference =
new
Number(
123
);
You often encounter these wrapper objects through “autoboxing”. Autoboxing implicitly converts primitives to objects. The conversion contexts and semantics differ, but they both work similarly:
// Java
var
primitive =
true
;
Boolean reference = primitive;
// Autoboxing happens here.
reference.toString();
// JavaScript
const
primitive =
true
;
primitive.toString();
// Autoboxing happens here.
Strings use UTF-16 and share methods
Strings work very similarly in both languages. In addition to being immutable in both, they have a number of similar methods:
.toUpperCase()
,
.toLowerCase()
,
.substring()
,
.indexOf()
,
.split()
, and many more.
They also both use UTF-16, so they have weird behavior like this:
// In JavaScript...
"🌸"
.length;
// => 2
// In Java...
"🌸"
.length();
// => 2
(For more on UTF-16, see
“Why does ‘👩🏾‍🌾’ have a length of 7 in JavaScript?”
.)
If you know how to use strings in one language, you probably know how to use them in the other. They’re really not that different.
Numbers and
Math
are similar, too
Java has a bunch of numeric primitives where JavaScript only has the
number
type. (JS also has
bigint
, which is rarely used.) But Java’s
double
and JavaScript’s
number
are both 64-bit IEEE 754 floating-point values:
// Java or JavaScript (identical)
0.1 + 0.2
// => 0.30000000000000004
Their
Math
APIs are also very similar:
Math.max(3, 7);
// => 7
Math.sqrt(81);
// => 9
Math.PI;
// => 3.141592653589793
They both have classes and inheritance
Though Java is the
Kingdom of Nouns
, both languages support classes and inheritance:
class
syntax, constructors, instance and static members,
new
,
this
,
extends
,
super
, and method overrides.
TypeScript adds even more similarity with
abstract
classes,
implements
, and
private
/
public
access modifiers.
Their internals are different, but you can ignore that most of the time. If you know how classes work in Java, you can probably apply that to JavaScript, or vice versa.
They have similar runtimes
The two languages’ runtimes also have a lot in common:
Garbage collection:
Neither the programmer nor compiler deallocates memory. This is in contrast to languages like C, Rust, and Swift, which have different memory management strategies.
Just-in-time (JIT) compiled:
Mainstream engines compile hot paths to native machine code.
Fairly ubiquitous:
I think Java fell short of its “write once, run anywhere” slogan. But I can’t deny that the JVM is widely available and powers a massive number of computer systems—just like JavaScript.
Compile targets for other languages:
There are a number of JVM languages like Clojure, Kotlin, and Scala. JavaScript’s most popular counterpart is probably TypeScript, but there are others like PureScript and ReScript. The languages have been separated from their runtimes, at least somewhat.
They have DOM support (!!)
I came across a package called
org.w3c.dom
when researching this post. It turns out that Java also supports Document Object Model APIs, just like JavaScript does in the browser. Here’s some code that is
identical
in both languages:
// Add a new <li> element to the first <ul>.
var
ul = document.getElementsByTagName(
"ul"
).item(
0
);
var
li = document.createElement(
"li"
);
li.appendChild(document.createTextNode(
"wake up sheeple"
));
ul.appendChild(li);
This surprised me! I know that JavaScript is the language of the web, but it turns out that Java is competitive!
They have improved a lot in the last decade
I don’t know what’s more popular: hating on JavaScript or hating on Java. (Another similarity!) But many of these haters last used the language in the early 2000s, when these languages were, broadly speaking, pretty bad. They’re way better now!
In JavaScript, we got classes, modules, a big package registry, a bigger standard library, and better versions of common constructs like variable and function declarations.
In Java, we got
var
, records, text blocks, pattern matching and switch expressions, and virtual threads.
If you dislike these languages but you haven’t tried them recently, you might be pleasantly surprised. You’ll almost certainly acknowledge that they’ve improved (even if you’re still a hater).
Wake up to the truth!!!
I understand the benefit of saying things like, “Java and JavaScript have nothing in common.” Many of us have been approached by someone (well-meaning, usually) who doesn’t know the difference, and it causes some confusion.
But these languages are actually pretty similar! Certainly a lot more similar than C and C#, in my opinion.
I think it’s inaccurate to say “Java is to JavaScript as ham is to hamster.” My suggestion: Java is to JavaScript as the guitar is like the bass guitar.
