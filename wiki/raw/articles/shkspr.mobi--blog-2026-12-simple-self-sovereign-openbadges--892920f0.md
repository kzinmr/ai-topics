---
title: "Simple Self-Sovereign OpenBadges (V2)"
url: "https://shkspr.mobi/blog/2026/12/simple-self-sovereign-openbadges/"
fetched_at: 2026-12-10T10:00:25.052030+00:00
source: "shkspr.mobi"
tags: [blog, raw]
---

# Simple Self-Sovereign OpenBadges (V2)

Source: https://shkspr.mobi/blog/2026/12/simple-self-sovereign-openbadges/

I always thought OpenBadges were too complex for mere mortals to understand. I was wrong. Here's an extremely simple way to host and issue your own "OpenBadges" using the V2 standard. This will let you issue images and links which contain Verifiable Claims with the minimum of fuss.
This is 100% free. You do not need to pay a provider to generate, store, or issue badges.
Key Concepts
Issuer
Badge
Recipient
Verifiable Badge Image
Verifying the OpenBadge
Examples
JSON Embedded
Mismatched Image
Recipient URl
Problems and Drawbacks
Writing the Metadata into an Image
Next Steps
Further Reading
A Badge is a generic award - for example "Completed the 'Introduction To Cookie Eating' training".
A Badge is represented by a picture stored on a website.
An Issuer can create whichever Badges they want, for any sort of purpose.
An Issuer publishes a Claim which says that they have awarded the Badge to a specific Recipient.
An Issuer inserts that Claim into an picture - this is known as "Baking".
An Issuer gives a picture of the Baked Badge to the Recipient.
The Recipient can share that Baked Badge with people and those people can verify the claim inside it.
A
Verifier
looks at the metadata in the Badge and verifies that it was issued by the
Issuer
to the
Recipient
.
So you want to issue an OpenBadge to someone? For this example, you have a domain called
https://example.com/
Add this JSON document to
https://example.com/badges/issuer
Copied JSON to 📋
⧉
JSON
{
"@context"
:
"https://w3id.org/openbadges/v2"
,
"type"
:
"Issuer"
,
"id"
:
"https://example.com/badges/issuer"
,
"name"
:
"Institute of Examples"
,
"url"
:
"https://example.com/"
,
"email"
:
"openbadges@example.com"
}
The
id
must
match the URl where the document is stored.
A badge is the award you want to give one or more people.
Store this JSON document at
https://example.com/badges/class/def-456
Copied JSON to 📋
⧉
JSON
{
"@context"
:
"https://w3id.org/openbadges/v2"
,
"type"
:
"BadgeClass"
,
"id"
:
"https://example.com/badges/class/def-456"
,
"name"
:
"Brave Little Toaster Award"
,
"description"
:
"For courage in the kitchen"
,
"image"
:
"https://example.com/example.png"
,
"criteria"
:
{
"narrative"
:
"Awarded only to the best kitchen appliances!"
}
,
"issuer"
:
"https://example.com/badges/issuer"
,
"tags"
:
[
"bravery"
,
"courage"
]
}
The
id
must
match the URl where the document is stored.
You will also need to upload an image to
https://example.com/example.png
. That is the generic image for the badge.
The Issuer publishes an assertion that the Recipient (identified by an email address) has been awarded this specific badge.
Store this JSON document at
https://example.com/badges/assertion/abc-123
Copied JSON to 📋
⧉
JSON
{
"@context"
:
"https://w3id.org/openbadges/v2"
,
"type"
:
"Assertion"
,
"id"
:
"https://example.com/badges/assertion/abc-123"
,
"recipient"
:
{
"type"
:
"email"
,
"hashed"
: true,
"salt"
:
"ippDybSUd1Kh7A5LmTl7dHo3"
,
"identity"
:
"sha256$4761b98000bf4c1d9ed1de9a92007ed956a737fe355e7ebbbf8a624fc7465b6f"
}
,
"badge"
:
"https://example.com/badges/class/def-456"
,
"image"
:
"https://example.com/example.png"
,
"issuedOn"
:
"2026-11-25T12:34:56+00:00"
,
"verification"
:
{
"type"
:
"hosted"
}
}
The
id
must
match the URl where the document is stored.
The Recipient's identity is stored behind a one-way hash for privacy. If someone wants to verify that the badge was issued to a specific email address, they will need to calculate the hash using something like:
Copied PHP to 📋
⧉
PHP
echo
"sha256$"
.
hash
(
"sha256"
,
$email
.
$salt
);
Try it yourself using the email
hello@example.com
It is also possible to
use the Recipient's URl or Telephone number
instead of their email address.
You can issue a custom version of the generic badge image. Within the image's metadata must be this:
Copied ITXT to 📋
⧉
ITXT
openbadges : https://example.com/badges/assertion/abc-123
The name of the property
must
be
openbadges
in lowercase ASCII. The value can either be a URl pointing to the JSON document, or the whole JSON document itself.
The
iTXt specification
is a bit complex. Most image manipulation libraries don't allow you to insert arbitrary metadata into a file. So you may have to insert it manually.
The Recipient emails their cool looking badge and email address to the Verifier.
The Verifier upload it to a service like
https://badgecheck.io/
or
https://www.virtualbadge.io/resources/open-badges-validator
The service looks at the EXIF and gets the OpenBadges URl.
The service retrieves the URl to get the assertion document.
The service hashes the Recipient's provided email with the salt found in the assertion document.
The service shows whether the Recipient's details match what's in the assertion document.
The service shows the badge image
from the server
.
Download this image:
Upload it to
https://www.virtualbadge.io/resources/open-badges-validator
You should see that this badge passed all verification checks.
This image has the full JSON assertion embedded as metadata:
Download the image then run it through an EXIF tool, it will show you the full claim. Upload it to
https://app.myopenbadge.com/validator
to see if it works.
An Issuer has awarded this Recipient a lowly silver Badge. The Recipient has been naughty and changed the colour of their Badge to gold.
What happens when a Verifier uploads it to
https://badgecheck.io/
? It should show the image of the Badge which is stored on the server - not the one supplied by the Recipient.
In this Badge, the Recipient's URl is verified, not their email address.
Upload it to
https://badgecheck.io/
and set the URl to
https://shkspr.mobi/blog/
- the URl must be an exact match. You cannot leave off the trailing slash.
Although I like the idea of using Linked Data in this way, this implementation of OpenBadges has a few shortcomings:
No cryptographic signatures. Because this is a "hosted" verification, it relies on the website being available. If the Issuer's website stops working, it is impossible to verify the badge.
No opt-in. An Issuer can create a badge for
anyone
. I can award you the "stinkiest fart" badge and you have no way to reject it.
No accreditation. An Issuer could register
oxford-univarsity-badges.uk
but that doesn't mean it's the genuine Oxford University. Similarly, I can set up "The Cambridge School of Blockchain Science Investigations" but that hasn't been accredited by anyone.
No way to update the Recipient's details. If an OpenBadge was issued to your work email address, you may lose it if you change jobs.
No variation on identifiers. If there's even a slight misspelling of the Recipient's email or URl then verification will fail.
No persistence. The Issuer can change the name, image, and details of the badge at any time. Your "10/10 Good Boy" award can silently be downgraded to "Naughty Dog!"
No easy way to write iTXt metadata to a PNG.
Some languages make it easy. Here's Python:
Copied Python 3 to 📋
⧉
Python 3
from
PIL
import
Image
from
PIL.PngImagePlugin
import
PngInfo
with
Image.
open
(
"badge.png"
)
as
img:
    metadata
