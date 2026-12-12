---
title: "Simple Self-Sovereign OpenBadges (V3)"
url: "https://shkspr.mobi/blog/2026/12/simple-self-sovereign-openbadges-v3/"
fetched_at: 2026-12-12T10:00:18.257022+00:00
source: "shkspr.mobi"
tags: [blog, raw]
---

# Simple Self-Sovereign OpenBadges (V3)

Source: https://shkspr.mobi/blog/2026/12/simple-self-sovereign-openbadges-v3/

This blog post describes how to generate a cryptographically signed OpenBadges V3 document with the minimal number of external dependencies. Currently the badges are valid, but can't be imported into digital wallets like Credly.
This is fairly stream-of-conscious and was written by a fallible human without help from an AI.
What's this all about?
Signatures
Encoding the public key
Encoding the data
Sign the data
Wait! This doesn't prove anything!
Who DID What?
Putting It All Together With A Lovely Bit Of Python
That still isn't enough!
OpenBadges are a type of Verified Credential. They allow an Issuer (like an educational establishment) to award a Badge (e.g. a First Aid Qualification) to a Recipient (typically a student).
An OpenBadge consists of two parts.
A JSON representation of the credential. This describes who the issuer is, what the credential is for, and to whom it was awarded.
A cryptographic signature. This proves the issuer awarded this specific credential to that specific person, and that the data haven't been tampered with.
I've adapted this example Badge from the ones in the
official spec
. It describes a Badge, who issued it, to whom it was issued, and some other metadata. Hopefully the credential part is self explanatory, if a little verbose.
Copied JSON to 📋
⧉
JSON
{
"@context"
:
[
"https://www.w3.org/ns/credentials/v2"
,
"https://purl.imsglobal.org/spec/ob/v3p0/context-3.0.3.json"
]
,
"id"
:
"https://example.com/credentials/123"
,
"type"
:
[
"VerifiableCredential"
,
"OpenBadgeCredential"
]
,
"issuer"
:
{
"id"
:
"https://example.com/issuers/456"
,
"type"
:
[
"Profile"
]
,
"name"
:
"Example Corp"
}
,
"validFrom"
:
"2026-11-28T15:04:57.000Z"
,
"name"
:
"Example Badge"
,
"credentialSubject"
:
{
"id"
:
"https://personal-website.example/username"
,
"type"
:
[
"AchievementSubject"
]
,
"identifier"
:
{
"type"
:
"IdentityObject"
,
"identityHash"
:
"username@email.example"
,
"identityType"
:
"emailAddress"
,
"hashed"
: false,
"salt"
:
"null"
}
,
"achievement"
:
{
"id"
:
"https://example.com/achievements/789"
,
"type"
:
[
"Achievement"
]
,
"criteria"
:
{
"narrative"
:
"Awarded for example purposes."
}
,
"description"
:
"This is an example badge."
,
"name"
:
"Example"
,
"image"
:
{
"id"
:
"https://example.com/badge.png"
,
"type"
:
"Image"
,
"caption"
:
"Alt text describing the image."
}
}
}
}
The simplest way to cryptographically sign the Badge is using JSON Web Tokens (JWT).
As with any form of cryptographic signing, you'll need a public/private keypair. The public key is published for the world to see and is used to verify the signature. The private key is for signing and must be kept secret.
The public key needs to be encoded as a
JSON Web Key
(JWK). There are lots of tools for creating these - you can use
https://mkjwk.org/
or generate your own.
A JWT consists of three parts.
Header describing the public key.
Data being signed.
Signature.
Each part is Base64URl encoded then concatenated with a
.
character.
NOTE!
Base64URl is subtly different from normal Base64
. The
+
is replaced by
-
, the
/
by
_
, and all
=
characters are removed.
Here's a typical public key in a suitable format for a JWT:
Copied JSON to 📋
⧉
JSON
{
"alg"
:
"RS256"
,
"typ"
:
"JWT"
,
"jwk"
:
{
"kty"
:
"RSA"
,
"use"
:
"sig"
,
"n"
:
"rXjBu7Av…"
,
"e"
:
"AQAB"
}
}
It can be Base64URl encoded with:
Copied PHP to 📋
⧉
PHP
$json
=
json_encode
(
json_decode
(
'{ "alg": "RS256", …'
) );
$b64
=
base64_encode
(
$json
);
$header
=
str_replace
( [
"+"
,
"/"
,
"="
], [
"-"
,
"_"
,
""
],
$b64
);
It's worth re-encoding the JSON string to make sure it is syntactically correct and minified.
Cryptographic signatures are a bit of a nightmare when it comes to JSON. Normally a signature is calculated based on the raw bytes of the data - but a JSON file might be re-ordered, have tabs changed into spaces, or otherwise manipulated while still being logically identical.  Therefore, it is usually simplest to re-encode the JSON before signing it.
The process is the same as before, re-encode, then Base64URl encode.
Copied PHP to 📋
⧉
PHP
$json
=
json_encode
(
json_decode
(
'{"@context":["https://www.w3.org/ns/credentials/v2", …'
) );
$b64
=
base64_encode
(
$json
);
$payload
=
str_replace
( [
"+"
,
"/"
,
"="
], [
"-"
,
"_"
,
""
],
$b64
);
The signature verifies both the header and payload:
Copied PHP to 📋
⧉
PHP
$data
=
"{$header}.{$payload}"
;
Here's some bare-bones PHP which will generate a signed JWT for some example JSON data. Note, it doesn't save the private key anywhere - don't use this in production!
Copied PHP to 📋
⧉
PHP
<?php
function
b64urlEncode
(
string
$data
):
string
{
$b64
=
base64_encode
(
$data
);
return
str_replace
(
search
: [
"+"
,
"/"
,
"="
],
replace
: [
"-"
,
"_"
,
""
],
subject
:
$b64
);
}
$privateKey
=
openssl_pkey_new
([
"private_key_type"
=>
OPENSSL_KEYTYPE_RSA
,
"private_key_bits"
=> 2048,
]);
$details
=
openssl_pkey_get_details
(
$privateKey
);
$publicJwk
= [
"alg"
=>
"RS256"
,
"typ"
=>
"JWT"
,
"jwk"
=> [
"kty"
=>
"RSA"
,
"use"
=>
"sig"
,
"n"
=>
b64urlEncode
(
$details
[
"rsa"
][
"n"
]),
"e"
=>
b64urlEncode
(
$details
[
"rsa"
][
"e"
]),  
    ]
];
$data
= [
"example"
=>
"data"
];
$header
=
b64urlEncode
(
json_encode
(
$publicJwk
) );
$payload
=
b64urlEncode
(
json_encode
(
$data
) );
$signature
=
""
;
openssl_sign
(
"{$header}.{$payload}"
,
$signature
,
$privateKey
, OPENSSL_ALGO_SHA256);
$b64Sig
=
b64urlEncode
(
$signature
);
echo
"\n\n{$header}.{$payload}.{$b64Sig}\n\n"
;
Run that and you'll get a JWT like:
Copied JWT to 📋
⧉
JWT
eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCIsImp3ayI6eyJrdHkiOiJSU0EiLCJ1c2UiOiJzaWciLCJuIjoiLXN5VV8waXMwUlhyLUtJN0RhVHlOWnlUUzIxS2pCRVRIall1T2V2bTRLZGFGbGFwelF2M2gwY05jV3B0eFFfM3pibm81NkhremE1VG84dXZiOUhFbmpLeXF1NkZ1YkZTanFnRWhaeXNnYUhWWi1GUWNyN3cxSTlSTGhRV2hBV3pnTkxxMTFRSHJSQkFKTGFiUE9kRHhDRHJpZ3lWZVBzd3pJVVpjelF0NXNFRDZyRG9kUWNuRXZRa2Z5XzhVZ0dVcjVsS192WG1jMFNOdllubmpwc0VjelBfRjZiRHJfeFQtUmdaa2JKNk5XX3kyVGVkQlpra0ZDZ2hDcFRJWkJhWUtyejlWVVRvNnRLTVp4bm9DaVBSc3BXbjk0NGpxTnh6b0xxdVFoTDlEdjd6VkUyeDhYSmFZc3hTUjZuTThqS3FiTjNOOGFNRWNNeklXUTk5c2dOZmRRIiwiZSI6IkFRQUIifX0.eyJleGFtcGxlIjoiZGF0YSJ9.8euy7RU6o4C6J4F4X95diNJ30oOmEh94SO2Aj18TapOWwxwM4NZNBy_bT6tyrY1ws36HTtUdg2H6wACXwgtecoN6RbtJCph3PWgxfzc5w7XcDYFsa6tqmGCQsmXpj_YADb635L-l6MIiIsocyNHhSBmpUrh7y0wkFtsRvTNaUTQSenM-vdOO72PZzU8WQAThv1HWb0b0MF1vmlLVABOH6q19ksbhsM9OIRoa2Xg5CkTQygL2FiBkrS_ZGGwBLSrgSL98K5BT8uEKyL-Pw4GUhjeLkwbIQx2GR5p18vFTVvFEpmgHv6AE-IEvYrpkk9GbcxUgNcliqxtGhkwchwbhTg
Paste that into a tool like
https://www.jwt.io/
and you'll see the decoded header, payload, and that the signature is valid. Hurrah!
If you add it to an image, you can verify it at
https://badge-validator.org/
- here's an example:
That stores the JWT in the
openbadgecredential
iTXt metadata of the PNG.
All done?
Indeed! All it shows is that
someone
signed that JWT. You can verify that two different claims were signed by the same private key, but that's about it.
So how do we tie the private key back to an identity?
Lots of sources say that Verifiable Credential needs to be wrapped up in a
JWT VC Presentation Profile
.
Copied JSON to 📋
⧉
JSON
{
"iss"
:
"https://example.com/issuers/456"
,
"jti"
:
"https://example.com/credentials/123"
,
"nbf"
: 1795878297,
"sub"
:
"https://personal-website.example/username"
,
"vc"
:
{
"@context"
:
[
"https://www.w3.org/ns/credentials/v2"
,
"https://purl.imsglobal.org/spec/ob/v3p0/context-3.0.3.json"
]
,
        …
But if you do that, sites like Credly.com shit the bed and say the credential is invalid. So do it like this:
Copied JSON to 📋
⧉
JSON
{
"iss"
:
"https://example.com/issuers/456"
,
"jti"
:
"https://example.com/credentials/123"
,
"nbf"
: 1795878297,
"sub"
:
"https://personal-website.example/username"
,
"@context"
:
[
"https://www.w3.org/ns/credentials/v2"
,
"https://purl.imsglobal.org/spec/ob/v3p0/context-3.0.3.json"
]
,
    …
The JWT now explicitly contains the URl of the issuer
in
iss
. That means we can retrieve the public key from that URl. If the online public key doesn't match the one in the JWT, something fishy is occurring. Anyone can sign a claim saying they've been awarded a medal by the King. They may even have a valid public key. But if the key isn't the same as the one at the
iss
, it's a fake.
For an OpenBadge to be valid, the
iss
must
be an
exact
match for the Credentials
issuer→id
.
Except… that
still
doesn't get us all the way there. It turns out
there's nothing in the spec about how to retrieve a public key from a trusted location
.
With the help of
Mike Coats
I was able to work out how to do it.
DID stands for
Decentralised Identifiers
. They are a type of identifier which looks something like this:
did:web:example.com#key-123
The first part
did
says that this string is a Decentralised Identifier. The second part is the "method" - there are
many different methods
. The
web
method has
a specification for how to resolve a DID into a URl
In this case, it means retrieving the document at
example.com/.well-known/did.json
That document contains JSON which describes the public key(s) used by your service. Here's a sample document which has a JWK.
Copied JSON to 📋
⧉
JSON
{
"@context"
:
[
"https://www.w3.org/ns/did/v1"
,
"https://w3id.org/security/jwk/v1"
]
,
"id"
:
"did:web:example.com"
,
"verificationMethod"
:
[
{
"id"
:
"did:web:example.com#key-123"
,
"type"
:
"JsonWebKey"
,
"controller"
:
"did:web:example.com"
,
"publicKeyJwk"
:
{
"kty"
:
"RSA"
,
"n"
:
"nJyCLZv…"
,
"e"
:
"AQAB"
,
"alg"
:
"RS256"
,
"kid"
:
"key-123"
}
}
]
,
"assertionMethod"
:
[
"did:web:example.com#key-123"
]
}
Here is some
VERY BAD
Python. Do not use this in production. It is a proof of concept which will allow you to take an image file "v3.png" and bake in a V3 OpenBadge. This does not store its secrets safely. This is a cryptographic disaster and security nightmare waiting to happen. For educational purposes only!
Start by going to
https://mkjwk.org/
and generating a Public and Private Keypair Set. Do not use them in production. This is just for the test.
Use the details from the Keypair Set to fill in the headers and privateKey in this code. Add in your DID, and make sure you have a
/.well-known/did.json
document as above on your server.
Run it with
uv run v3bake.py
- it will echo a JWT for you to test and bake it into an image called v3baked.png
Copied Python 3 to 📋
⧉
Python 3
# /// script
# dependencies = [
#   "Pillow",
#   "python-jose",
# ]
# ///
headers
=
{
"alg"
:
"RS256"
,
"typ"
:
"JWT"
,
"jwk"
: {
"kty"
:
"RSA"
,
"use"
:
"sig"
,
"e"
:
"AQAB"
,
"n"
:
"YOUR_N_HERE"
,
"kid"
:
"did:web:example.com#key-123"
}
}


privateKey
=
{
"kty"
:
"RSA"
,
"e"
:
"AQAB"
,
"p"
:
"YOUR_P_HERE"
,
"q"
:
"YOUR_Q_HERE"
,
"d"
:
"YOUR_D_HERE"
,
"qi"
:
"YOUR_QI_HERE"
,
"dp"
:
"YOUR_DP_HERE"
,
"dq"
:
"YOUR_DQ_HERE"
,
"n"
:
"YOUR_N_HERE"
}

vc
=
{
"iss"
:
"did:web:example.com"
,
"jti"
:
"https://example.com/credentials1.json"
,
"nbf"
:
1795878297
,
"sub"
:
"https://shkspr.mobi/blog/"
,
#"vc": {
"@context"
: [
"https://www.w3.org/ns/credentials/v2"
,
"https://purl.imsglobal.org/spec/ob/v3p0/context-3.0.3.json"
],
"id"
:
"https://example.com/credentials1.json"
,
"type"
: [
"VerifiableCredential"
,
"OpenBadgeCredential"
],
"issuer"
: {
"id"
:
"did:web:example.com"
,
"type"
: [
"Profile"
],
"name"
:
"Example Badge Provider"
},
"validFrom"
:
"2026-11-28T15:04:57.000Z"
,
"name"
:
"Example Badge"
,
"credentialSubject"
: {
"id"
:
"https://shkspr.mobi/blog/"
,
"type"
: [
"AchievementSubject"
],
"identifier"
: {
"type"
:
"IdentityObject"
,
"identityHash"
:
"username@email.example"
,
"identityType"
:
"emailAddress"
,
"hashed"
:
False
,
"salt"
:
"null"
},
"achievement"
: {
"id"
:
"https://example.com/achievements1.json"
,
"type"
: [
"Achievement"
],
"criteria"
: {
"narrative"
:
"Awarded for example purposes."
},
"description"
:
"This is an example badge."
,
"name"
:
"Example"
,
"image"
: {
"id"
:
"https://example.com/v3.png"
,
"type"
:
"Image"
,
"caption"
:
"Alt text describing the image."
}
            }
        }
#}
}
from
jose
import
jwt
signed
=
jwt.encode(
       claims
=
vc,
          key
=
privateKey, 
      headers
=
headers, 
    algorithm
=
"RS256"
)
print
(
"\n\n-----JWT-------\n\n"
)
print
( signed )
print
(
"\n\n----/JWT-------\n\n"
)
#   Bake the badge.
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
"v3.png"
)
as
img:
    metadata
=
PngInfo()
    metadata.add_itxt(
"openbadgecredential"
, signed )
    img.save(
"v3baked.png"
,
format
=
"PNG"
, pnginfo
=
metadata )
All being well, you should get something like this:
Upload it to
https://vc.1ed.tech/
or
https://badge-validator.org/
and you will see a fully compliant V3 OpenBadge!
OK, but
why
should anyone trust the credentials you offer? I could issue you with a Verifiable Credential which says that you're qualified to practice surgery while skydiving - but as I'm neither an accredited medical school, nor a licenced skydiving instructor, it's a bit pointless. At some point the person assessing your claim will have to decide whether the issuer themselves is trustworthy.
Most websites that display badges will only do so from verified or trusted organisations. So it seems that most OpenBadge providers go through a registry like
Credential Engine
to prove who they are. In fairness, Credential Engine also have an
open source sandbox
if you want to play.
Although Verifiable Credentials are decentralised in theory, they still rely on large players being willing to work with each other to enable OpenBadges to be recognised.
That's rather a disappointing end. Sorry!
