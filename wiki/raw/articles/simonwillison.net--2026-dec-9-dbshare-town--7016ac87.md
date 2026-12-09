---
title: "dbshare.town publishes SQLite databases via AT Protocol and Bluesky"
url: "https://simonwillison.net/2026/Dec/9/dbshare-town/"
fetched_at: 2026-12-09T10:00:48.594241+00:00
source: "simonwillison.net"
tags: [blog, raw]
---

# dbshare.town publishes SQLite databases via AT Protocol and Bluesky

Source: https://simonwillison.net/2026/Dec/9/dbshare-town/

dbshare.town publishes SQLite databases via AT Protocol and Bluesky
9th December 2026
dbshare.town
by Alex Garcia is a neat new platform for sharing SQLite databases on top of Bluesky’s
AT Protocol
distributed social network. AT Protocol is mostly used for social media posts, images, and videos, but the underlying PDS (Personal Data Server) mechanism can host files of other types as well, and the protocol actively supports experimentation with different formats.
dbshare.town
uses this to store public SQLite database files directly on your PDS, and also supports private databases thanks to the new
Spaces mechanism
, which entered public beta
on December 1st
.
Here’s what I see when I’m signed in:
I’ve shared a copy of the
NYC squirrel census
, compiled into a SQLite database. You can see the
dbshare.town page for that here
, but note that the actual data is stored in my PDS. If you click the “Open in Datasette Lite” link you’ll get a URL like this one:
https://lite.datasette.io/?url=https%3A%2F%2Fshimeji.us-east.host.bsky.network%2Fxrpc%2Fcom.atproto.sync.getBlob%3Fdid%3Ddid%253Aplc%253Akft6lu4trxowqmter2b6vg6z%26cid%3Dbafkreide26nce64d5hprjsb24o24m2ha4hsa6uuo5ejzkfbes2b6hih2py%26name%3D%2F3n46v7zz7ud2d.db
Which decodes to:
...?url=https://shimeji.us-east.host.bsky.network/xrpc/com.atproto.sync.getBlob?did=did%3Aplc%3Akft6lu4trxowqmter2b6vg6z&cid=bafkreide26nce64d5hprjsb24o24m2ha4hsa6uuo5ejzkfbes2b6hih2py&name=/3n46v7zz7ud2d.db
That URL for retrieving the SQLite database file from my PDS is stable—the
?did=
is my identity, the
&cid=
is a content hash. I’m not sure what
&name=
is for, it’s not
listed in the getBlob documentation
—maybe it’s there just to ensure the URL ends in
.db
?
Bluesky’s PDS serves open CORS headers (confirmed by my
CORS fetch tester tool
), which means client-side web apps
like Datasette Lite
can directly access files that are hosted there.
Outsourcing file hosting to someone else
Hosting files for other people is a risky business, especially as a free, volunteer-run service.
A guide to potential liability pitfalls for people running a Mastodon instance
is a handy description of some of the challenges involved.
A neat thing about hosting files in a PDS is that the complexity and liability of handling content moderation and DMCA takedown notices is outsourced to the user’s own provider of choice.
Apps like
dbshare.town
work as tools and aggregators, but are not responsible for hosting the content themselves. This makes it feasible for way more people to build interesting file storage and sharing applications without having to engage a lawyer before they launch their service!
A bit more on how it works
You sign into
dbshare.town
using your AT Protocol handle (mine is
simonwillison.net
)—which redirects you to your host (likely Bluesky itself) and presents the following authorization dialog:
Note that it’s requesting Spaces access to
town.dbshare.vault
.
If you view that
dbshare.town/client-metadata.json
file you can see the encoded scopes it’s requesting, pretty-printed here:
atproto
repo:town.dbshare.database
repo:town.dbshare.like
repo:town.dbshare.profile
blob:application/x-sqlite3
blob:image/*
space:town.dbshare.vault
  ?collection=town.dbshare.database
  &action=read_self
  &action=create
  &action=update
  &action=delete
  &manage=create
Those
repo:town.dbshare.
scopes define collections in the user’s repository (a “content-addressed Merkle-tree”,
for what it’s worth
) that the application will be able to write to. This is where your public shared databases will be stored—on your own PDS, not on the
dbshare.town
service.
The
blob:
scopes define the types of files that can be uploaded by the app—here that’s SQLite database files and any type of image.
The
space:town.dbshare.vault
bit is
documented here
. A space is effectively a namespace within your PDS that you can control access to, so it’s private by default but specific AT Protocol users (or groups of users) can be granted permission to access it.
CORS-enabled file uploads
I uploaded a new file through the
dbshare.town
UI and used “copy as curl” to grab the request made by my browser. The uploaded data went directly to my PDS via the
com.atproto.repo.uploadBlob
method:
curl 'https://shimeji.us-east.host.bsky.network/xrpc/com.atproto.repo.uploadBlob' \
  -X 'POST' \
  -H 'Content-Type: application/x-sqlite3' \
  -H 'Accept: */*' \
  -H 'Authorization: DPoP eyJ0e...' \
  -H 'Sec-Fetch-Site: cross-site' \
  -H 'Sec-Fetch-Mode: cors' \
  -H 'Origin: https://dbshare.town' \
  -H 'Content-Length: 835584' \
  -H 'DPoP: eyJhb...' \
  -H 'Priority: u=3, i' \
  -H 'atproto-accept-labelers: did:plc:ar7c4by46qjdydhdevvrndac;redact' \
  --data-raw $'SQLite format 3\x00\x10\x00...'
Being able to sign in with Bluesky / AT Protocol to any web application and then have that application push file uploads directly to your PDS (via a CORS-enabled API, so no need for the application to proxy the file upload) feels like a really useful capability.
