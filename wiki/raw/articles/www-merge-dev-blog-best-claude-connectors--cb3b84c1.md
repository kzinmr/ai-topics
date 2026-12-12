---
title: "The 20 best Claude connectors in 2027, by team"
url: https://www.merge.dev/blog/best-claude-connectors
fetched_at: 2026-12-12T10:03:36Z
source: Merge Blog
tags: [blog, raw]
---

The 20 best Claude connectors in 2027, by team 

 It’s wartime. See how leading AI companies are shipping like it Close Products For Builders Ship it in your product Data integrations Unified Ship customer-facing integrations across hundreds of apps through one API Agentic tools Agent Handler Connect your agent to thousands of pre-built tools LLM routing Gateway Route every LLM through one API, with spend and performance control For Workforce Govern internal AI Employee governance Merge for Workforce Push approved models, MCPs and skills straight to your team's AI tools, with cost controls and audit logging Platform
 
 Security
 SOC 2 · HIPAA · RBAC 

 Observability Logs & health monitoring Catalog 
 Data integrations Browse all 

 MCP connectors Browse all 
 AI models Browse all Solutions By use case Power AI products 
 Govern employee AI Auto-provision Candidate sourcing Knowledge base Project analysis Financial analysis Source leads Reconcile vendor payments Reconcile customer payments View all use cases Get AI workflow templates New By industry Financial services HR technology Private equity By function Product Developer GTM Customers Resources Resources Discover all of the resources Merge has to offer Visit resources Blog Data sheets eBooks Help center Events and webinars Careers Partners Pricing Docs Merge Unified Merge Agent Handler Merge Gateway Merge for Workforce Security Sign in Sign up Get a demo Table of contents

 Introduction Thousands of companies trust Merge to accelerate AI from PoC to production. Get a demo Just for you How to connect to the Google Drive MCP with Claude Code (4 steps) How to connect to the Notion MCP with Claude Code (4 steps) How to connect your agents to a HubSpot MCP via Claude Code The 20 best Claude connectors in 2027, by team Tim Bourcier Revenue Operations, Marketing Lead at Merge Claude is only as useful as what it can reach.

 Out of the box, it knows what you paste into the chat. With connectors, it can search your Drive, draft a reply in Gmail, update a Jira ticket or check a failing deploy, all from the same conversation.

 Anthropic's connector directory now lists nearly 1,300 connectors, so the hard part is picking. Below are the 20 we'd add first, grouped by the team that gets the most out of them. For each one we cover who makes it, what it can do, and anything to check before you rely on it.

 Each connector's name links to Merge's version of it. Merge's connectors also work in Claude Desktop and Claude Code through Merge for Workforce .

 What is a Claude connector? In Anthropic's words, "Connectors let Claude access your apps and services, retrieve your data, and take actions within connected services."

 Under the hood, connectors use MCP (Model Context Protocol), the open standard that lets an AI model call tools in another app. You don't need to know how it works to use one. It does explain why you can add your own connector by pasting an MCP server URL.

 Connectors you add in Claude work in Claude on the web, Claude Desktop and the iOS and Android apps. If you log into Claude Code with your claude.ai account, they show up there too. Claude Code's docs put it plainly: connectors "you've added in claude.ai ... are automatically available in Claude Code." Developers can also use them through the API with Anthropic's MCP Connector.

 How we picked Every connector on this list meets three bars:

 It's in Anthropic's directory today. We checked each listing on claude.com in December 2026. GitHub is the one exception, and we explain why below. The app's own company publishes it. Every pick except Microsoft 365 is published by the app's vendor. Anthropic publishes the Microsoft 365 connector itself. It covers work most teams do every week. We left out niche and single-industry connectors, even good ones. We didn't rank them against each other. A finance team and a design team need different things, so the list is grouped by team instead.

 Files and documents Google Drive (made by Google). Claude can search your documents, read file contents and upload new files. It can also share, move and trash files, with one catch from Anthropic's support docs: "Claude can change only files it created." To edit existing Docs, Sheets and Slides, Google has separate connectors for each.

 Microsoft 365 (made by Anthropic). With a work or school account, one connector covers SharePoint , OneDrive , Outlook and Teams . A personal account gets Outlook and OneDrive only. On work accounts, write tools need an admin: "If your admin has enabled write tools, Claude can also draft and send emails, manage calendar events, create and update files, and send Teams messages." From December 9, Anthropic began turning those tools on, set to Always ask, for Team and Enterprise orgs that added the connector before November 9. You can connect one Microsoft account at a time.

 Box (made by Box). Search, edit and get insights on your Box content. Claude can upload files and create folders, handy if your team files contracts or reports there.

 Related: How to connect a Box MCP with Claude Code (4 steps) 

 Email, calendar and meetings Gmail (made by Google). The listing sums it up as "Draft replies, summarize threads, & search your inbox." It can also send, forward, label and trash messages. Since November 12, on paid plans, it can download attachments up to about 12 MB, so Claude can read the PDF in a thread, not only the email around it.

 Google Calendar (made by Google). Claude can view your schedule, create, update and delete events, and respond to invites. Ask it to move a meeting or reply to an invite without leaving the chat.

 Zoom for Claude (made by Zoom). "Search, recap, and act on your Zoom meetings." Claude can pull up a past meeting and recap it, and it can create, update and delete meetings.

 Google's connectors share a limit: Claude only sees the Gmail, Calendar and Drive data for the one Google account you connected. If you keep a work and a personal account, pick one.

 Related: How to connect a Google Calendar MCP with Claude Code (4 steps) 

 Team chat Slack (made by Slack). "Send messages, create canvases, and fetch Slack data." This is the one most teams add first. Ask it to catch you up on a channel you missed, or to post the update once you've agreed on the wording.

 If your company runs on Teams instead, the Microsoft 365 connector above can read Teams chats with a work account, and send messages once write tools are on.

 Docs, wikis and project management Notion (made by Notion). Search, update and build on your Notion workspace. With 69 tools, it's one of the deepest connectors in the directory. Claude can read pages, create new ones and update databases.

 Atlassian (made by Atlassian). One connector for Jira , Confluence , Bitbucket and Loom, and it works "with your existing Atlassian permissions." So Claude sees only what you could see yourself. Jira delete tools stay off unless an admin turns them on.

 Linear (made by Linear). Manage issues, projects and team workflows. Claude can create and update issues and projects and add comments, which makes it fast to turn a meeting's action items into tickets.

 Asana (made by Asana). Coordinate tasks, projects and goals. Claude can read and update tasks, and help set up new tasks and projects.

 Sales and customer support HubSpot (made by HubSpot). "CRM context for every answer, insight, and action." It has 44 tools, including ones that manage CRM records, emails and pages. Claude can look up a deal before a call or update a contact after one.

 Salesforce (made by Salesforce, beta). Salesforce's connector is listed as "Salesforce - Beta" and described as a beta service. It has four tools so far. It's worth trying if your team lives in Salesforce, but test it on real tasks before you build a process around it.

 Intercom (made by Intercom). "Access to Intercom data for better customer insights." Its tools read Intercom data, so use it to look things up rather than to act. It's handy for spotting trends across support conversations.

 Design and creative Figma (made by Figma). "Generate diagrams and better code from Figma context." Claude reads your Figma designs and can create FigJam diagrams. Use it to write code that matches a design, or to turn a written spec into a diagram.

 Canva (made by Canva). Search, create, autofill and export Canva designs. Useful for marketing teams that make the same kind of asset over and over, like social posts from a brand template.

 Engineering Sentry (made by Sentry). "Search, query, and debug errors intelligently." Claude can search and query errors, and update issues and projects in Sentry.

 Vercel (made by Vercel). The listing says it can "analyze, debug, and manage projects and deployments." The seven tools listed today look up project and deployment data, so check the tool list before you count on it to change anything.

 Supabase (made by Supabase). Manage databases, authentication and storage. Its 40 tools include running SQL and applying migrations. That's a lot of power over a production database, so set the risky actions to Always ask.

 Stripe (made by Stripe). Payment and financial tools, with separate read and write tools. Claude can look up payment data, or make changes in Stripe if you allow it.

 What about GitHub ? GitHub isn't in the connector directory. In Claude, it's a built-in integration that syncs files from a repo into a chat. It doesn't pull commit history or pull requests. For Claude Code, Anthropic publishes a GitHub plugin that runs GitHub's official MCP server and can open and change issues and pull requests.

 How to add a Claude connector 1. In Claude, open Plugins in the sidebar. On November 20, one Plugins page replaced the separate Skills, Connectors and Plugins tabs on Free, Pro, Max and Ultra. It started rolling out to Team on November 30, with Enterprise to follow. On older layouts, go to Customize > Connectors .

 2. Click + and browse the directory.

 3. Click Connect or Install on the connector you want.

 4. Sign in to the app and approve the access it asks for.

 To add a connector that isn't in the directory, choose Add custom connector and paste the remote MCP server's URL. The server must be reachable over the public internet on port 443. Every plan can add custom connectors, but Free accounts are limited to one. Since December 3, paid plans can also add one from the terminal.

 On Team plans, only Owners and Primary Owners can add custom connectors.

 Limits to know before you rely on connectors Each person signs in for themselves. When an admin enables a connector, "users individually connect to and enable that connector." The exception is a connector set up with a shared credential, like an API key. Everyone who uses it then gets that key's access. One account per app, for some apps. Microsoft 365 takes one account at a time, and Google connectors see only the account you connected. Custom connectors have fewer features. They can't transfer files, and to change one you remove it and add it again. File transfer is still in beta. Claude can save files to a connected app, up to 500 MB each and 10 at a time. Sending files has lower limits. It only works with directory connectors whose developer added file support, and it's off by default on Team and Enterprise. Lots of connectors at once. With 10 or more active, Anthropic suggests switching tool access to On demand. Rolling out Claude connectors to your whole company On Team and Enterprise plans, the controls sit in Organization settings > Connectors . Owners decide which connectors the company can use. "Enabling a connector makes it available to your team, but it doesn't automatically grant anyone access." Each person still connects their own account.

 For each action a connector offers, an Owner picks one of three settings: Always allow, Always ask or Blocked. Use Blocked for anything you'd never want an assistant to do without a person, like deleting records. Use Always ask for actions that send or change something.

 A few newer controls are worth knowing:

 Auto-connect (generally available December 1). On Team and Enterprise, members with a matching account connect to supported apps on first use. It supports 34 connectors. There are two modes. The Claude-issued mode only checks that the person belongs to your Claude organization, not SSO, MFA or the app's own sign-in rules. The IdP-managed mode relies on your SSO. Domain restriction (Enterprise). Owners can stop services on your verified domain from connecting to Claude accounts outside your org. Admin API (beta, December 9, Enterprise). Admins can list the organization's connectors and manage connector requests through the API. Sensitivity labels (Enterprise, generally available December 2, off by default). Claude can block Microsoft 365 files and emails based on their Purview sensitivity label. All of this covers Claude, and most companies run more than one AI tool. Engineering might live in Cursor while sales works in ChatGPT. Each tool keeps its own connector settings, sign-ins and logs, so IT sets the same rules over and over and still sees usage and spend split across them.

 That's the problem Merge for Workforce solves. It pushes approved models, MCP servers and skills straight to your team's AI tools, with cost controls and audit logging built in. It works with Claude Desktop, Claude Code, ChatGPT Enterprise, Cursor and Copilot.

 One set of connectors for every tool. Merge has 300+ pre-built connectors that give AI read and write access to the systems your business runs on, and Merge maintains them. When a vendor's API changes, nothing on your side breaks. Rules applied on every call. Every request passes through Merge, where identity, permissions, company context, model routing and audit are applied before it reaches a tool or a model. Rolled out through your MDM. A lightweight client ships through your existing MDM and configures your team's AI tools to use approved connectors and models. Cost you can trace. Every call is attributed to a person, a team and a model, with cost attached. Related: A guide to evaluating MCP governance platforms 

 Book a demo to see Merge for Workforce run against your own AI tools.

 FAQ What are Claude connectors? Connectors link Claude to the apps you already use, like Google Drive, Slack or Jira. Once connected, Claude can read data from those apps and take actions in them, such as drafting an email or updating a ticket. They're built on MCP, the open standard for connecting AI models to tools.

 Are Claude connectors free? Connectors work on every Claude plan, including Free. Free accounts can add only one custom connector. Some features are limited to paid or business plans, like adding a connector from the terminal (paid plans) and auto-connect (Team and Enterprise).

 How many Claude connectors are there? Anthropic's directory showed nearly 1,300 connectors in December 2026. The count changes often as vendors add new ones.

 Do Claude connectors work in Claude Code? Yes. Connectors you add in claude.ai are automatically available in Claude Code. You need to be logged into Claude Code with that claude.ai account. They also work in Claude Desktop, the mobile apps and, through the MCP Connector, the API.

 Is there a GitHub connector for Claude? Not in the connector directory. Claude has a built-in GitHub integration that syncs repo files into a chat, without commit history or pull requests. For Claude Code, there's an official GitHub plugin that can work with issues and pull requests.

 Can I connect more than one account to the same connector? Not for Microsoft 365 or Google. Microsoft 365 takes one account at a time, and Google connectors only see the account you connected. Anthropic doesn't publish a general rule for other connectors.

 Can admins control what Claude does through a connector? Yes, on Team and Enterprise plans. Owners choose which connectors the company can use, and set each action to Always allow, Always ask or Blocked. Enterprise admins can also list connectors through the Admin API, which is in beta.

 How do I build a custom Claude connector? Run a remote MCP server that's reachable over the public internet on port 443. Then open Plugins (or Customize > Connectors on older layouts), choose Add custom connector and paste the server's URL. It can sign in with OAuth, an API key or no sign-in at all.

 How do I manage connectors across Claude, ChatGPT and Cursor? Each AI tool has its own connector settings, so on their own you'd set up and audit each one separately. A governance layer like Merge for Workforce gives every tool the same approved connectors, applies identity and permissions on every call, and logs it all in one place.

 Tim Bourcier Revenue Operations, Marketing Lead @Merge Read more What is AI sprawl? Causes, risks, and how to control it AI Browse synced customer data in Merge Unified with Data Visualizer Product Manage your integrations with the Merge Unified MCP connector Subscribe to the Merge Blog Get stories from Merge straight to your inbox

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
