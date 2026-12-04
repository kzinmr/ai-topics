---
title: "Intuit and OpenAI build NightFalcon to secure complex workflows"
url: "https://openai.com/business/customer-stories/intuit"
fetched_at: 2026-12-04T10:01:00+00:00
source: "OpenAI News"
tags: [blog, raw]
---

# Intuit and OpenAI build NightFalcon to secure complex workflows

Source: https://openai.com/business/customer-stories/intuit

As AI accelerates code production, it can become harder to stay on top of vulnerabilities across systems and workflows. Intuit and OpenAI collaborated to tackle a challenge many companies share: finding security flaws in complex business workflows that span services and repositories.
Together, they built NightFalcon, an AI-powered security-review system that uses a combination of OpenAI models available through Daybreak Red and Daybreak Blue. It reviews how business rules and permissions hold up across services and repositories, connecting potential vulnerabilities to the workflows they affect so engineers can validate and fix them. The result is a review that connects issues across services to their business impact, giving engineers the context, evidence, and reproduction steps they need to understand the problem and work on a fix.
In its own use of NightFalcon, Intuit reports that 87% of the system’s findings were confirmed vulnerabilities that were fixed, with the remainder assessed as benign.
“Intuit and OpenAI built NightFalcon together to tackle a challenge many companies share: potential security gaps that span multiple services. We open-sourced it so other security teams can build on it and raise the bar for how complex workflows are reviewed.”
—Atticus Tysen, Chief Information Security Officer and Chief Information Officer, Intuit
As AI enables teams to write and change code more quickly, security teams have more code to keep up with. Each change can affect who can access data or where business rules are enforced. A feature can pass its functional tests and still leave a security gap.
Consider a reimbursement workflow in which one service records requests, another approves them and a third sends payments. If the system doesn’t check who is allowed to edit a request, one user could change another person’s approved amount from $50 to $500. If that change doesn’t trigger a new approval, the payment service could see the request as approved and pay the higher amount.
Beyond approval failures like this one, NightFalcon looks for authorization gaps, excessive permissions, and missing authentication. It examines how these weaknesses affect the full business workflow, including who can take an action and which service should enforce each rule.
Investigating those connections manually across products and frequent releases takes substantial engineering effort. Intuit built NightFalcon to make that work more routine and give engineers a clearer path from finding to fix.
“AI makes it practical to trace business workflows across services and repositories, connect code with the rules it should enforce, and surface potential issues for engineers to investigate,”
—Erick Lee, Vice President, Cybersecurity, Intuit
NightFalcon pairs Intuit’s application knowledge with the cyber capabilities of OpenAI models available through Daybreak Blue and Daybreak Red. Together, they built on Intuit’s initial implementation, refining agent instructions, context engineering, and orchestration to guide how the models investigate potential vulnerabilities.
NightFalcon starts by mapping how an application’s services, data, and workflows connect in a code graph. Teams can supply policies and authorization rules to guide the review and which service should enforce that permission.
Using this context, agents investigate potential vulnerabilities and follow workflows through the application to look for flaws in business logic.
Higher-severity findings then undergo adversarial review, with separate agents challenging the evidence. That review can reject a finding, narrow its scope, or identify questions for an engineer to resolve. NightFalcon brings the results together in reports for security and engineering teams, including the affected code, supporting evidence, reproduction steps, and suggested fixes so engineers can validate and address the issues.
“Engineers spend considerable time mapping security findings to business impact and vetting AI-generated claims. NightFalcon reduces that effort by explaining findings in terms of application workflows and business rules, and having agents debate the evidence before engineering review.”
—Mukesh Aggarwal, Distinguished Engineer, Cybersecurity, Intuit
Intuit reports that 87% of NightFalcon findings were confirmed vulnerabilities that were fixed, with the remainder assessed as benign. The most common findings were authorization gaps (about 3 in 10), excessive permissions (nearly 2 in 10), and missing authentication (about 1 in 7). These issues depend on business context, such as who should be able to change a record and which service is responsible for checking.
“When assessing a potential vulnerability, we need to ask: Is it exploitable? Is it reachable? Is it real? NightFalcon helps us answer these questions and prioritize what to fix.”
—Erick Lee, Vice President, Cybersecurity, Intuit
The impact extends to how Intuit’s security team spends its time. “NightFalcon gives our security engineers more room to focus on any design flaws and work with teams to build security into products from the earliest stages,” says Lee. He adds that reviewing patterns across findings enables his team to spot recurring weaknesses and identify where developers could benefit from additional training. By connecting issues across an application, the team can identify shared root causes and prioritize fixes with broader impact.
Together, Intuit and OpenAI have made deep, cross-application security reviews more repeatable and actionable. "Reviewing complex business workflows across services and repositories was previously difficult to make a routine part of security review. OpenAI models and harnesses like NightFalcon make that depth of analysis more practical,” says Lee.
Intuit
open-sourced NightFalcon
⁠
(opens in a new window)
so other security teams can build on its approach to reviewing complex workflows, both before release and as applications evolve. “We welcome contributions from other team
