---
title: "What is AI sprawl? Causes, risks, and how to control it"
url: https://www.merge.dev/blog/ai-sprawl
fetched_at: 2026-12-12T10:03:36Z
source: Merge Blog
tags: [blog, raw]
---

What is AI sprawl? Causes, risks, and how to control it 

 It’s wartime. See how leading AI companies are shipping like it Close Products For Builders Ship it in your product Data integrations Unified Ship customer-facing integrations across hundreds of apps through one API Agentic tools Agent Handler Connect your agent to thousands of pre-built tools LLM routing Gateway Route every LLM through one API, with spend and performance control For Workforce Govern internal AI Employee governance Merge for Workforce Push approved models, MCPs and skills straight to your team's AI tools, with cost controls and audit logging Platform
 
 Security
 SOC 2 · HIPAA · RBAC 

 Observability Logs & health monitoring Catalog 
 Data integrations Browse all 

 MCP connectors Browse all 
 AI models Browse all Solutions By use case Power AI products 
 Govern employee AI Auto-provision Candidate sourcing Knowledge base Project analysis Financial analysis Source leads Reconcile vendor payments Reconcile customer payments View all use cases Get AI workflow templates New By industry Financial services HR technology Private equity By function Product Developer GTM Customers Resources Resources Discover all of the resources Merge has to offer Visit resources Blog Data sheets eBooks Help center Events and webinars Careers Partners Pricing Docs Merge Unified Merge Agent Handler Merge Gateway Merge for Workforce Security Sign in Sign up Get a demo Table of contents

 Introduction Thousands of companies trust Merge to accelerate AI from PoC to production. Get a demo Just for you What is a company brain? How it gives enterprise AI company context Context engineering: from individual prompts to company-wide context Introducing the Universal Context Layer: a company brain that works with every AI tool and agent What is AI sprawl? Causes, risks, and how to control it Melinda Gutermuth Technical Content Writer at Merge Do you know how many AI tools are actually in use across your organization right now? If your IT team can't confidently say which systems those tools can access or what the total cost looks like, you're likely dealing with AI sprawl: when the number of AI tools, accounts, models, connectors, and agents grows faster than IT can track or manage.

 OutSystems' State of AI Development 2026 report, based on a survey of roughly 1,900 IT leaders conducted between December 2025 and January 2026, found that 94% were concerned that AI sprawl is increasing organizational complexity, technical debt, and security risks. Yet only 12% had implemented a centralized platform to manage these risks.

 Even for teams that have rolled out AI tools company-wide and set clear usage guidelines, managing the fragmentation that comes with increased adoption can still be a challenge.

 We'll look at what causes AI sprawl, the risks and costs of leaving it unmanaged, and how IT teams can bring employee AI under control without forcing everyone to use the same tools.

 What is AI sprawl? AI sprawl is the uncontrolled spread of AI tools, accounts, models, integrations, connectors, and agents across an organization without consistent oversight. It happens when teams or individuals adopt and configure AI independently, leaving IT without a reliable way to manage what these tools can access, how employees use them, or how much they cost.

 As teams adopt AI tools and set up their own integrations, including through the Model Context Protocol (MCP), an open standard for connecting AI applications to external tools and data, IT loses visibility.

 You'll usually see AI sprawl show up in five main areas:

 AI tools and accounts Models Connectors and MCP servers AI features built into approved software Agents and skills Picture an enterprise where:

 Engineering teams work with Cursor and Claude Code, while developers set up their own integrations with GitHub and Jira to connect their workflows Sales uses ChatGPT to prepare for customer meetings and has AI features embedded in their CRM HR relies on Microsoft Copilot to help draft internal communications and manage company policy documents Finance teams use ChatGPT, Claude, and an in-house agent integrated with NetSuite to streamline financial analysis and reporting Each department has legitimate reasons for choosing its tools. At the same time, each one has established a separate environment with its own configurations, permissions, connections, and associated costs. IT might know which applications the company pays for without knowing which employees have connected those applications to company systems, which models they're using, or whose permissions they run under.

 Even if every application in this example is sanctioned, the organization still has an AI sprawl problem. Approving applications doesn't necessarily standardize how they're configured or governed.

 AI sprawl vs. shadow AI vs. agent sprawl AI sprawl, shadow AI, and agent sprawl are closely related, but describe different challenges for IT.

 Shadow AI: Employees use AI tools or accounts that IT hasn't approved. Example: An employee copies and pastes a customer contract into a personal ChatGPT account. How to address it: Discover and inventory unapproved AI usage. Agent sprawl: AI agents multiply without clear ownership or lifecycle controls. Example: An abandoned internal agent keeps its access to company systems after its builder moves teams. How to address it: Establish processes for managing ownership, permission reviews, and retirement. AI sprawl: Fragmentation across approved and unapproved AI tools, models, accounts, connectors, and agents. Example: Departments independently manage different AI assistants and integrations. How to address it: Combine discovery with consistent governance of identity, access, data, and spend. Shadow AI and agent sprawl both contribute to AI sprawl, but neither fully captures the problem. Addressing either one in isolation leaves other sources of fragmentation unresolved. An organization could eliminate unauthorized AI use entirely and still have dozens of approved apps and integrations that IT manages independently.

 What causes AI sprawl? It's often easier to adopt an AI tool than to get one properly approved and connected. Leadership encourages teams to experiment with AI, and this usually happens before the organization has established ownership, integration standards, spending policies, or processes for retiring tools and agents. This creates several opportunities for sprawl to develop.

 Every tool, account, and model is managed separately Teams choose their own assistants, personal accounts run alongside company accounts, and individual subscriptions are purchased through expense reports. Teams may also select their own model providers, with no shared policies on which models are appropriate for specific tasks or how much they should cost. Every additional application or provider adds another set of administrative settings, permissions, and policies for IT to manage.

 Connections bypass employee identity Employees can extend their AI tools by connecting them to systems like Slack, Salesforce, Jira, and Google Drive through OAuth grants, API keys, or public MCP servers. Personal credentials and shared keys sit outside normal provisioning, so IT can't see or manage them like other accounts. The application may be approved, but the employee's integrations aren't centrally managed. A finance analyst who independently configures a NetSuite connector for a personal assistant has created exactly that kind of connection.

 Approved AI lacks company context An approved AI assistant isn't always the one employees find useful. People manually paste company data into prompts or set up their own connections to feed the assistant, and both workarounds happen outside IT's view. Each workaround creates another path for company information to reach AI outside established governance processes.

 Approved software adds AI without a new purchase Existing SaaS vendors regularly add AI capabilities to their products, sometimes including them in an organization's existing subscription. A CRM may introduce an AI assistant that accesses customer records, or a project management platform might provide automated task summaries. Because the underlying applications have already been approved, these features arrive through a product update, not a procurement decision. IT may never have reviewed the data handling or approved the new use.

 Agents and skills spread without owners Teams build agents and share reusable skills before anyone decides who owns them, reviews their permissions, or retires them. For example, an employee may build an agent to automate invoice follow-up, giving it access to a shared mailbox, file repository, and vendor portal so it can draft responses and pull supporting documents. Over time, the creator moves to a new role and stops monitoring the tool. No one is sure which team should update its permissions or remove access it no longer needs. As more people use the agent, each new version can inherit the same broad access, making it harder to track who maintains it or whether its permissions are still appropriate.

 Approving more AI tools doesn't automatically resolve these issues. The Netskope Cloud and Threat Report 2026 shows that from October 2024 to October 2025, more users started accessing generative AI with organization-managed accounts, jumping from 25% to 62%. At the same time, the share of AI users on personal AI apps dropped from 78% to 47%, and the share of users switching between personal and company accounts rose from 4% to 9%.

 The risks and costs of AI sprawl As AI sprawl grows, IT loses the ability to consistently enforce policies across the applications, models, and integrations employees use. This has several practical consequences.

 Data moves without consistent policies Different AI tools have their own data retention policies and access controls for submitted information, so no single policy applies. A financial document that can be handled appropriately through an enterprise AI account may be subject to different terms when uploaded through a personal account. Netskope reported that the average organization saw 223 generative AI data policy incidents per month. When the rules vary by tool, IT can't enforce one standard or show an auditor that one exists.

 Spending becomes difficult to attribute AI spend often ends up spread across subscriptions, expense reports, and model API bills. You might see the total cost for a given model or provider, but it's not always clear which teams, people, or workflows are driving that spend. That makes it difficult to spot duplicate subscriptions, set department budgets, or step in when usage goes over what you expected. Merge for Workforce cost controls attribute the cost of every request routed through Merge for Workforce to a specific team, person, and model.

 Access outlives employee roles Integrations that rely on unmanaged credentials can retain access after an employee changes teams or leaves. For example, an internal finance agent might still retrieve financial records through credentials that were never revoked during offboarding. IT can't rely on existing provisioning processes to remove access they don't manage.

 There's no reliable record of AI activity When every application and integration maintains separate logs, IT may struggle to reconstruct what happened if something goes wrong. If an agent updates a customer record or accesses sensitive information, IT needs to investigate who initiated the activity, which tool was called, and what action occurred. Without consistent AI audit logs , tracking down incidents and proving compliance takes much more effort, especially when some apps don't log sufficient detail or use nonstandard log formats.

 Why banning AI tools doesn't solve the problem Blocking unapproved AI applications can help reduce risk, but it doesn't eliminate the underlying demand for AI. Netskope found that 90% of organizations actively block at least one generative AI app, and the average organization blocks 10. But blocking a tool doesn't remove the need for it. Employees who rely on a particular tool to complete their work may keep using it through personal accounts or unmanaged devices if the company doesn't provide a viable alternative, giving IT even less visibility.

 Standardizing on a single AI assistant rarely works in practice. The needs of an engineering team using AI in their IDE are very different from those of a sales team prepping for meetings or a support team handling tickets. According to OneTrust's 2026 AI-Ready Governance Survey of 1,200 senior business decision-makers, a third had seen employees use unapproved AI tools because approved options or processes weren't available fast enough.

 The key difference is between standardizing the tools themselves and standardizing how those tools are governed. Organizations can accommodate different applications while establishing consistent policies for employee access, company data, approved models, and spending. That's exactly what AI governance platforms are built to do.

 For example, with Merge for Workforce , employees can continue working within their existing AI tools while IT manages what those tools can access. The goal is to make the approved AI environment easier to use than any alternative workarounds.

 How to control AI sprawl Controlling AI sprawl requires understanding your existing AI environments and creating a process to manage how they evolve. Consider how an IT team could apply the following eight steps to a finance department that uses ChatGPT, Claude, and an internal agent connected to NetSuite.

 Step 1: Inventory existing AI usage 

 Review SSO logs, OAuth grants, expense reports, and available AI discovery tools to identify applications, accounts, models, connectors, and agents across the organization. Record their associated owners and costs when possible, including the finance team's existing subscriptions and NetSuite integration. Without this baseline, IT can't reliably distinguish sanctioned AI usage from unmanaged activity or see where existing controls fall short.

 Step 2: Set approved tools and models by team 

 Decide which AI applications and models each department should use based on its workflows, data needs, and budget. Give finance access to approved assistants with a cost-effective default model and a more capable option for complex analysis, such as a quarter-end variance review.

 Step 3: Connect access to employee identity 

 Use directory groups and provisioning through an identity provider such as Okta or Entra so access follows employee roles. If you skip this, an analyst who moves to another team keeps finance access until someone remembers to remove it.

 Step 4: Standardize access to company systems 

 Route finance's NetSuite connection through an approved, maintained connector with defined permissions instead of letting each employee build their own integration. For example, Merge for Workforce distributes maintained connectors and approved MCP servers by group, allowing IT to decide which integrations teams can use without each employee building their own. Teams also don't have to adopt MCP to use the connectors. For more details, see Merge's guide to MCP governance platforms .

 Step 5: Provide governed company context 

 Make the information finance needs available through approved AI tools while enforcing each employee's existing permissions. With Merge for Workforce's Universal Context Layer, you can sync company data from your systems of record, including file storage, ticketing, and HRIS at launch. This data becomes context for employee AI, filtered by each employee's permissions.

 Step 6: Apply data policies and log tool calls 

 Use consistent data loss prevention (DLP) policies to block or redact sensitive information in tool calls, no matter which approved AI assistant is involved. For finance, this could prevent a bank account number from being transmitted to an external system through a tool call. Keep audit records that IT can export to its SIEM so they can review activities like agent access or changes to financial records.

 Step 7: Attribute spending and enforce budgets 

 Track AI consumption by employee, team, and model so that you can set a budget that alerts finance and hard caps for individual employees instead of waiting until renewal to review usage. Without granular attribution, IT might discover the department has exceeded its budget but can't identify which users or models drove the additional spending.

 Step 8: Review usage and retire what's no longer needed 

 Each quarter, check the share of AI activity on approved pathways, unattributed spending, and unused connectors or agents. Then remove access and retire any resources nobody uses, including internal agents whose original purpose has been superseded by newer workflows. Regular reviews help keep your AI environment organized and prevent it from slipping back into fragmentation.

 How Merge for Workforce helps contain AI sprawl Merge for Workforce gives employees AI access to approved connectors, company context, skills, and models while giving IT visibility and control. It covers Steps 2 through 7 above through four capabilities:

 Universal Context Layer: As described in Step 5, the Universal Context Layer brings data from supported systems of record into company context for employee AI. It does this while honoring the permissions your employees already have in place. MCP Gateway: IT can roll out approved connectors and public MCP servers to specific groups. With a shared skills library, teams can access the resources they need without passing skills back and forth between colleagues. Model routing and cost controls: IT determines which models each team can access, sets an org-wide hard cap, alerts per team and hard limits per person, and tracks spend by person, team, and model. This brings model selection and cost management under the same governance process. Security and governance: SCIM provisioning through Okta or Entra aligns access with employee identity, while DLP on every tool call and audit trails with SIEM export support consistent oversight. An MDM-deployed desktop client applies IT's configuration to managed machines, including blocking unapproved models and MCP servers. Employees can continue using ChatGPT, Claude, Cursor, Copilot, and Claude Code without learning a new AI client or independently configuring access to the resources they need. They can connect these tools through one IT-managed endpoint, and each tool call runs under the employee's identity.

 Discovering unmanaged AI tools takes separate tooling. Once IT understands where AI sprawl exists, Merge for Workforce provides a way to consolidate how approved AI is accessed and governed. Enterprises including Netflix and Unily have adopted Merge for Workforce.

 See how Merge for Workforce governs employee AI in the tools your teams already use. Book a demo . 

 FAQs Who should own AI sprawl inside a company? There should be one accountable owner, usually IT or the head of AI enablement, because sprawl lives in the tools, connections, and accounts IT already administers. Security establishes data and access policies, finance sets budgets and reviews attributed spending, legal and compliance determine data-handling and audit requirements, and individual business teams own the agents and skills they develop. While managing AI sprawl requires input from multiple departments, distributing the responsibility without assigning a single accountable owner can lead to the same fragmented decision-making that caused the sprawl in the first place.

 Is AI sprawl only a problem for large enterprises? No. Any company where employees use AI can run into tool sprawl, even a 50-person team where a few people are using different assistants. It quickly becomes unclear what data each tool can access. That said, the administrative overhead usually grows as companies get larger, since IT teams need to accommodate more departmental needs, more complex permissions, and a wider range of applications and systems of record.

 How much does AI sprawl cost? While there isn't a clear dollar figure for sprawl, you'll notice the costs in a few familiar areas. Teams often end up with duplicate subscriptions for similar tools, and model API spend can slip through the cracks without anyone tracking responsibility. Admins have to configure and audit each tool individually, which eats up time, and weak audit trails make incidents or compliance reviews more expensive. According to McKinsey's 2026 State of AI survey , about 20% of respondents said that AI-related operating costs, including token costs, limited how much they could use AI.

 How many AI tools does a typical company use? Netskope's Cloud and Threat Report 2026 found that the average organization now uses eight AI applications, up from six the year before. But counting applications alone doesn't show how widespread AI use has become. One application might include several accounts, models, connectors, or agents. IT teams need to track not just which applications employees use, but also the resources and permissions tied to each one.

 Melinda Gutermuth Technical Content Writer @Merge Read more The 20 best Claude connectors in 2027, by team AI Browse synced customer data in Merge Unified with Data Visualizer Product Manage your integrations with the Merge Unified MCP connector Subscribe to the Merge Blog Get stories from Merge straight to your inbox

 Subscribe × Get our best content every week Our weekly newsletter provides the best practices you need to build high performing product integrations.

 Your email Thank you! Your submission has been received! Oops! Something went wrong while submitting the form. Integrations Accounting integrations ATS integrations CRM integrations File storage integrations HR integrations Ticketing integrations All integrations Platform Merge Unified Merge Agent Handler Merge Gateway Why Merge How Merge works Localization Security Observability Common models Customization Developer tools Real-time data Platform architecture Personas Product Developers Go-to-market teams Use cases Power AI features Govern employee AI Auto-provision Knowledge base Financial analysis Candidate sourcing Project analysis Source leads Reconcile vendor payments Reconcile customer payments Information Documentation Blog Resource center Help center Changelog Merge for EU Partners Brand Company About us Careers © Merge 2026 Terms of Service Privacy Policy GDPR 

 Related 3 ways to drive business results with your new Merge integrations Related 3 ways to drive business results with your new Merge integrations 
 But Merge isn’t just a Unified  API product. Merge is an integration platform to also manage customer integrations.  gradient text But Merge isn’t just a Unified  API product. Merge is an integration platform to also manage customer integrations.  gradient text But Merge isn’t just a Unified  API product. Merge is an integration platform to also manage customer integrations.  gradient text But Merge isn’t just a Unified  API product. Merge is an integration platform to also manage customer integrations.  gradient text 

 ////// UTM SCapture, Store and populate omn form fields /////////////

 // ✅ Capture UTMs from URL and store them
 function captureUTMs() {
 const currentUrl = new URL(window.location.href);

 new URLSearchParams(currentUrl.search).forEach((value, param) => {
 // Only process allowed UTM params
 if (UTM_PARAMS.includes(param)) {
 // Store latest value in localStorage
 localStorage.setItem(param, value);
 }
 });
 }

 // ✅ Allowed UTM parameters
 const UTM_PARAMS = [
 "utm_campaign",
 "utm_content",
 "utm_medium",
 "utm_term",
 "utm_source",
 "gclid",
 "utm_btn",
 ];

 // ✅ Run script
 captureUTMs();

 document.addEventListener("DOMContentLoaded", () => {
 // List of UTM + tracking fields
 const fields = [
 "product",
 "state",
 "country",
 "city",
 "zipcode",
 "utm_campaign",
 "utm_content",
 "utm_medium",
 "utm_source",
 "utm_term",
 "utm_btn",
 "marketing_campaign",
 "gclid",
 "sponsorship_name",
 "demo_request_product",
 ];

 const prefix = "0-1_";

 fields.forEach((field) => {
 // ✅ Try both storage keys
 const value =
 localStorage.getItem(field) || localStorage.getItem(prefix + field);

 if (!value) return;

 // ✅ Try both input names/ids
 const selectors = [
 `input[name="${prefix + field}"]`,
 `input[name="${field}"]`,
 `input\\#${prefix + field}`,
 `input\\#${field}`,
 `input[name="initial_${field}"]`,
 ];

 selectors.forEach((selector) => {
 const input = document.querySelector(selector);
 if (input) {
 input.value = value;
 }
 });
 });

 document.querySelectorAll("[data-button-utm='true']").forEach((btn) => {
 const href = btn.getAttribute("href");
 if (!href) return;

 const url = new URL(href, window.location.origin);

 UTM_PARAMS.forEach((param) => {
 const value =
 localStorage.getItem(param) || localStorage.getItem(prefix + param);
 if (value) {
 url.searchParams.set(param, value);
 }
 });

 btn.setAttribute("href", url.toString());
 });
 });

 ////// END UTM SCapture, Store and populate omn form fields /////////////

