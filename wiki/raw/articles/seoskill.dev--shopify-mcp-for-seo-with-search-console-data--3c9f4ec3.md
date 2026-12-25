---
title: "Shopify MCP for SEO, with Search Console data"
source_url: "https://seoskill.dev/integrations/shopify"
scraped: 2026-12-25
scraped_by: x-accounts-scan (@iannuttall)
type: raw-article
---

# Shopify MCP for SEO, with Search Console data

Source: https://seoskill.dev/integrations/shopify

IN
Written by AI and
Ian Nuttall
X:
81.8k
YouTube:
16.9k
LinkedIn:
4.5k
Ian Nuttall
More than 20 years in SEO. Founder of Practical Programmatic, a programmatic SEO course with over 1,000 students, and of URL Monitor, sold for $250,000.
AI writes these pages. I plan each one, gather the data from real sources and review the draft before it goes live.
See my background
Shopify MCP for SEO fixes
Connect Shopify's own tools so your agent can make the fixes SEO Skill finds on your product and collection pages.
A Shopify store you own, on any Shopify plan. Shopify charges nothing extra for the connector or the CLI, and your AI tool bills its own subscription.
Short answer
Use SEO Skill with Shopify's own tools. SEO Skill finds the product and collection pages to fix in your Search Console and tells your agent where each fix lives in Shopify. Shopify's connector makes the change in Claude or ChatGPT, and Shopify's AI Toolkit and CLI make it in Claude Code, Codex or Cursor. Your agent shows you each change before it saves, and SEO Skill itself never changes your store.
How does SEO Skill work with Shopify?
SEO Skill finds the fix in your own data, and the Shopify connector or CLI makes the edit with the access you give it. SEO Skill does not write to your site.
Find what to fix
seo_report
Ask for the issues section of the report. It lists striking distance queries, low click-through rates and quick wins from your Search Console, each with an id.
Check the page first
seo_page
Your agent reads the live page, its Google index status and the queries it gets clicks for, so it edits the right thing.
Make the change in Shopify
The Shopify connector or CLI saves the new title, copy or description. Ask for a draft when you want to read it before it goes live.
Mark it fixed
seo_report
Tell your agent it is done. The issue is marked fixed, and if it shows up again later the report says so.
See what happened
seo_compare
A few weeks later, compare clicks and positions before and after the date you made the change.
Which Shopify MCP server should I use?
The one that matches the AI tool you use. SEO Skill gives both the same fixes.
Shopify connector, for chat apps
For Claude, ChatGPT and other chat apps. You install it from the app and approve access in your Shopify admin. It edits products, collections and theme files by name, and reaches pages, blogs and metafields through the Admin API.
AI Toolkit and Shopify CLI, for coding agents
For Claude Code, Codex and Cursor. The toolkit teaches the agent Shopify, and the CLI runs Admin API changes on your store after you sign in with the access a change needs. It suits bulk changes, such as many titles at once.
What can the Shopify connector or CLI change?
Shopify runs your sitemap, server, domains and checkout itself, so SEO Skill does not suggest changes there. The connector changes items one at a time, so a large batch can stop partway, and it cannot change payments, taxes or domains.
SEO titles and meta descriptions
Each product, collection and page has its own search engine listing. Both routes can change it. The connector has no named action for it, so check the result in your admin.
Product and collection copy
Titles, descriptions and image alt text. The connector changes one item at a time, and the CLI can change many in one go.
Redirects
The URL redirects under Online Store, Navigation. The CLI adds them, and changing a handle can redirect the old URL for you.
Keeping a page out of Google
Shopify's hidden setting on a product, page or post adds noindex and drops it from your sitemap. Your agent asks before it hides anything.
Theme fixes
Canonicals, structured data, headings, robots.txt and links in product cards live in your theme. The connector asks before it publishes a theme, and the CLI pushes an unpublished copy for you to publish.
What do you ask your agent?
Prompts like these, each starting with your own numbers and ending with an edit you can check.
Which pages bring the most sales from Google?
Your agent reads sales by landing page from Shopify and lists the best sellers in SEO Skill's business context, so their fixes come first.
Which collection pages rank on page two, and rewrite their descriptions.
SEO Skill lists the queries and pages close to page one. Your agent updates each collection description after you agree.
Which products get impressions but almost no clicks?
The low CTR section gives the product URLs and their queries, so the agent can suggest better SEO titles.
Did our new collection pages get indexed?
SEO Skill checks each URL with URL Inspection and reports what Google says.
Where do the issues come from?
From your Search Console data. The same guide covers other platforms too.
Questions about Shopify and SEO Skill
Does SEO Skill change my Shopify store?
No. SEO Skill only reads Search Console, Google Analytics and your keyword data. Shopify's connector or CLI makes the edits, with the access you approve.
Do I need a developer?
No. In a chat app you approve the connector and ask for the change. A coding agent runs the CLI for you and asks before each change.
Is the Shopify Dev MCP the same thing?
No. The Dev MCP gives coding agents Shopify docs and API schemas and never touches a store. The AI Toolkit adds the CLI commands that make store changes.
Sources for Shopify:
Connector actions, limits, install
,
Supported AI tools
,
AI Toolkit
,
CLI store commands
,
SEO titles and hidden pages
.
Connect Shopify and SEO Skill
Give your agent the setup prompt. It adds SEO Skill and the Shopify connector or CLI, waits while you sign in, and then you can ask for the first fix on your Shopify site.
Claude Code
Codex
Cursor
Any agent
Paste it into Claude Code and it sets everything up, including your Google sign-in.
Copy prompt
New accounts get $1 of free research once a Search Console site is connected. We may ask for a card first, with no charge.
Set up SEO Skill in Claude Code so you can work on my site's SEO with my own Search Console data. Do every step yourself and only stop when you need me.

