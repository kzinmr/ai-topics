---

# Always Warm: Disk Caching that Eliminates Cold Starts

**Source**: [https://www.pinecone.io/blog/disk-caching-cold-starts/](https://www.pinecone.io/blog/disk-caching-cold-starts/)

←
Blog
Always Warm: Disk Caching that Eliminates Cold Starts
Noah Rizika
Dec 15, 2026
Engineering
Share:
Jump to section:
Object storage as the source of truth
Handling continuous writes
Query executors store all data locally
Staying warm
Share:
Subscribe to Pinecone
Get the latest updates via email when they're published:
Get Updates
Object storage durably stores our data, but reading from it is too slow for queries that must finish in milliseconds. When consistent low latency is a requirement, object storage can't sit in the hot path for any query. Instead, we cache data across memory and local NVMe SSD
before
queries arrive. This blog describes how our database retains the benefits of object storage while fully decoupling it from the query hot path.
For databases built on object storage, when a machine lacks the data a query needs, it must download that data from object storage before processing. That download can turn an expected single-digit millisecond query to a customer waiting on a seconds-long
throbber
. We consider data read from disk as a
warm start
and data read from object storage as a
cold start
.
We tackled cold start latency by building around three main requirements:
Object storage must remain the source of truth
Write throughput must not be hindered
The machines serving queries must always store all searchable data on disk
Object storage as the source of truth
Object storage holds everything: all write logs, slabs (
Pinecone's immutable unit of storage
), mappings, and backups. Query executors are responsible for searching over slabs, and must first download them from object storage. But
when
should this happen? To get a slab onto a query executor's disk, we need to either predictively cache, or download at query time and accept higher latencies.
We chose to predictively cache via a process we call
prewarming
. The prewarming process downloads all slabs for a single tenant (i.e.,
namespace
), loading them from object storage to an executor’s disk. Once all data is warm, executors serve queries using the slab stored across memory and local NVMe SSDs.
General
Pinecone
Prewarming data from object storage onto disk
As an extra benefit, storing slabs across SSD and memory lets every query search all of a namespace's slabs while maintaining consistent latency. That's crucial for high recall, since any slab can hold a top-ranking document. The alternative, scanning only a handful of warm slabs, would cap recall from the start.
Handling continuous writes
With a mental model for prewarming in place, let’s consider a very common scenario: eliminating cold starts under a steady ingestion of new data. We’ll need to make sure that:
queries see the most recent writes as fast as possible
slabs build without ingestion stalling
object storage remains the source of truth
queries never delay a search due to object storage
Let's go through it one piece at a time.
When data arrives at Pinecone, it’s persisted in object storage and sent to an in-memory data structure, known as the memtable. Think of this table as both a write buffer and a staging area for building slabs. And to ensure fresh data is readable ASAP, queries search the memtable’s data in addition to all slabs.
Once the memtable holds enough documents, it stops accepting writes and a small slab is quickly built around the in-memory data. The slab is then uploaded to object storage and prewarmed to query executors. Only now can read operations search the new slab instead of the memtable. If any prewarm fails, the build and upload process retries from the start, so a query can never be routed to a slab that isn't already on disk.
General
Pinecone
From write buffer to disk
With this coordination, queries only touch memory and SSD, never object storage. The careful reader may note slab building as a potential bottleneck. In practice, though, building the slab is often sub-second: one of
our indexing algorithms
is designed to rapidly index the few thousand documents living in the memtable (without sacrificing ANN performance). Further, once a memtable becomes immutable, a new memtable is created and begins processing remaining writes without waiting.
This strategy pays off best for continuous, live ingestion, where new writes are searchable from the memtable right away, and building a new slab never blocks queries to existing ones since slabs are immutable. The downside, however, is theoretically unavoidable at a large enough scale. Rapidly writing millions of documents — although immediately durable — may take seconds to minutes to become searchable. Whereas our object-storage-based WAL simply does one PUT per request, compacting slabs into larger ones becomes the bottleneck at scale. It’s the main reason for our
bulk import
feature, which builds optimal slabs from the jump off an initial corpus of data.
Optimizing slabs over time
As writes keep coming, slabs accumulate on query executors. Since one query scans all slabs, too many slabs can lead to read amplification and higher latency. An eager background job compacts many smaller slabs into fewer larger ones, ensuring latency remains stable over time. A compacted slab can hold orders of magnitude more documents than the slabs it replaces. At that scale, a different indexing algorithm is
often a better fit
, so compacted slabs are reindexed, which tends to improve both query latency and recall.
Once compacted, the now-familiar prewarm process begins:
The new slab is persisted in object storage
Query executors download the new slab
All new queries use the newer, compacted slab (instead of its constituent slabs)
That’s great and all, but what about the now-unused, older slabs?
Removing stale slabs
As the cycle of publishing and compacting continues, old slabs left behind after a compaction accumulate on disk. Superseded by a bigger, more optimized slab and no longer searched, they're now cruft on the query executors' NVMe. We need to remove them. Just as slabs were prewarmed on the way in, we
postchill
😎 them on the way out. (Yes, that’s what we call it.) The postchill process uses a time-to-idle eviction policy to gracefully evict outdated slabs.
Query executors store all data locally
Slabs can be many GBs, causing downloads to drag on for many seconds. Add in disk contention in a multi-tenant environment and you reach untenable p99 latency.
End-to-end query latency from production traces, with the slabs on disk (warm) and without (cold)
Storing all searchable data on a local disk, however, means object storage download latency can never affect a search.
Searchable data, not slabs
Under the hood, each slab is a directory containing raw data, indexed vectors and text, and metadata binaries among other files. Executors only need to store what’s searchable. The raw data, often the largest part of a slab, can be served from a separate, cost-performant service.
This last requirement may sound simple, but is quite complicated at massive scale: query executors need enough capacity to store all searchable data entirely
off
of object storage. Exactly how Pinecone currently accomplishes this dives deep into our sharding strategy — dynamic sharding — which deserves a blog post of its own. The easy answer is to over provision, but the right one optimizes both cost and performance at scale.
Staying warm
Prewarm and postchill act together to help decouple the read and write paths in a way that avoids lasting drift. Below are common production examples where the prewarm/postchill strategy, using both object storage and SSDs, delivers consistent, low-latency reads at any scale.
A new query executor comes online. First, it'll begin the prewarm process, and once warm, seamlessly serve read traffic.
Simple ingestion. New documents are read from a freshness buffer until queryable from an executor.
Consistent ingestion. Many new slabs are compacted into fewer larger ones, dynamic indexing maintains high recall, and careful coordination eradicates object storage from the query hot path.
Although this orchestration adds complexity, it also eliminates a whole category of latency concerns. Disk cache misses and variable download times disappear from the query path. We can achieve consistently lower tail latencies, thereby supporting large scale and actively scaling workloads with fewer performance concerns.
Our
resultant architecture
uses object storage and SSDs for what each does best. Object storage for durability and scale; memory and local NVMe SSDs for consistent, low latency. We still lean on object storage plenty — for compaction, persistence, replication, and scaling — but it was never built to sit in the hot path of a query. The prewarm/postchill strategy keeps queries fast and predictable no matter how large an index grows.
With reads decoupled from object storage, we can freely improve data distribution across query executors. Dynamic sharding, our new sharding strategy, leverages exactly this freedom to unlock significant cost, performance, and operational improvements. Read more about it in our next post, coming soon!
Share:
Was this article helpful?
Yes
No
Recommended for you
Further Reading