document.addEventListener("DOMContentLoaded", function () {

 const modal = document.querySelector(".modal-window__reskin");
 const closeBtn = document.getElementById("close");
 const submitBtn = document.getElementById("blog-subscribe-form-submit");
 const successMessage = document.querySelector(".w-form-done");

 if (!modal) return;

 const STORAGE_SUBMITTED = "blogSubscribed";
 const STORAGE_CLOSED_AT = "blogModalClosedAt";
 const TWO_WEEKS = 14 * 24 * 60 * 60 * 1000;

 // =========================
 // STATE CHECK
 // =========================
 function hasSubmitted() {
 return localStorage.getItem(STORAGE_SUBMITTED) === "true";
 }

 function canShowAgainAfterClose() {
 const closedAt = localStorage.getItem(STORAGE_CLOSED_AT);
 if (!closedAt) return true;

 return (Date.now() - parseInt(closedAt, 10)) > TWO_WEEKS;
 }

 function canShowModal() {
 if (hasSubmitted()) return false;
 if (!canShowAgainAfterClose()) return false;
 return true;
 }

 // =========================
 // MODAL ACTIONS
 // =========================
 function openModal() {
 if (!canShowModal()) return;
 modal.classList.add("show");
 }

 function closeModal(e) {
 if (e) e.preventDefault();
 modal.classList.remove("show");
 localStorage.setItem(STORAGE_CLOSED_AT, Date.now().toString());
 }

 // =========================
 // SCROLL TRIGGER
 // =========================
 function onScroll() {
 if (!canShowModal()) return;

 const scrollPos = window.scrollY + window.innerHeight;
 const pageHeight = document.documentElement.scrollHeight;

 if (scrollPos >= pageHeight * 0.5) {
 openModal();
 window.removeEventListener("scroll", onScroll);
 }
 }

 // =========================
 // EVENTS
 // =========================

 window.addEventListener("scroll", onScroll);

 if (closeBtn) {
 closeBtn.addEventListener("click", closeModal);
 }

 if (submitBtn) {
 submitBtn.addEventListener("click", function () {
 localStorage.setItem(STORAGE_SUBMITTED, "true");
 });
 }

 // =========================
 // SUCCESS OBSERVER (Webflow form)
 // =========================
 if (successMessage) {
 const observer = new MutationObserver(() => {
 if (successMessage.style.display === "block") {
 localStorage.setItem(STORAGE_SUBMITTED, "true");
 }
 });

 observer.observe(successMessage, {
 attributes: true,
 attributeFilter: ["style"]
 });
 }

});

 const stickyBox = document.querySelector('.d-blog_toc-sticky-box'); 

 stickyBox.addEventListener('mouseenter', () => { 
 stickyBox.classList.add('hovered'); 
}); 

 stickyBox.addEventListener('mouseleave', () => { 
 stickyBox.classList.remove('hovered'); 
}); 
//hide table of content title when no h2 in body content
document.addEventListener('DOMContentLoaded', function() { 
 // Select the element with the attribute fs-toc-element="contents" 
 var tocContentsElement = document.querySelector('[fs-toc-element="contents"]'); 
 // Select the element with the attribute data-toc-title 
 var tocTitleElement = document.querySelector('[data-toc-title]'); 

 // Check if the tocContentsElement exists 
 if (tocContentsElement) { 
 // Get all H2 elements within the tocContentsElement 
 var h2Elements = tocContentsElement.querySelectorAll('h2'); 

 // If there are no H2 elements, hide the data-toc-title element 
 if (h2Elements.length === 0 && tocTitleElement) { 
 tocTitleElement.style.display = 'none'; // Hide the element 
 } 
 } 
});
