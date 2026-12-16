---

# Introducing Open Knowledge Format support in Pinecone Nexus

**Source**: [https://www.pinecone.io/blog/nexus-okf/](https://www.pinecone.io/blog/nexus-okf/)

←
Blog
Introducing Open Knowledge Format support in Pinecone Nexus
Joerg Schad
,
Gavin Johnson
Dec 15, 2026
Product
Share:
Jump to section:
Move knowledge into, out of, and between Nexus deployments
Get started
Share:
Subscribe to Pinecone
Get the latest updates via email when they're published:
Get Updates
Pinecone Nexus now supports importing and exporting knowledge in
Open Knowledge Format (OKF)
, an open, vendor-neutral format for representing and sharing knowledge as plain Markdown files. Teams can now move curated knowledge into, out of, and between Nexus deployments without rebuilding it.
Knowledge is one of a business's most valuable assets and more than just a collection of documents and data. For AI agents, turning documents into knowledge requires curating information, understanding relationships, and distinguishing authoritative sources from outdated or conflicting ones. Pinecone Nexus does this by curating knowledge artifacts at write time and assembling task-specific context at query time.
Knowledge should be shareable and reusable across tools, not locked into the system where it was created.
OKF, originally proposed by Google
, allows teams to import existing knowledge artifacts from other tools instead of rebuilding them, and to share curated knowledge across teams and deployments. More broadly, it creates the foundation for an ecosystem of reusable knowledge artifacts, including shared libraries and potentially marketplaces, while avoiding vendor lock-in.
Nexus is the knowledge engine for agents. Search can return every relevant document and still lead an agent to the wrong answer, because a similar result isn't always the authoritative one. A superseded policy, for example, matches a question as well as the policy in force. Nexus deals with this before any query arrives. It turns raw sources into knowledge artifacts, such as document summaries and the policies and rules that say which source applies, and groups them into contexts. An agent sends Nexus one query, and Nexus answers it from those artifacts and cites the source behind each claim. The recap of our "From Data to Vectors to Context" webinar goes deeper on
why curated knowledge matters
.
Without a shared format, every tool that exchanges curated knowledge with Nexus needs its own integration. OKF provides a common, vendor-neutral format for that exchange. By representing each concept as a plain Markdown file, it makes knowledge easy to read, review, and reuse across tools.
Move knowledge into, out of, and between Nexus deployments
OKF import and export enable three things for teams building agents on Nexus:
Reuse existing knowledge.
Knowledge from other OKF tools can be imported as is. Nexus doesn't spend model calls on extraction, and agents can query it without a rebuild.
Share knowledge across deployments.
Teams can export a context once and import it into each Nexus deployment, such as dev and prod, so every deployment answers from knowledge the team already reviewed.
Keep knowledge portable.
Any context can be exported as Markdown files that other OKF tools can read and developers can review and diff in Git. Choosing Nexus isn't a one-way door.
Example: Import Google's GA4 OKF bundle into Pinecone Nexus
Google's
OKF repo
includes multiple reference bundles. Google wrote them without Nexus, which makes them a quick way to try an import from another tool end to end. The GA4 bundle describes Google's sample Google Analytics 4 (GA4) e-commerce dataset in nine concepts. Zip the bundle's folder and import it:
git clone https://github.com/GoogleCloudPlatform/open-knowledge-format.git
cd open-knowledge-format/bundles/ga4 && zip -r ../../ga4.okf.zip . && cd ../..
curl -fsS -X POST "$NEXUS_BASE_URL/okf-imports" \
  -H "Authorization: Bearer $NEXUS_TOKEN" \
  -H 'X-Pinecone-Api-Version: unstable' \
  -F "bundle=@ga4.okf.zip"
When the import finishes, query the new context with a question such as "What does the GA4 e-commerce events table contain?" In our testing, Nexus' answer listed the table's fields, such as
event_name
and
event_params
, and cited the bundle's "GA4 Events Export" concept. All four of Google's reference bundles imported and answered questions with citations the same way.
Get started
Read the
OKF import and export docs
to start importing and exporting Open Knowledge Format bundles in Pinecone Nexus.
Share:
Was this article helpful?
Yes
No
Recommended for you
Further Reading