1. If `seo --version` fails, install the SEO Skill CLI with `npm i -g seo`. If Node.js is missing or too old for it, install the current LTS release of Node.js yourself, such as with Homebrew, winget or nvm, and ask me only when it needs my password or approval.
2. Add the hosted MCP server for every project with `claude mcp add --transport http --scope user seoskill https://seoskill.dev/mcp`. Skip this if `claude mcp get seoskill` already shows that URL.
3. Run `claude mcp login seoskill`. It opens my browser. Tell me to sign in with Google there, which creates my free seoskill.dev account, and wait until it finishes. If it times out, ask me to type /mcp, choose seoskill and sign in.
4. Run `seo login`. It prints a link and a code. Show me both and ask me to open the link, sign in with the same Google account and click "Link this machine". Wait until I say it is done, then run `seo login` again to finish.
5. Run `seo skill install` to add the SEO skill.
6. Run `claude mcp list` and check that seoskill shows as Connected. If it does not, read the error from `claude mcp get seoskill` and fix it.
7. Run `seo sites` and ask me which site to start with. If it lists none, tell me the Google account I used needs access to a Search Console property. Its last line shows my plan and how much usage is left: tell me that in a sentence.
8. When you write the business context for my site, put Shopify under "## Platform", so the next steps say how to make each fix in Shopify.
9. If you are a chat app such as Claude or ChatGPT, tell me to install Shopify's own connector, such as the Shopify connector in Claude's directory or the Shopify plugin in ChatGPT, and to approve write access in my Shopify admin. Without write access it can only read. If you are a coding agent such as Claude Code, Codex or Cursor, install Shopify's AI Toolkit, ask me for my store's myshopify.com address, and run `shopify store auth` with only the scopes a change needs when the first change comes. Wait until I say it is done.
10. Show me each product, collection or theme change before you save it.

