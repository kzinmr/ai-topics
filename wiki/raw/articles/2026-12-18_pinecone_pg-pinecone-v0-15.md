---
title: "pg_pinecone v0.15.0: Speed Up, Memory Down!"
source: "Pinecone Blog"
url: "https://www.pinecone.io/blog/pg-pinecone-v0-15/"
scraped: "2026-12-18T06:00:05.269878+00:00"
lastmod: "2026-12-17T16:00:00.000Z"
type: "sitemap"
---

# pg_pinecone v0.15.0: Speed Up, Memory Down!

**Source**: [https://www.pinecone.io/blog/pg-pinecone-v0-15/](https://www.pinecone.io/blog/pg-pinecone-v0-15/)

←
Blog
pg_pinecone v0.15.0: Speed Up, Memory Down!
Joerg Schad
Dec 17, 2026
Product
Share:
Jump to section:
Build large indexes with 1/20th the memory
Make narrowly filtered queries about 6x faster
Also in pg_pinecone v0.15.0
Install pg_pinecone
Get started with your agent
Share:
Subscribe to Pinecone
Get the latest updates via email when they're published:
Get Updates
pg_pinecone
brings Pinecone's vector indexing and search capabilities directly to Postgres, so you can build and query vector indexes without moving your data to a separate database. Its native index is already designed for fast search and efficient memory usage, but we're continuing to push those limits.
With
pg_pinecone v0.15.0
, we're making vector search in Postgres even more cost-efficient. Why does that matter? Postgres providers typically charge based on the size of the machine you run. The more memory your vector index needs, the bigger (and more expensive) your server has to be. Using memory more efficiently means you can fit more vectors on the same machine, or avoid upgrading your Postgres instance as your data grows.
This release takes another big step in that direction: large native index builds now use compressed vectors, reducing memory consumption by 20x. We've also made narrowly filtered queries about 6x faster and added instructions to help coding agents work effectively with pg_pinecone.
Build large indexes with 1/20th the memory
Building a vector index shouldn't force you to upgrade your Postgres instance just to get the job done. With v0.15.0, pg_pinecone can build large indexes using compressed vectors, reducing peak build memory by 20x.
When a table is too large for the regular in-memory build, pg_pinecone automatically switches to a low-memory strategy: it samples the data, trains on the sample, and encodes all vectors in a single pass, keeping only the compressed vectors in memory. Smaller builds continue to use the existing strategy.
The impact is significant. In our test with 10 million 768-dimensional vectors, peak build memory dropped from 32.5 GB to just 1.6 GB, with a build time only about 10% longer. And you don't pay for that memory saving in search quality: recall@10 was virtually unchanged (0.989 vs. 0.990).
Make narrowly filtered queries about 6x faster
Filters are essential when searching real-world data, but they can also become a performance bottleneck. Previously, narrowly filtered queries had to check every row matching the filter, even when only a small fraction of the table matched.
Since v0.14.0, pg_pinecone can answer these queries directly from its index instead. The result: about 6x faster queries, without changing your SQL.
In our test with 1 million 768-dimensional vectors and a filter matching just 2% of rows, median query latency dropped from 96–143 ms to 16–25 ms (p50). Recall remained effectively unchanged: 0.994 vs. 1.000.
Also in pg_pinecone v0.15.0
Coding agent support.
Coding agents no longer have to figure out pg_pinecone on their own. A
Claude Code plugin
teaches agents which index engine to pick, which calls to make first, and how to diagnose problems with
pinecone.doctor()
. An
MCP recipe
connects any MCP client to a pg_pinecone database through a read-only Postgres MCP server, so agents can run searches and health checks without write access. Functions and tables also include built-in descriptions and example calls that agents can discover directly from the database. See below for how to get your coding agent set up with pg_pinecone.
Standard error codes.
Errors
return standard Postgres error codes (SQLSTATE) for their class, with the suggested fix in the HINT line. Applications can branch on error codes instead of parsing message text.
Runnable examples.
Examples
in SQL, Python, and TypeScript cover search, filtering, hybrid search, and troubleshooting. CI runs the SQL examples against every build to keep them current.
Build phase logging.
Native index builds log the time spent in each phase and, on Linux, memory usage when
client_min_messages
is set to
debug1
. This helps you understand and size the memory needed for a build.
Install pg_pinecone
pg_pinecone is
open source
under Apache 2.0 and runs on PostgreSQL 17 and 18. It installs from
prebuilt releases
for Linux (x86_64 and arm64) and macOS (Apple silicon), a
Docker image
for x86_64 and arm64 hosts,
PGXN
, Homebrew, and
Postgres.app
. The
install options
page has the steps for each, and the
quickstart
walks through building a first index.
Get started with your agent
pg_pinecone is designed to work well with coding agents. The easiest way to get started is to point your agent to our
llms.txt
and ask it to set up pg_pinecone on your Postgres instance. It links to all the documentation your agent needs. If you prefer to give it everything at once,
llms-full.txt
bundles the full documentation into a single file.
If you're using Claude Code, you can go one step further and install the pg_pinecone skill. It teaches your agent which engine to pick, which calls to make first, and which common mistakes to avoid:
/plugin marketplace add pinecone-io/pg_pinecone
/plugin install pg-pinecone@pg-pinecone
If something goes wrong, ask your agent to run
SELECT * FROM pinecone.doctor();
. It returns actionable errors with SQLSTATE codes and hints for the next SQL statement to run, so your agent can often diagnose and fix the problem on its own.
And if you want your agent to query your data, check out the Postgres MCP recipe. It connects your agent to Postgres with read-only access.
For every change in this release, see the
v0.15.0 release notes.
Share:
Was this article helpful?
Yes
No
Recommended for you
Further Reading
