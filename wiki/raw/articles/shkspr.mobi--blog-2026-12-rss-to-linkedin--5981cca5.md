---
title: "RSS to LinkedIn - Terence Eden’s Blog"
url: "https://shkspr.mobi/blog/2026/12/rss-to-linkedin/"
fetched_at: 2026-12-14T10:10:49.337944+00:00
source: "shkspr.mobi"
tags: [blog, raw]
---

# RSS to LinkedIn - Terence Eden’s Blog

Source: https://shkspr.mobi/blog/2026/12/rss-to-linkedin/

As a world renowned expert, and winner of the most-handsome B2B sales lead (South West England division), I'm
always
dropping my highly engaging thought-nuggets on LinkedIn so that lesser leaders can learn from my almost-divine wisdom.
The IndieWeb has the concept of
POSSE
- Publish on your Own Site, Syndicate Elsewhere - which is a fancy term for shoving your blog's links on any platform which'll have 'em.
My blog automatically posts to Mastodon, BlueSky, Quibi, MySpace, Threads, and now LinkedIn. Here's how you can do the same. These are light notes to help me remember what I did - you may need to fill in the gaps yourself. No support is provided.
You need to
create a new LinkedIn app
. You'll only be using this for yourself, so you can be a lax as you like with the privacy policy, logo, etc.
The only OAuth2 scope you need is
w_member_social
"Create, modify, and delete posts, comments, and reactions on your behalf".
You then need to generate a Bearer Token - go to
https://www.linkedin.com/developers/tools/oauth/token-generator
and OAuth your account.
This will only be valid for 5,184,000 seconds (2 months). So set a calendar reminder to update this every ~50 days. I found that renewing a token works more reliably in a private window.
I've cobbled together this script from random snippets I've found online. I consider it too trivial to bother formally licencing, but feel free to treat it as
AGPLv3
if that makes you happy.
I use cron to run this once per day, using
uv
. It reads the RSS feed, finds new items, posts a snippet to LinkedIn (including a link), and then saves the GUID of the latest post so it doesn't get shared multiple times.
Copied Python 3 to 📋
⧉
Python 3
# /// script
# dependencies = [
#   "requests",
#   "feedparser",
#   "beautifulsoup4",
#   "python-dotenv"
# ]
# ///
import
os
import
requests
import
feedparser
from
datetime
import
datetime, timedelta, timezone
from
bs4
import
BeautifulSoup
from
dotenv
import
load_dotenv
from
pathlib
import
Path
import
json
# Full path to the script
current_script
=
Path(__file__).resolve()
# The directory containing the script
current_dir
=
current_script.parent

load_dotenv()

FEED_URL
=
"https://example.com/feed/"
SEEN_FILE
=
f
"{current_dir}/seen_guids.txt"
BEARER
=
os.getenv(
"BEARER"
)
URN
=
os.getenv(
"URN"
)
def
check_feed
():
# Load seen GUIDs
seen
=
set
()
if
os.path.exists(SEEN_FILE):
with
open
(SEEN_FILE,
"r"
)
as
f:
			seen
=
{line.strip()
for
line
in
f}
# Fetch feed
try
:
		resp
=
requests.get(FEED_URL,
timeout
=
30
)
		feed
=
feedparser.parse(resp.content)
except
:
#print("feed failure")
return
# Exit is feed fails
# Only use posts less than two hours old.
limit
=
datetime.now(timezone.utc)
-
timedelta(
hours
=
2
)
for
entry
in
feed.entries:
		guid
=
entry.get(
"id"
, entry.get(
"link"
))
if
not
guid
or
"published_parsed"
not
in
entry:
#print("not guid")
continue
pub_date
=
datetime(
*
entry.published_parsed[:
6
],
tzinfo
=
timezone.utc)
if
guid
not
in
seen and pub_date
>
limit:
# Strip HTML and prepare content
text
=
BeautifulSoup(entry.get(
"summary"
,
""
),
"html.parser"
).get_text(
separator
=
" "
,
strip
=
True
)
			title
=
BeautifulSoup(entry.get(
"title"
,
""
),
"html.parser"
).get_text(
separator
=
" "
,
strip
=
True
)
			link
=
entry.get(
"link"
,
""
)
#print( "sending " + text)
# POST
try
:
				url
=
"https://api.linkedin.com/v2/ugcPosts"
headers
=
{
"LinkedIn-Version"
:
"202210"
,
"X-Restli-Protocol-Version"
:
"2.0.0"
,
"Authorization"
: f
"Bearer {BEARER}"
,
"Content-Type"
:
"application/json"
}

				data
=
{
"author"
: f
"urn:li:person:{URN}"
,
"lifecycleState"
:
"PUBLISHED"
,
"specificContent"
: {
"com.linkedin.ugc.ShareContent"
: {
"shareCommentary"
: {
"text"
: f
"New blog post: {title}\n{text}\nRead more: {link}"
},
"shareMediaCategory"
:
"NONE"
}
					},
"visibility"
: {
"com.linkedin.ugc.MemberNetworkVisibility"
:
"PUBLIC"
}
				}

				response
=
requests.post(url,
headers
=
headers,
data
=
json.dumps(data))
except
:
#print("error " + response.text)
pass
# Mark GUID as seen
#print("OK "+response.text)
with
open
(SEEN_FILE,
"a"
)
as
f:
				f.write(f
"{guid}\n"
)
			seen.add(guid)
if
__name__
==
"__main__"
:
	check_feed()
Alternatively, you can post a URl with:
Copied JSON to 📋
⧉
JSON
"specificContent"
:
{
"com.linkedin.ugc.ShareContent"
:
{
"shareCommentary"
:
{
"text"
: f
"Testing uploading an article via the API"
}
,
"shareMediaCategory"
:
"ARTICLE"
,
"media"
:
[
{
"status"
:
"READY"
,
"originalUrl"
:
"https://example.com/whatever"
,
"title"
:
{
"text"
:
"Blog post title"
}
}
]
}
}
,
If you want more executive brain-dripplings excreted into your eye-holes, you can follow me at:
https://www.linkedin.com/in/TerenceEden/