When it's connected, tell me to restart Claude Code with `claude --continue` so the seoskill tools load. After that, use the seoskill MCP tools for my data. Call seo_next for the site I picked and do the step it returns. Use the `seo` CLI only for site crawls, which run on my machine. If my site is a Shopify store, offer to connect Shopify's own connector or AI Toolkit so you can make its fixes, as https://seoskill.dev/integrations/shopify explains. Research such as keywords, competitors, backlinks and AI answers works without my own key: it uses my plan's usage or my free credit. A paid plan also sends pages to Google through seo_submit at $0.10 a URL from that usage, with no Index My Site sign-up. Show me the quote and ask before sending. If I connected my own Index My Site, use its credits instead. Bing through IndexNow is free. When a tool says I have used 50%, 80% or all of it, tell me in one line and offer the next step it gives, such as moving to the next plan. If a tool fails with USAGE_LIMIT, tell me that paid action is paused and keep going with the free tools. If I ask which plan to pick, or a tool says I need one, ask me how many sites I want in the weekly site audit, how many AI questions I want tracked each week and how much research I expect, then suggest the plan that covers it with the guide in seo_account's plan option. You can pick or change my plan, buy a top-up, set auto-reload or cancel with seo_account, but only after I say yes to that exact step and price. If it returns a Stripe link, give it to me to pay. Only add a site to the weekly site audit when I ask.
Paste it into Codex and it sets everything up, including your Google sign-in.
Copy prompt
New accounts get $1 of free research once a Search Console site is connected. We may ask for a card first, with no charge.
View the full prompt
Codex setup guide
Set up SEO Skill in Codex so you can work on my site's SEO with my own Search Console data. Do every step yourself and only stop when you need me.

1. If `seo --version` fails, install the SEO Skill CLI with `npm i -g seo`. If Node.js is missing or too old for it, install the current LTS release of Node.js yourself, such as with Homebrew, winget or nvm, and ask me only when it needs my password or approval.
2. Add the hosted MCP server with `codex mcp add seoskill --url https://seoskill.dev/mcp`. Skip this if `codex mcp get seoskill` already shows that URL. Some steps need network access or write outside this folder, so ask me to approve them.
3. Run `codex mcp login seoskill`. It opens my browser. Tell me to sign in with Google there, which creates my free seoskill.dev account, and wait until it finishes.
4. Run `seo login`. It prints a link and a code. Show me both and ask me to open the link, sign in with the same Google account and click "Link this machine". Wait until I say it is done, then run `seo login` again to finish.
5. Run `seo skill install` to add the SEO skill.
6. Run `codex mcp list` and check that seoskill is enabled and signed in. If it is not, read the error and fix it.
7. Run `seo sites` and ask me which site to start with. If it lists none, tell me the Google account I used needs access to a Search Console property. Its last line shows my plan and how much usage is left: tell me that in a sentence.
8. When you write the business context for my site, put Shopify under "## Platform", so the next steps say how to make each fix in Shopify.
9. If you are a chat app such as Claude or ChatGPT, tell me to install Shopify's own connector, such as the Shopify connector in Claude's directory or the Shopify plugin in ChatGPT, and to approve write access in my Shopify admin. Without write access it can only read. If you are a coding agent such as Claude Code, Codex or Cursor, install Shopify's AI Toolkit, ask me for my store's myshopify.com address, and run `shopify store auth` with only the scopes a change needs when the first change comes. Wait until I say it is done.
10. Show me each product, collection or theme change before you save it.