=
PngInfo()
    metadata.add_itxt(
"openbadges"
,
"https://example.com/badges/assertion/abc-123"
)
    img.save(
"badge_metadata.png"
,
format
=
"PNG"
,
pnginfo
=
metadata)
With PHP it is more difficult, with some bit twiddling involved:
Copied PHP to 📋
⧉
PHP
//  Read the raw bytes of the file.
$raw
=
file_get_contents
(
"badge.png"
);
//  Unpack as binary.
//  IHDR is the image header - https://www.libpng.org/pub/png/spec/1.2/PNG-Chunks.html
$ihdrLen
=
unpack
(
"N"
,
substr
(
$raw
, 8, 4 ) )[1];
$pos
= 16 +
$ihdrLen
+ 4;
//  iTXt
//  Keyword and text are separated by nulls to show no compression and no language or translation.
$payload
=
"openbadges"
.
"\x00\x00\x00\x00\x00"
.
"https://example.com/badges/assertion/abc-123"
;
//  Pack the string and use a CRC32 checksum.
$chunk
=
pack
(
"N"
,
strlen
(
$payload
)) .
"iTXt"
.
$payload
.
pack
(
"N"
,
crc32
(
"iTXt"
.
$payload
) );
//  Insert the new chunk into the header.
$newPNG
=
substr
(
$raw
, 0,
$pos
) .
$chunk
.
substr
(
$raw
,
$pos
);
file_put_contents
(
"output.png"
,
$newPNG
);
Later this week I'll publish a post about implementing
JSON Web Signatures
to add cryptographic proof to the badges. That'll also cover OpenBadges V3.
