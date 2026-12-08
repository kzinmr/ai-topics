---
title: "How We Built Excel Understanding for Harvey's Agents"
source: "Harvey Blog"
url: "https://www.harvey.ai/blog/building-excel-understanding-for-harveys-agents"
scraped: "2026-12-08T06:00:46.197431+00:00"
lastmod: "2026-12-07T21:00:00.000Z"
type: "sitemap"
---

# How We Built Excel Understanding for Harvey's Agents

**Source**: [https://www.harvey.ai/blog/building-excel-understanding-for-harveys-agents](https://www.harvey.ai/blog/building-excel-understanding-for-harveys-agents)

:Harvey:
Products
Solutions
Customers
Security
Resources
Company
Platform
Overview
→
One platform for all legal AI work
Agents
→
AI agents designed for legal work
Vault
→
Store and analyze legal documents
Knowledge
→
Legal, regulatory, and tax research
Spaces
→
Secure, shared legal workspaces
Command Center
→
Analytics to lead AI transformation
Memory
→
AI that remembers your preferences
Review Tables
→
Connected, cited tables your team builds on
Legal Work Orchestration
→
Orchestrate legal work with agents
Apps
Contract Intelligence
→
AI contract review and negotiation
Horizon Scanning
→
Track and act on regulatory changes
Intake
→
Capture and resolve legal requests
Facts & Chronologies
New
→
Connect facts, strengthen your case
Connect
Connector Library
New
→
Connect your tools to Harvey via MCP
Ecosystem
→
Use Harvey wherever you work
Overview
For In-House Teams
→
For Law Firms
→
For Mid-Size Firms
→
Industries
Healthcare & Life Sciences
→
Energy & Utilities
→
Technology
→
Media, Entertainment & Telecom
→
Public Sector
→
Aviation and Aerospace
→
Financial Services
→
Practice Area & Teams
Litigation
→
Transactional
→
Innovation
→
Compliance
→
Featured
A New Era of Collaboration for Legal and Professional Services
→
Law firms and professional service networks have been using Harvey to build new service models and add value collaboratively.
Blog
→
Product updates, insights, and behind-the-scenes from the Harvey team
Resources Hub
→
The latest videos, webinars, guides, and reports from Harvey
Research
→
Research on the frontier of legal AI
Press Kit
→
Official logos and brand guidelines
Support Hub
→
Product documentation and trainings
Services
→
Harvey’s experts, working alongside your team
Featured
Four Legal AI Workflows to Help Mid-Sized Firms Take on More
→
Explore four practical legal AI workflows that help mid-sized law firms expand capacity, improve matter economics, and take on more complex work.
About
→
Who we are and what we're building.
Careers
→
Join our team and help Harvey shape the future of professional services.
Newsroom
→
Press releases and partnership announcements.
Featured
Harvey Raises $550M at a $15.5B Valuation to Help Legal Teams Own Their Intelligence
→
Login
Request a Demo
Products
Platform
Overview
One platform for all legal AI work
Agents
AI agents designed for legal work
Vault
Store and analyze legal documents
Knowledge
Legal, regulatory, and tax research
Spaces
Secure, shared legal workspaces
Command Center
Analytics to lead AI transformation
Memory
AI that remembers your preferences
Review Tables
Connected, cited tables your team builds on
Legal Work Orchestration
Orchestrate legal work with agents
Apps
Contract Intelligence
AI contract review and negotiation
Horizon Scanning
Track and act on regulatory changes
Intake
Capture and resolve legal requests
Facts & Chronologies
New
Connect facts, strengthen your case
Connect
Connector Library
New
Connect your tools to Harvey via MCP
Ecosystem
Use Harvey wherever you work
Solutions
Overview
For In-House Teams
For Law Firms
For Mid-Size Firms
Industries
Healthcare & Life Sciences
Energy & Utilities
Technology
Media, Entertainment & Telecom
Public Sector
Aviation and Aerospace
Financial Services
Practice Area & Teams
Litigation
Transactional
Innovation
Compliance
Featured
A New Era of Collaboration for Legal and Professional Services
Law firms and professional service networks have been using Harvey to build new service models and add value collaboratively.
Customers
Security
Resources
Blog
Product updates, insights, and behind-the-scenes from the Harvey team
Resources Hub
The latest videos, webinars, guides, and reports from Harvey
Research
Research on the frontier of legal AI
Press Kit
Official logos and brand guidelines
Support Hub
Product documentation and trainings
Services
Harvey’s experts, working alongside your team
Featured
Four Legal AI Workflows to Help Mid-Sized Firms Take on More
Explore four practical legal AI workflows that help mid-sized law firms expand capacity, improve matter economics, and take on more complex work.
Company
About
Who we are and what we're building.
Careers
Join our team and help Harvey shape the future of professional services.
Newsroom
Press releases and partnership announcements.
Featured
Harvey Raises $550M at a $15.5B Valuation to Help Legal Teams Own Their Intelligence
Request a Demo
Login
US
EU
AU
Technical
How We Built Excel Understanding for Harvey's Agents
A sandboxed subagent in Harvey and an agentic loop for each Review Table cell, to deliver better-grounded, more complete answers.
by
Chen Li
,
Prithvi Kannan
, and
Shunrang Cao
•
Dec 7, 2026
Many of the documents lawyers rely on are spreadsheets, like a financial model in a deal's data room or a damages model in a dispute. Lawyers check individual values, but totals are often formulas that pull inputs from other sheets, and they have to know how each total was built and whether it holds up.
For example, a litigator might ask, "How is the total damages figure calculated, and what feeds into it?" Until recently, answering that meant tracing formulas in Excel by hand, because Harvey read a workbook as flattened text that kept the numbers and dropped the formulas behind them.
We built
Improved Excel Understanding
so that Harvey can work through a workbook the way a lawyer does. It opens the file itself, reads each cell's formula and saved value, traces a figure back to its inputs, and cites the exact cells an answer relied on.
This post explains what gets lost when a workbook is read as flattened text and why the
Harvey Agent
and
Review Tables
needed two different designs. It also covers how Harvey’s answers improved, the latency and memory trade-offs, and what it took to make the designs reliable in production.
The Problem With Flattened Spreadsheets
In the past, workbooks were indexed for
vector search
the same way as other files, such as PDFs. Each sheet became a markdown table, cut into the same small windows we use for regular text, each repeating the sheet name and header, and embedded. At query time, the best-matching chunks went into the prompt.
Extraction kept only each cell's saved value and dropped the formulas, so the model saw a total but not how it was calculated. Questions that needed every row (a sum or a count) or a value from another sheet got partial answers. Spreadsheets were also a small share of our files but most of our chunks and much of our embedding cost, because rows of numbers take many tokens and every chunk repeated the sheet name and header.
Figure 1. A made-up damages workbook, and what the old retrieval path showed the model.
Different Designs in the Harvey Agent and Review Tables
The Harvey Agent and Review Tables answer questions about workbooks at very different scales. With the Harvey Agent, a user asks about a few workbooks and waits for one answer, so we can give each question a full sandbox. In Review Tables, every cell is its own question. For example, a table with 30 columns over 1,000 documents has 30,000 cells, and giving each cell its own sandbox would not scale.
Harvey Agent: A Spreadsheet Subagent in the Sandbox
To answer a spreadsheet question in Harvey, a model has to open the original workbook and often run a calculation on it, so the analysis needs a sandbox where code can run. One option was to run that analysis in the
main agent
. We built a prototype that outperformed vector search on answers to every question type in our evaluation, especially on large sheets. However, the main agent carries the whole conversation and all of its tools into each step, so the prototype cost about 2x as much as vector search on the same spreadsheet questions in our evaluation.
As a result, we decided to try an alternative:
a subagent
that receives only the workbooks and the tools for reading them and can run on a smaller, cheaper model. This subagent runs in the per-turn sandbox from Harvey's
cloud agent infrastructure
and works only on Excel and CSV files. Other files, such as a contract in Word, stay with the main agent, which combines the results. The subagent first calls a workbook helper, a small command-line script that lists sheets, reads ranges, searches cells, counts values, and shows formulas, and prints each value with its cell location. For other calculations, it writes its own Python.
For citations, the subagent's report gives a file, sheet, and cell range for each finding. The helper records where each value came from, and Harvey's citation pipeline checks that each reference names one of the turn's files and a well-formed range before the cells are highlighted.
On production traffic, answer completeness increased by about 6% on spreadsheet questions and
16 to 19% on questions about one to four files
, while the cost per spreadsheet query decreased by about 7%.
Figure 2. The Harvey Agent’s spreadsheet subagent, with one run on the damages workbook.
Review Tables: An Agentic Loop for Each Table Cell
To move spreadsheet questions off vector search, we first tried using the Harvey Agent and gave each table cell its own sandbox. Most cell questions only need to read, search, and count, and a cell writes its answer into the table, not to a file.
This method didn’t scale, so instead, we gave each cell
a short agentic loop
. A cell question usually takes several reads that depend on each other: find the right sheet, search for a label, read the rows around it, and sometimes follow a formula to another sheet. In the loop, the model chooses each read based on what it has found so far, using read-only spreadsheet tools such as
get_workbook_overview
,
read_cell_range
, and
search_cells
. These open the original workbook and return cell values with their addresses, which the agent cites.
A cell goes to the agent when its row or column context includes an Excel or CSV file, and the row's other documents go through the usual document search. Formulas come back along with their saved values, so the agent can trace a total to its inputs. Because a table runs thousands of these loops,
each read has an output budget
; once a read hits the budget, it tells the agent which range to read next. The agent must also answer within a fixed number of turns or leave the cell unanswered.
On a set of workbooks and questions put together by Harvey's Applied Legal Research team, the agent matched the previous vector search approach on accuracy and was about
8% more faithful to the reference answers
. In production, fewer cells are left unanswered when a column's question depends on an Excel or CSV file, because the agent searches the whole workbook instead of a few retrieved chunks.
Figure 3. The Review Tables cell agent, with one run on the damages workbook.
Engineering Trade-Offs
Agents that open the original workbook give better answers than vector search, but they take longer and use more memory, especially on large workbooks. So we cut down what the tools return and set limits where large workbooks caused trouble.
Latency.
In both products, answers take longer than they did with vector search: each agent makes several tool calls, and in the Harvey Agent the subagent also writes and runs code. We accepted the longer wait for better answers and then worked to shorten it. In the Harvey Agent, running tool calls in parallel, batching reads, and shortening the helper's output cut the median time to answer by 33% in our evaluation, with 21% fewer model turns and about the same quality. In Review Tables, the main lever was how much text each read returns. Capping each read and returning a sheet row by row instead of cell by cell cut prompt tokens per answer by 60% in our evaluation.
Delegation.
In the Harvey Agent, the main agent decides when to call the spreadsheet subagent. Its document search tool also returned raw spreadsheet text, so it sometimes skipped the subagent and answered from a few rows it happened to see, without cell citations. We changed search to return only a short summary of the workbook that points to the subagent. On a set of questions that need a workbook, the main agent then handed 15 of 18 to the subagent, up from 12.
Memory.
Review Tables read workbooks on shared workers, and each table cell loads its own copy. A few table cells reading one large or sparse workbook could run a worker out of memory, which stops every table cell on it, including other users' tables. To prevent this, the tools skip blank cells in the sheet, which cut memory for 16 table cells in our benchmark from 12 GB to 0.7 GB. Each worker also caps its memory and how many of these table cells it runs at once.
File size.
For the same reason, Review Tables set a size limit for Excel files. A cell skips files over the limit, answers from its other files, and names the workbook it skipped.
What's Next
Because the agents read the file itself, a spreadsheet no longer needs thousands of chunks at upload. A short summary that helps Vault search find the right workbook could be enough, which would also make large uploads faster.
In the Harvey Agent, one question is split between the main agent and a subagent, and the hand-off adds a round trip. Letting the main agent handle part of the analysis itself, in the same sandbox and with the same helper, could save some of those round trips. In Review Tables, the same parsing work is duplicated: one workbook is read by many table cells, and each cell parses its own copy. Parsing it once per worker and sharing it, and running these cells on their own workers, might keep one large workbook from affecting other tables.
We are also working to raise the file size limit, since customers work with larger workbooks. That means extracting large files quickly at upload, displaying them quickly when opened, and, in Review Tables, fitting them into a shared worker's memory.
We're hiring engineers who want to work on problems like these. See our
open roles
.
Acknowledgments
Thank you to the following members of Harvey's Engineering team for their work on Excel Understanding: Vasudha Rengarajan, Philip Lan, Reggie Cai, Nijanthan Hariharan, and Stephen Rice.
Next Up
Fine-Tuning Retrieval Models for Legal Research
Pushing the US Open-Weight Frontier
How We Built Agentic Retrieval for Patent Research
Unlock Professional Class AI for Your Organization
Request a Demo
Copyright © 2026 Harvey AI Corporation. All rights reserved.
Products
Overview
→
Agents
→
Vault
→
Review Tables
→
Knowledge
→
Spaces
→
Command Center
→
Contract Intelligence
→
Horizon Scanning
→
Ecosystem
→
Intake
→
Partnerships
→
Memory
→
Legal Work Orchestration
→
Facts & Chronologies
→
Solutions
Innovation
→
Transactional
→
Litigation
→
In-House
→
Law Firms
→
Mid-Sized Firms
→
Healthcare & Life Sciences
→
Energy & Utilities
→
Technology
→
Media, Entertainment & Telecom
→
Aviation and Aerospace
→
Financial Services
→
Compliance
→
Company
Customers
→
Security
→
About
→
Careers
→
Newsroom
→
Law Schools
→
Resources
Blog
→
Resources Hub
→
Harvey Academy
→
Help Center
→
Legal
→
Privacy Policy
→
Press Kit
→
Your Privacy Choices
→
Follow
X
→
LinkedIn
→
YouTube
→
Instagram
→
Copyright © 2026 Harvey AI Corporation. All rights reserved.
