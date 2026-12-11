---
title: "pg_pinecone now deploys on Dokploy and CapRover in one click"
source: "Pinecone Blog"
url: "https://www.pinecone.io/blog/pg-pinecone-dokploy-caprover/"
scraped: "2026-12-11T06:00:55.038454+00:00"
lastmod: "2026-12-10T16:00:01Z"
type: "sitemap"
---

# pg_pinecone now deploys on Dokploy and CapRover in one click

**Source**: [https://www.pinecone.io/blog/pg-pinecone-dokploy-caprover/](https://www.pinecone.io/blog/pg-pinecone-dokploy-caprover/)

←
Blog
pg_pinecone now deploys on Dokploy and CapRover in one click
Gavin Johnson
Dec 10, 2026
Product
Share:
Share:
Subscribe to Pinecone
Get the latest updates via email when they're published:
Get Updates
In pgvector, the HNSW index needs more memory as a table grows. A self-hosted server has a fixed amount of memory, so keeping a growing HNSW index in memory takes a bigger and bigger server. The new pg_pinecone templates for
Dokploy
and
CapRover
give developers Postgres with Pinecone's vector search built in, deployed in one click. Compared with pgvector,
pg_pinecone
uses less memory and has lower latency at the same recall, so it's faster and costs less to run.
Dokploy and CapRover are open-source platforms that offer developers a deploy experience like Render's or Railway's on servers they run themselves. As of December 2026,
Dokploy
has more than 35,000 GitHub stars, and
CapRover
has more than 15,000.
Both templates run Postgres 18 with pg_pinecone installed, preloaded, and enabled, so there's no extension to install or image to build. The native engine, pg_pinecone's default, runs inside Postgres and needs no Pinecone account or API key. In our benchmarks on 1 million vectors, the pg_pinecone index was about 15 times smaller than a pgvector HNSW index using halfvec and had lower latency at the same recall. A smaller index lets the database search more vectors on the same server before it needs a bigger one. When a table needs to scale, a Pinecone API key and one SQL call
move its search
to a serverless index in Pinecone's managed service, and another call moves it back. Wherever the search runs, queries don't change.
The pg_pinecone templates are available now in
Dokploy's template catalog
and
CapRover's one-click apps repository
. The extension itself is
open source
under Apache 2.0.
To get started, deploy the pg_pinecone template on Dokploy or CapRover, or read the
pg_pinecone install guide
.
Share:
Was this article helpful?
Yes
No
Recommended for you
Further Reading
