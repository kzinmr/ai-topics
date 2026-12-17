---
title: "Variable Tab Widths in Pure CSS"
url: "https://shkspr.mobi/blog/2026/12/variable-tab-widths-in-pure-css/"
fetched_at: 2026-12-17T10:00:46.186228+00:00
source: "shkspr.mobi"
tags: [blog, raw]
---

# Variable Tab Widths in Pure CSS

Source: https://shkspr.mobi/blog/2026/12/variable-tab-widths-in-pure-css/

All real programmers use tabs to indent their code
. Holding down the spacebar until things look right is a mug's game. The joy of tabs is that you can set their width to match your mood, screen size, or style-guide
.
CSS has a
tab-size
property
- you'll
never
guess what it does
!
This block of pseudo-code has a manually set tab-size of 3.
function example() {
	if ( a == b ) {
		return true;
	}
}
Here's the same text, but with the tabs set to a mere 5px
.
function example() {
	if ( a == b ) {
		return true;
	}
}
Wouldn't it be great if a user could manually set their preferred tab-width on code samples they see around web
? Here's a way to do that using
only
CSS. No JavaScript required.
CSS allows the browser to get the value of
some
elements - checkboxes, radio buttons, and selects. It isn't possible to use a number input; the DOM doesn't update when a user interacts with them. It's also possible, with some faff, to use a range.
Here's a demo using radio buttons
:
The CSS is pretty simple:
Copied CSS to 📋
⧉
CSS
#
radio-1
:checked ~
#demo1
{
--size
:1;
}

#
radio-2
:checked ~
#demo1
{
--size
: 3;
}

#
radio-3
:checked ~
#demo1
{
--size
: 8;
}
#demo1
{
tab-size
:
var
(
--size
);
}
If the
tab-size
is unitless, the default unit is one space in the current font. You can do
calc()
on it, if you want a specific pixel width.
Here's something using a select / option group.
Tab Size:
1 space
2.5 spaces
9 spaces
function example() {
	if ( a == b ) {
		return true;
	}
}
Again, the CSS is straightforward:
Copied CSS to 📋
⧉
CSS
#select-demo:has( option[value="1"]:checked )
{
--option-size
: 1;
}
#select-demo:has( option[value="2.5"]:checked )
{
--option-size
: 2.5;
}
#select-demo:has( option[value="9"]:checked )
{
--option-size
: 9;
}
#demo2
{
tab-size
:
var
(
--option-size
);
}
Both of the above approaches suffer from the fact they're rather manual. You'll need to exhaustively list all the tab sizes you want - and users can't enter arbitrary data.
This is complex, fiddly, and annoying. But it does look
magical!
Temani Afif has published
Update CSS variables using range slider on CSS Tip
- this code is lightly adapted from it.
tab-size:
function example() {
	if ( a == b ) {
		return true;
	}
}
This (ab)uses CSS's new
Scroll-Driven Animation
. I'll be honest, I'm only hazy on how it works
. Basically, you have to hijack the scroll of the range slider and then calculate a tab sized based on it.
Here's the CSS.
Copied CSS to 📋
⧉
CSS
@property --_f
{
syntax
: "<number>";
inherits
: true;
initial-value
: 0;
}
:root
{
--range-tab-size
:
calc
( 25 *
var
(
--_f
) );
timeline-scope
:
--_f
;
animation
: linear both;
animation-name
:
--_f
;
animation-timeline
:
--_f
;
animation-range
: entry 100% exit 0%;
}
@keyframes --_f
{
	0%
{
--_f
: 1
	}
}
input[type="range"]::-webkit-slider-thumb
{
view-timeline
:
var
(
--timeline
) inline;
}
input[type="range"]::-moz-range-thumb
{
view-timeline
:
var
(
--timeline
) inline;
}
label::after
{
counter-reset
: variable
var
(
--range-tab-size
);
content
:
counter
(variable);
}
#demo3
{
tab-size
:
var
(
--range-tab-size
);
}
As you've probably noticed, this doesn't do neat monospace tabbing. You can use CSS's
round()
function if you want that. The value is set as a percentage of the total width of the page
not
the width of the scrollbar - so it might behave strangely on small or large screens. As it is fairly new, it might not work on all browsers (hence the vendor prefixes).
CSS	is	a	useful	and	versatile	programming	language	with	many	interesting	features.