When it's connected, tell me to restart Codex so the seoskill tools load. In a terminal, `codex resume --last` keeps this conversation. After that, use the seoskill MCP tools for my data. Call seo_next for the site I picked and do the step it returns. Use the `seo` CLI only for site crawls, which run on my machine. If my site is a Shopify store, offer to connect Shopify's own connector or AI Toolkit so you can make its fixes, as https://seoskill.dev/integrations/shopify explains. Research such as keywords, competitors, backlinks and AI answers works without my own key: it uses my plan's usage or my free credit. A paid plan also sends pages to Google through seo_submit at $0.10 a URL from that usage, with no Index My Site sign-up. Show me the quote and ask before sending. If I connected my own Index My Site, use its credits instead. Bing through IndexNow is free. When a tool says I have used 50%, 80% or all of it, tell me in one line and offer the next step it gives, such as moving to the next plan. If a tool fails with USAGE_LIMIT, tell me that paid action is paused and keep going with the free tools. If I ask which plan to pick, or a tool says I need one, ask me how many sites I want in the weekly site audit, how many AI questions I want tracked each week and how much research I expect, then suggest the plan that covers it with the guide in seo_account's plan option. You can pick or change my plan, buy a top-up, set auto-reload or cancel with seo_account, but only after I say yes to that exact step and price. If it returns a Stripe link, give it to me to pay. Only add a site to the weekly site audit when I ask.
Paste it into Cursor and it sets everything up, including your Google sign-in.
Copy prompt
New accounts get $1 of free research once a Search Console site is connected. We may ask for a card first, with no charge.
View the full prompt
Cursor setup guide
Set up SEO Skill in Cursor so you can work on my site's SEO with my own Search Console data. Do every step yourself and only stop when you need me.

1. If `seo --version` fails, install the SEO Skill CLI with `npm i -g seo`. If Node.js is missing or too old for it, install the current LTS release of Node.js yourself, such as with Homebrew, winget or nvm, and ask me only when it needs my password or approval.
2. Add the hosted MCP server for every project. In ~/.cursor/mcp.json, add `"seoskill": { "url": "https://seoskill.dev/mcp" }` under "mcpServers". Create the file if it is missing, and keep every other server in it.
3. Ask me to open the MCP section of Cursor's settings and sign in when seoskill asks for it. I sign in with Google, which creates my free seoskill.dev account. Wait until I say it is done.
4. Run `seo login`. It prints a link and a code. Show me both and ask me to open the link, sign in with the same Google account and click "Link this machine". Wait until I say it is done, then run `seo login` again to finish.
5. Run `seo skill install` to add the SEO skill.
6. Ask me to check that seoskill shows as connected with its tools listed in Cursor's settings. If it shows an error, read it with me and fix it.
7. Run `seo sites` and ask me which site to start with. If it lists none, tell me the Google account I used needs access to a Search Console property. Its last line shows my plan and how much usage is left: tell me that in a sentence.
8. When you write the business context for my site, put Shopify under "## Platform", so the next steps say how to make each fix in Shopify.
9. If you are a chat app such as Claude or ChatGPT, tell me to install Shopify's own connector, such as the Shopify connector in Claude's directory or the Shopify plugin in ChatGPT, and to approve write access in my Shopify admin. Without write access it can only read. If you are a coding agent such as Claude Code, Codex or Cursor, install Shopify's AI Toolkit, ask me for my store's myshopify.com address, and run `shopify store auth` with only the scopes a change needs when the first change comes. Wait until I say it is done.
10. Show me each product, collection or theme change before you save it.

When it's connected, tell me to start a new chat so the seoskill tools load, and give me a message to send there that asks you to run seo_next for the site I picked. After that, use the seoskill MCP tools for my data. Call seo_next for the site I picked and do the step it returns. Use the `seo` CLI only for site crawls, which run on my machine. If my site is a Shopify store, offer to connect Shopify's own connector or AI Toolkit so you can make its fixes, as https://seoskill.dev/integrations/shopify explains. Research such as keywords, competitors, backlinks and AI answers works without my own key: it uses my plan's usage or my free credit. A paid plan also sends pages to Google through seo_submit at $0.10 a URL from that usage, with no Index My Site sign-up. Show me the quote and ask before sending. If I connected my own Index My Site, use its credits instead. Bing through IndexNow is free. When a tool says I have used 50%, 80% or all of it, tell me in one line and offer the next step it gives, such as moving to the next plan. If a tool fails with USAGE_LIMIT, tell me that paid action is paused and keep going with the free tools. If I ask which plan to pick, or a tool says I need one, ask me how many sites I want in the weekly site audit, how many AI questions I want tracked each week and how much research I expect, then suggest the plan that covers it with the guide in seo_account's plan option. You can pick or change my plan, buy a top-up, set auto-reload or cancel with seo_account, but only after I say yes to that exact step and price. If it returns a Stripe link, give it to me to pay. Only add a site to the weekly site audit when I ask.
Paste it into your agent and it sets everything up, including your Google sign-in.
Copy prompt
New accounts get $1 of free research once a Search Console site is connected. We may ask for a card first, with no charge.
Set up SEO Skill in this agent so you can work on my site's SEO with my own Search Console data. Do every step yourself and only stop when you need me.

