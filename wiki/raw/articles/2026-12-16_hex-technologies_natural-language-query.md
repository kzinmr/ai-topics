---

# What is natural language query?

**Source**: [https://hex.tech/blog/natural-language-query/](https://hex.tech/blog/natural-language-query/)

Skip to main content
📈
A new era for Hex and data:
Announcing Hex 4.0 and a $100m fundraise building toward the agent-native future for analytics.
Blog
What is natural language query?
Learn what natural language query is, how text-to-SQL works, and why context management and inspectable analysis matter for reliable answers.
The Hex Team
December 10, 2026
Share:
twitter
linkedin
In this article
How text-to-SQL works
How follow-up questions keep their context
What natural language queries need to work well
Plain-English questions need answers you can check
Frequently Asked Questions
Get started for free
Natural language query (NLQ) turns a request such as “Show sales by region last quarter” into a query an analytical system can execute. Text-to-SQL is one implementation; other systems query semantic models or use another query language.
Natural language BI
brings this capability into business analysis and reporting.
For business users, NLQ makes it easier to explore data and ask follow-up questions.
Making it work well depends on maintained business context and analysis that data teams can observe, inspect, debug, and extend.
This guide covers how text-to-SQL works, where mistakes arise, how follow-ups retain context, and the requirements for reliable natural language queries.
How text-to-SQL works
A typical text-to-SQL workflow moves from a question to an answer in five steps. Some systems repeat steps as they inspect results or resolve uncertainty.
Interpret the question. The model identifies the metric, entity, time window, and filters. For “What were our top 5 products last quarter?”, it needs a definition of “top” and the relevant calendar. It should use maintained guidance, state an assumption, or ask for clarification.
Map terms to the schema. The model links business concepts to tables, columns, and relationships, a step called schema linking. Documentation, metadata, and semantic models can help it identify the appropriate product data, date field, and calculation.
Generate the SQL. The model writes a query that joins the right tables, applies the filters, and aggregates by the chosen metric.
Run the query. The system executes the SQL through its configured data connection. The connection’s credentials and access controls determine which data it can query; NLQ doesn’t automatically inherit each user’s warehouse permissions.
Return the answer. The system presents results as a table, chart, or explanation. Look for access to the generated query and its inputs so someone can check the result or continue the analysis.
A worked example
A simple question maps to a short aggregate query:
Copy
Natural language question:
"Show total sales by region for Q3 2026."
Generated SQL (example):
SELECT
region,
SUM(sales_amount) AS total_sales
FROM orders
WHERE order_date >= DATE '2026-07-01'
AND order_date <  DATE '2026-10-01'
GROUP BY region
ORDER BY total_sales DESC;
Now take a question where one word carries a hidden definition:
Copy
Natural language question:
"Who were our 10 best customers in Q3 2026?"
Generated SQL (example):
SELECT
customer_id,
COUNT(*) AS order_count
FROM orders
WHERE order_date >= DATE '2026-07-01'
AND order_date <  DATE '2026-10-01'
GROUP BY customer_id
ORDER BY order_count DESC
LIMIT 10;
This query ranks customers by order count without excluding internal accounts. Suppose the team defines “best” by net revenue and uses an orders table that includes test purchases. The query would answer a different question from the one the team intended.
With that definition available, the system can generate a query such as:
Copy
-- Definition in context: best = highest net revenue, excluding internal accounts
Generated SQL (example):
SELECT
c.customer_id,
SUM(o.net_revenue) AS net_revenue
FROM orders o
JOIN customers c
ON o.customer_id = c.customer_id
WHERE c.is_internal = FALSE
AND o.order_date >= DATE '2026-07-01'
AND o.order_date <  DATE '2026-10-01'
GROUP BY c.customer_id
ORDER BY net_revenue DESC
LIMIT 10;
Both customer queries are valid SQL, but only the second applies the stated definition. Making that definition available supports reuse in later questions. You still need to check that the system retrieved and applied it correctly, along with the date range, joins, and treatment of missing values.
Common causes of wrong answers
Errors can come from missing context, incorrect query logic, poor source data, or misinterpreting the result. Benchmarks such as
DataBench
assess analytical model capabilities, while testing on your own data reveals issues such as:
Ambiguous business terms, like “best customers” in the example above, that could mean revenue, order count, or tenure.
Similar column names or overlapping values that make it difficult to select the right field.
Wide schemas with hundreds of tables, which make schema linking harder than it is on demo datasets.
Multi-table joins with business logic, which are harder to get right than single-table aggregations.
Thin documentation, inconsistent naming, and missing metadata that leave important choices unexplained.
How follow-up questions keep their context
Useful NLQ carries each question’s context into the next one, because analysis is rarely one question deep. You ask what drove churn last quarter, then whether it was concentrated in one region, then which customer segment in that region. If a follow-up drops the earlier filters, you have to restate the whole question.
In
Threads
, people can ask and follow up in Hex or Slack, while someone with SQL knowledge can inspect the underlying analysis and take it further. That connection matters when an initial answer becomes a more complex investigation.
At
Clay
, sales leader Ashley Artrip used Hex in Slack to answer leadership’s questions. She could see how answers were derived and the underlying Snowflake source, and the Head of RevOps confirmed the numbers.
What natural language queries need to work well
Two requirements are especially important: context management and observability with inspectability. Context guides the system toward the right analysis; visibility into its work lets people evaluate, debug, and extend the result. Both sit alongside appropriate data-access controls.
Govern access and data handling
For analytical NLQ, configure read-only access where writes aren’t needed. Check which identity runs a query, how access is restricted for each user, and whether those restrictions hold through joins and follow-ups. Keep appropriate query logs. Ask which data and metadata reach the model provider, how they are retained, and whether they are used for training.
Make answers observable and inspectable
Business users shouldn’t need SQL knowledge to ask a question. But someone who does know SQL should be able to inspect the query, source data, filters, and intermediate results behind an answer.
That lets an analyst debug a duplicated total, correct a join, or extend the work with another calculation. Ideally, they can work on the same analysis rather than reconstructing it from a screenshot or starting again in another tool.
Observability complements that individual view. Data teams need to see what questions people ask, which sources and tools agents use, and where users encounter problems. Together, these capabilities help teams
assess AI answers
and improve the system over time.
Manage the context behind queries
Context management makes business knowledge available and keeps it current. Table descriptions identify reliable sources, guides explain reporting exceptions, and
semantic models
define shared metrics and relationships. Reviewed analyses and code can supply useful examples. Select sources for the questions you’re supporting rather than treating them as a fixed implementation sequence.
The
Knowledge Engine
combines authored context with discoveries from eligible agent conversations so later analyses can reuse what has already been learned. Reuse can improve answer quality and reduce repeated discovery work and AI costs.
Monitor answers and verify fixes
Context Studio
helps data teams observe agent conversations, identify potential context gaps, and evaluate changes.
Maintain representative questions with known answers, ambiguous requests, and multi-step investigations. When a result is wrong, inspect whether the cause is missing context, faulty SQL, source data, or interpretation. Correct the relevant issue, then rerun related questions to assess the improvement and check for regressions.
Hold external agents to the same rules
Claude, ChatGPT, and coding agents can query company data when connected to suitable tools and sources. MCP is one connection method, alongside other integrations. The relevant questions are which context the workflow uses, how access is controlled, and whether the analysis remains available for review.
Through
Hex’s MCP server
, supported assistants can use Hex tools to find projects and run analyses. Test the specific connection and permissions rather than assuming every interface behaves identically.
Plain-English questions need answers you can check
NLQ makes data exploration accessible to people who don’t write queries. Context management helps those questions draw on relevant business knowledge; observability and inspectability give data teams a way to review the work and step in when it needs debugging or deeper analysis.
Hex connects questions in Threads with inspectable analysis and shareable
data apps
. Teams can continue from an initial answer, improve its context, and make useful work available to others.
Request a demo
to try Hex on your own questions and data.
Frequently Asked Questions
Does natural language query need a semantic layer?
Natural language query can work without a semantic layer, using schema information, descriptions, and other relevant context. Semantic layers are useful for shared calculations such as ARR, while guides and prior analyses can provide additional business knowledge. Test whether the context available supports your questions and whether the system uses it correctly.
How is natural language query different from RAG?
NLQ describes asking a data question in natural language. Retrieval-augmented generation (RAG) is a method of grounding a model’s response in retrieved information. An NLQ system may use retrieval to find relevant definitions, schema descriptions, or previous queries before generating and executing a database query. The two can be parts of the same workflow.
Can natural language query change or delete data?
A natural language interface can change or delete data if its tools and permissions allow those operations. For analytical NLQ, configure read-only credentials and restrict available operations when writes aren’t required. The protection comes from enforced access controls, rather than from using natural language or instructing a model not to write.
Share:
twitter
linkedin
This is something we think a lot about at Hex, where we're creating a platform that makes it easy to build and share interactive data products which can help teams be more impactful.
If this is is interesting, click below to get started, or to check out opportunities to join our team.
✨
Get started for free
👩‍💻
Open roles
Made with
🍩
☕
🥟
🍺
🍰
🔮
🔒
🥖
🍷
🛌
💜
🥨
🛹
🍤
🧄
🍞
🥥
⛳
🤞
✨
🔊
🎧
🌊
🍀
🤠
🎷
on
🌎
.
Platform
AI and agents
Agentic notebooks
Conversational analytics
Context Studio
Data apps
Hex CLI
Business intelligence
Exploratory analysis
Embedded analytics
Integrations
Changelog
Resources
Pricing
Switching to Hex
Enterprise
Docs
Blog
Events
Templates
Compare
Trust Center
Status
Company
About
Careers
Customers
Solutions
Media kit
Newsroom
Connect
Request a demo
Technical support
Contact us
LinkedIn
X (Twitter)
YouTube
©
2026
Hex Technologies Inc.
Privacy policy
Terms & conditions
Modern slavery statement
You have opted out of data tracking
