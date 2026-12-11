---
title: "pg_pinecone now deploys on Render in one click"
source: "Pinecone Blog"
url: "https://www.pinecone.io/blog/pg-pinecone-render/"
scraped: "2026-12-11T06:00:54.775210+00:00"
lastmod: "2026-12-08T16:00:02Z"
type: "sitemap"
---

# pg_pinecone now deploys on Render in one click

**Source**: [https://www.pinecone.io/blog/pg-pinecone-render/](https://www.pinecone.io/blog/pg-pinecone-render/)

←
Blog
pg_pinecone now deploys on Render in one click
Gavin Johnson
Dec 8, 2026
Product
Share:
Share:
Subscribe to Pinecone
Get the latest updates via email when they're published:
Get Updates
In pgvector, the HNSW index needs more memory as a table grows. On Render, each plan has a fixed amount of memory, so keeping a growing HNSW index in memory takes a bigger and bigger plan. The new
pg_pinecone Render template
gives developers Postgres with Pinecone's vector search built in, deployed in one click. Compared with pgvector,
pg_pinecone
uses less memory and has lower latency at the same recall, so it's faster and costs less to run.
The Render template runs Postgres 18 with pg_pinecone installed, preloaded, and enabled, so there's no extension to install or image to build. In Pinecone's published benchmark with 1 million vectors, the pg_pinecone index was about 15 times smaller than a pgvector HNSW index using halfvec and returned results faster at the same recall. A smaller index lets the database search more vectors on the same Render plan before it needs a bigger one. When a table needs to scale, a Pinecone API key and one SQL call
move its search
to a serverless index in Pinecone's managed service, and another call moves it back. Wherever the vectors are stored, queries don't change.
The Render template is available now in Render's template gallery. The pg_pinecone extension is
open source
under Apache 2.0. The native engine, pg_pinecone's default, runs inside Postgres and needs no Pinecone account.
To get started, deploy the
template
on Render, or read the
pg_pinecone docs
.
Share:
Was this article helpful?
Yes
No
Recommended for you
Further Reading