1. If `seo --version` fails, install the SEO Skill CLI with `npm i -g seo`. If Node.js is missing or too old for it, install the current LTS release of Node.js yourself, such as with Homebrew, winget or nvm, and ask me only when it needs my password or approval.
2. Add the hosted MCP server https://seoskill.dev/mcp to this agent as a remote HTTP MCP server named seoskill, for every project. Use this agent's own command or config file and keep its other servers. If you cannot add MCP servers yourself, find this agent's steps at https://seoskill.dev/integrations and walk me through them.
3. Start this agent's MCP sign-in for seoskill, or tell me how to start it. I sign in with Google, which creates my free seoskill.dev account. Wait until it finishes.
4. Run `seo login`. It prints a link and a code. Show me both and ask me to open the link, sign in with the same Google account and click "Link this machine". Wait until I say it is done, then run `seo login` again to finish.
5. Run `seo skill install` to add the SEO skill.
6. Check that this agent lists seoskill as connected. If it does not, read the error and fix it.
7. Run `seo sites` and ask me which site to start with. If it lists none, tell me the Google account I used needs access to a Search Console property. Its last line shows my plan and how much usage is left: tell me that in a sentence.
8. When you write the business context for my site, put Shopify under "## Platform", so the next steps say how to make each fix in Shopify.
9. If you are a chat app such as Claude or ChatGPT, tell me to install Shopify's own connector, such as the Shopify connector in Claude's directory or the Shopify plugin in ChatGPT, and to approve write access in my Shopify admin. Without write access it can only read. If you are a coding agent such as Claude Code, Codex or Cursor, install Shopify's AI Toolkit, ask me for my store's myshopify.com address, and run `shopify store auth` with only the scopes a change needs when the first change comes. Wait until I say it is done.
10. Show me each product, collection or theme change before you save it.

When it's connected, tell me what to restart so the seoskill tools load, and give me a message to send afterwards that asks you to run seo_next for the site I picked. After that, use the seoskill MCP tools for my data. Call seo_next for the site I picked and do the step it returns. Use the `seo` CLI only for site crawls, which run on my machine. If my site is a Shopify store, offer to connect Shopify's own connector or AI Toolkit so you can make its fixes, as https://seoskill.dev/integrations/shopify explains. Research such as keywords, competitors, backlinks and AI answers works without my own key: it uses my plan's usage or my free credit. A paid plan also sends pages to Google through seo_submit at $0.10 a URL from that usage, with no Index My Site sign-up. Show me the quote and ask before sending. If I connected my own Index My Site, use its credits instead. Bing through IndexNow is free. When a tool says I have used 50%, 80% or all of it, tell me in one line and offer the next step it gives, such as moving to the next plan. If a tool fails with USAGE_LIMIT, tell me that paid action is paused and keep going with the free tools. If I ask which plan to pick, or a tool says I need one, ask me how many sites I want in the weekly site audit, how many AI questions I want tracked each week and how much research I expect, then suggest the plan that covers it with the guide in seo_account's plan option. You can pick or change my plan, buy a top-up, set auto-reload or cancel with seo_account, but only after I say yes to that exact step and price. If it returns a Stripe link, give it to me to pay. Only add a site to the weekly site audit when I ask.
